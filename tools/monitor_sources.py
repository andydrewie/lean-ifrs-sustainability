# SPDX-License-Identifier: Apache-2.0
"""Compare paragraph fingerprints from a manual ISSB source review, without network access."""
import argparse
import hashlib
import json
import os
import re
import sys
import unicodedata
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "sources" / "baseline.json"
LATEST = ROOT / "sources" / "latest.json"
FRESH_FOR = timedelta(days=30)
PUBLISHER = "https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2026"
DIGEST = re.compile(r"[0-9a-f]{64}\Z")

# Source IDs, not publisher text. The same pilot paragraphs are checked independently
# in the issued and required S2 editions, each against its own vetted fingerprint.
S2_REFERENCES = {
    "IFRS-S2_29__IFRS-S2_29_a_i_3": "Recheck the Scope 3 metric identified in both report choices.",
    "IFRS-S2_B57": "Revisit the manufacturer's estimation-practicability premise.",
    "IFRS-S2_C1": "Re-evaluate the original effective date against the case periods.",
    "IFRS-S2_C2": "Verify the first application date used for the 2025 report.",
    "IFRS-S2_C3": "Revisit the pre-adoption comparative in the first report.",
    "IFRS-S2_C4": "Review eligibility for the manufacturer's first-year election.",
    "IFRS-S2_C5": "Re-read the treatment of 2025 information presented in the 2026 report.",
}
DOCUMENTS = {
    "s1-issued": ("issued/issbs1.html", {
        "IFRS-S1_17": "Revisit the case's material-information premise.",
        "IFRS-S1_B25": "Revisit the relationship between materiality and specific requirements.",
        "IFRS-S1_70": "Review the starting point for the 2025 comparative.",
        "IFRS-S1_E1": "Check applicability to the manufacturer's annual reporting periods.",
    }),
    "s2-required": ("required/issbs2.html", S2_REFERENCES),
    "s2-issued": ("issued/issbs2.html", {
        **S2_REFERENCES,
        "ISSB-S2-2025-1_C1A": "Check which provisions the later amendment package affects.",
        "ISSB-S2-2025-1_C1B": "Recheck the 2027 effective date, early application and case edition.",
        "ISSB-S2-2025-1_C6": "Review comparative adjustments on first applying the amendments.",
    }),
}
VOID = set("area base br col embed hr img input link meta param source track wbr".split())


class ParagraphFingerprints(HTMLParser):
    """Hash one selected element at a time. Ignore presentation whitespace."""
    def __init__(self, selected):
        super().__init__(convert_charrefs=True)
        self.selected = selected
        self.ids = set()
        self.fingerprints = {}
        self.target = None
        self.depth = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        anchor = dict(attrs).get("id")
        if anchor:
            self.ids.add(anchor)
        if tag in VOID:
            return
        if self.target is None and anchor in self.selected:
            if anchor in self.fingerprints:
                raise ValueError("duplicate publisher anchor")
            self.target = anchor
            self.parts = []
        if self.target is not None:
            self.depth += 1

    def handle_endtag(self, tag):
        if self.target is None or tag in VOID:
            return
        self.depth -= 1
        if self.depth == 0:
            normalized = unicodedata.normalize("NFC", " ".join("".join(self.parts).split()))
            if not normalized:
                raise ValueError("empty paragraph text")
            self.fingerprints[self.target] = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
            self.target = None
            self.parts = []

    def handle_data(self, data):
        if self.target is not None:
            self.parts.append(data)


def capture(directory, observed_on):
    pages = {}
    for key, (_, references) in DOCUMENTS.items():
        source = directory / f"{key}.html"
        parser = ParagraphFingerprints(references)
        try:
            parser.feed(source.read_text(encoding="utf-8"))
            parser.close()
            series = "S1" if key.startswith("s1") else "S2"
            # A consent wall, error response or unrelated document must never be
            # reported as a mass removal of the selected paragraphs.
            if not {f"IFRS-{series}_1", f"IFRS-{series}_APPA"}.issubset(parser.ids):
                raise ValueError("expected standard landmarks missing")
            if parser.target is not None:
                raise ValueError("incomplete paragraph markup")
            pages[key] = {"status": "read", "paragraphs": parser.fingerprints}
        except (OSError, UnicodeError, ValueError) as err:
            reason = type(err).__name__ if isinstance(err, OSError) else "unrecognized or unreadable publisher HTML"
            pages[key] = {"status": "unavailable", "reason": reason}
    return {"format": 1, "observed_on": observed_on.isoformat(), "documents": pages}


def comparison(baseline, observation, today):
    reference = baseline["documents"]
    if baseline["format"] != 1 or observation["format"] != 1:
        raise ValueError("unsupported observation format")
    for record in (reference, observation["documents"]):
        if set(record) != set(DOCUMENTS):
            raise ValueError("document keys differ from the monitored register")
    observed = date.fromisoformat(observation["observed_on"])
    approved = date.fromisoformat(baseline["observed_on"])
    if not approved <= observed <= today:
        raise ValueError("observation date precedes the baseline or is in the future")
    findings = []
    for key, (path, references) in DOCUMENTS.items():
        expected = reference[key]
        actual = observation["documents"][key]
        before = expected.get("paragraphs", {})
        if (expected.get("status") != "read" or set(before) != set(references)
                or not all(isinstance(value, str) and DIGEST.fullmatch(value) for value in before.values())):
            raise ValueError(f"invalid vetted baseline for {key}")
        if actual.get("status") == "unavailable":
            findings.append(("Unavailable", key, f"{PUBLISHER}/{path}", "Obtain an authorized copy and refresh the observation."))
            continue
        if actual.get("status") != "read" or not isinstance(actual.get("paragraphs"), dict):
            raise ValueError(f"invalid document observation for {key}")
        after = actual["paragraphs"]
        if not set(after).issubset(references):
            raise ValueError(f"unexpected paragraph keys for {key}")
        for anchor, impact in references.items():
            value = after.get(anchor)
            if anchor in after and (not isinstance(value, str) or not DIGEST.fullmatch(value)):
                raise ValueError(f"invalid fingerprint for {key} {anchor}")
            if value != before[anchor]:
                label = "Changed" if anchor in after else "Missing anchor"
                findings.append((label, f"{key} · {anchor}", f"{PUBLISHER}/{path}#{anchor}", impact))
    if today - observed >= FRESH_FOR:
        findings.append(("Review due", "Source observation", None,
                         "Check the current register for newer editions and recheck the selected paragraphs."))
    due = observed + FRESH_FOR
    count = sum(len(refs) for _, refs in DOCUMENTS.values())
    body = ["## IFRS pilot source monitor", "",
            f"Baseline **{approved}** · Latest manual observation **{observed}** · Next review due **{due}**.", ""]
    if findings:
        for kind, name, link, action in findings:
            source = f"[{name}]({link})" if link else name
            body.append(f"- **{kind}** — {source}. {action}")
    else:
        body.append(f"All {count} selected paragraph fingerprints matched in the latest observation.")
    body.extend(("", "This run compared repository records offline. It did not retrieve fresh publisher text."))
    return bool(findings), "\n".join(body)


def emit(report):
    print(report)
    if destination := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(destination, "a", encoding="utf-8") as stream:
            stream.write(report + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="compare the latest manual observation with the vetted baseline")
    check.add_argument("--observation", type=Path, default=LATEST)
    check.add_argument("--as-of", type=date.fromisoformat, help="replay a check on a specified date")
    observe = commands.add_parser("observe", help="fingerprint locally held publisher HTML")
    observe.add_argument("--source-dir", type=Path, required=True)
    observe.add_argument("--observed-on", type=date.fromisoformat, required=True,
                         help="UTC date the sources were actually obtained or confirmed")
    args = parser.parse_args()
    today = datetime.now(timezone.utc).date()
    if args.command == "observe":
        if args.observed_on > today:
            parser.error("observation date cannot be in the future")
        observation = capture(args.source_dir, args.observed_on)
        print(json.dumps(observation, indent=2, sort_keys=True))
        return int(any(page["status"] != "read" for page in observation["documents"].values()))
    try:
        baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
        latest = json.loads(args.observation.read_text(encoding="utf-8"))
        flagged, report = comparison(baseline, latest, args.as_of or today)
    except (KeyError, OSError, UnicodeError, ValueError, TypeError, AttributeError) as err:
        # Only local metadata errors are reported; never interpolate publisher HTML.
        emit(f"## IFRS pilot source monitor\n\n**Observation unavailable or invalid** ({type(err).__name__}). "
             "Check the files and date in MONITOR.md. No source-change conclusion is available.")
        return 2
    emit(report)
    return int(flagged)


if __name__ == "__main__":
    sys.exit(main())
