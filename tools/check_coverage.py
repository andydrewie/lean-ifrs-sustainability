# SPDX-License-Identifier: Apache-2.0
"""Check the public S1/S2 navigation using the June 2023 paragraph register."""

from collections import Counter
from pathlib import Path
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "COVERAGE.md"
PUBLISHER = "https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued"
REGISTER = {
    "S1": {"": 86, "B": 59, "C": 3, "D": 33, "E": 6},
    "S2": {"": 37, "B": 71, "C": 5},
}
# The labels are the index author's short descriptions of subject areas.
GROUPS = {
    "S1": [
        ("Purpose and scope", "", 1, 9),
        ("Presentation and the reader’s perspective", "", 10, 19),
        ("Reporting boundary and connections", "", 20, 24),
        ("Core disclosures and oversight", "", 25, 27),
        ("Strategy and financial effects", "", 28, 42),
        ("Risk management, metrics and targets", "", 43, 53),
        ("Selecting sources and locating disclosures", "", 54, 63),
        ("Reporting dates, comparisons and compliance", "", 64, 73),
        ("Judgments, estimates and corrections", "", 74, 86),
        ("Terminology", "A", 0, 0),
        ("Identifying risks and opportunities", "B", 1, 12),
        ("Assessing what matters to users", "B", 13, 37),
        ("Reporting entity and connected information", "B", 38, 44),
        ("Cross-references and interim reports", "B", 45, 48),
        ("Comparisons and prior-period figures", "B", 49, 59),
        ("Using additional sources", "C", 1, 3),
        ("Qualities of useful reporting", "D", 1, 15),
        ("Making information easier to use", "D", 16, 33),
        ("When application begins and how to transition", "E", 1, 6),
    ],
    "S2": [
        ("Purpose and coverage", "", 1, 4),
        ("Oversight and management responsibilities", "", 5, 7),
        ("Climate strategy and the value chain", "", 8, 14),
        ("Financial effects and climate resilience", "", 15, 23),
        ("Managing climate risks and opportunities", "", 24, 26),
        ("Metrics used to assess performance", "", 27, 32),
        ("Targets and progress", "", 33, 37),
        ("Terminology", "A", 0, 0),
        ("Choosing and using climate scenarios", "B", 1, 18),
        ("Measuring greenhouse gases", "B", 19, 29),
        ("Scope 2 and the Scope 3 categories", "B", 30, 37),
        ("Scope 3 estimates and data quality", "B", 38, 57),
        ("Emissions associated with financing", "B", 58, 63),
        ("Other metrics and target details", "B", 64, 71),
        ("Effective date and first application", "C", 1, 5),
    ],
}

START = "<!-- BEGIN PUBLISHER LOCATIONS -->"
END = "<!-- END PUBLISHER LOCATIONS -->"


def group_locations(prefix, first, last):
    if prefix == "A":
        return ["APPA"]
    return [f"{prefix}{number}" for number in range(first, last + 1)]


def navigation():
    lines = []
    for standard, groups in GROUPS.items():
        lines.extend((f"## IFRS {standard}", "", "| Browse by topic | Publisher locations |", "|---|---|"))
        addresses = []
        for topic, prefix, first, last in groups:
            links = []
            for address in group_locations(prefix, first, last):
                addresses.append(address)
                label = "Appendix A glossary" if address == "APPA" else address
                url = f"{PUBLISHER}/issb{standard.lower()}.html#IFRS-{standard}_{address}"
                links.append(f"[{label}]({url})")
            lines.append(f"| {topic} | {' · '.join(links)} |")
        expected = {"APPA"}
        for prefix, last in REGISTER[standard].items():
            expected.update(group_locations(prefix, 1, last))
        counts = Counter(addresses)
        if set(counts) != expected or any(count != 1 for count in counts.values()):
            raise ValueError(f"The {standard} topic groups must cover every registered location exactly once")
        lines.append("")
    return "\n".join(lines).rstrip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the generated navigation in COVERAGE.md")
    # The no-argument and explicit --check forms are equivalent for CI.
    parser.add_argument("--check", action="store_true", help="check the navigation without writing files")
    args = parser.parse_args()
    if args.write and args.check:
        parser.error("choose either --check or --write")
    text = MAP.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise SystemExit("COVERAGE.md requires one ordered pair of publisher-location markers")
    generated = f"{START}\n\n{navigation()}\n\n{END}"
    updated = re.sub(re.escape(START) + ".*?" + re.escape(END),
                     lambda _: generated, text, count=1, flags=re.DOTALL)
    if updated != text:
        if not args.write:
            raise SystemExit("Coverage drift detected. Run python3 tools/check_coverage.py --write")
        MAP.write_text(updated, encoding="utf-8")
    print("Verified June 2023 addresses: S1 187, S2 113, plus two Appendix A glossaries.")


if __name__ == "__main__":
    main()
