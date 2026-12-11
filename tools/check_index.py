#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check the public brief and review template offline using the standard library."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ".github/ISSUE_TEMPLATE/source-review.md"
BASELINE = "08727d343bc466c44232ed7091e6a31646ab56e9"
ISSB = "https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english"
SOURCE_PARAGRAPHS = {
    "2023/issued/issbs1.html": ["IFRS-S1_17", "IFRS-S1_20", "IFRS-S1_64", "IFRS-S1_70", "IFRS-S1_B25"],
    "2023/issued/issbs2.html": ["IFRS-S2_29__IFRS-S2_29_a_i_3", "IFRS-S2_B38",
                                 "IFRS-S2_C1", "IFRS-S2_C3", "IFRS-S2_C4", "IFRS-S2_C5"],
    "2026/issued/issbs2.html": ["ISSB-S2-2025-1_C1B"],
    "2026/required/issbs2.html": ["IFRS-S2_C4"],
}


def check_index():
    documents = [ROOT / "README.md", ROOT / "NOTICE.md", ROOT / "examples/scope3/README.md",
                 ROOT / "examples/scope3/evidence.md", ROOT / "examples/scope3/sample-output.md"]
    if (ROOT / "SOURCES.md").is_file():
        documents.append(ROOT / "SOURCES.md")
    template = (ROOT / TEMPLATE).read_text(encoding="utf-8")
    errors = []
    links = set()
    local_targets = set()
    texts = []
    for path in documents:
        text = path.read_text(encoding="utf-8")
        texts.append(text)
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            links.add(link)
            url = urlsplit(link)
            if not url.scheme and not url.netloc and url.path:
                target = (path.parent / unquote(url.path)).resolve()
                local_targets.add(target)
                if not target.exists():
                    errors.append(f"{path.relative_to(ROOT)} has a missing local link target: {link}")
    brief = "\n".join(texts)
    for document, fragments in SOURCE_PARAGRAPHS.items():
        for fragment in fragments:
            link = f"{ISSB}/{document}#{fragment}"
            if link not in links:
                errors.append(f"Review documents need the paragraph link {link}")
    for filename in (TEMPLATE, "COVERAGE.md", "LICENSE", "NOTICE.md"):
        if not (ROOT / filename).is_file():
            errors.append(f"Missing {filename}")
    if (ROOT / TEMPLATE) not in local_targets:
        errors.append("Review documents need a link to the independent review template")
    if not re.search(rf"\b{BASELINE}\b", brief) or "v0.2.1" not in brief:
        errors.append("Review documents need the full v0.2.1 implementation baseline identifier")
    for text in ("June 2023", "2025", "2026"):
        if text not in brief:
            errors.append(f"Review documents are missing the edition or reporting year {text}")
    for report, emissions, role in ((2025, 2025, "Current"), (2025, 2024, "Comparative"),
                                    (2026, 2026, "Current"), (2026, 2025, "Comparative")):
        if not re.search(rf"^\|\s*{report}\s*\|\s*{emissions}\s*\|\s*{role}\s*\|", template, re.M | re.I):
            errors.append(f"Finding template needs the {report} report's {emissions} {role.lower()} row")
    for field in ("edition", "scenario facts", "paragraph", "alternative", "resolution"):
        if field not in template.lower():
            errors.append(f"Finding template needs a {field} prompt")
    return errors


if __name__ == "__main__":
    try:
        problems = check_index()
    except (OSError, UnicodeError) as error:
        sys.exit(str(error))
    if problems:
        sys.exit("\n".join(problems))
    print("Verified the public brief's citation URLs, baseline identifier and review template (offline).")
