#!/usr/bin/env python3
"""Recreate lean-us-law's README evidence chart using Python 3 alone.

Download the pinned CSV, verify its Git blob ID, write the chart and print its caption:
    python3 recreate-readme-chart.py -o evidence.svg

Use an existing byte-for-byte copy of the pinned results/faults.csv:
    python3 recreate-readme-chart.py /path/to/results/faults.csv -o evidence.svg
"""

import argparse
import csv
import hashlib
import io
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path


REVISION = "07d1dc154aefdea4e156a0fdb794ed8ac71d43cc"
CSV_BLOB_ID = "f6873d13567a0d2e47dc1684aadf1e08b6539a93"
CSV_URL = f"https://raw.githubusercontent.com/lexifina/lean-us-law/{REVISION}/results/faults.csv"

# Order, labels, and explanatory text follow visualisations/readme-results.png.
LEGEND = (
    ("proved", "Proved in Lean", "#2f3e57", "a theorem the kernel checks", "from the official structure"),
    ("mechanical", "Mechanical", "#6d7d98", "a structure check, an official note", "or table"),
    ("reading", "Reading", "#b2bdce", "a reading of the words, confirmed", "by a second reading"),
)


def evidence_counts(data):
    digest = hashlib.sha1(f"blob {len(data)}\0".encode("ascii"))
    digest.update(data)
    if digest.hexdigest() != CSV_BLOB_ID:
        raise ValueError(f"Expected Git blob {CSV_BLOB_ID} at {REVISION}. Got {digest.hexdigest()}.")

    with io.TextIOWrapper(io.BytesIO(data), encoding="utf-8", newline="") as stream:
        return Counter(row["basis"] for row in csv.DictReader(stream))


def caption(counts):
    total = sum(counts.values())
    def count_and_share(key):
        return f"{counts[key]:,} ({counts[key] / total:.0%})"

    return (
        f"Of {total:,} published federal findings, {count_and_share('proved')} were proved in Lean, "
        f"{count_and_share('mechanical')} came from mechanical checks, and "
        f"{count_and_share('reading')} came from reading the text. "
        f"Percentages are rounded. Source revision {REVISION[:12]}."
    )


def chart(counts):
    total = sum(counts.values())
    width = 1200
    margin = 16
    bar_width = width - 2 * margin
    root = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width=str(width),
                      height="210", viewBox=f"0 0 {width} 210", role="img",
                      attrib={"aria-labelledby": "title description"})
    ET.SubElement(root, "title", id="title").text = "How each fault is known"
    ET.SubElement(root, "desc", id="description").text = caption(counts)
    ET.SubElement(root, "metadata").text = f"Source: {CSV_URL} | Git blob: {CSV_BLOB_ID}"
    group = ET.SubElement(root, "g", fill="#172438", attrib={"font-family": "Arial, Helvetica, sans-serif"})

    def rect(x, y, w, h, fill):
        ET.SubElement(group, "rect", x=str(x), y=str(y), width=str(w), height=str(h), fill=fill)

    def label(x, y, value, size, weight="normal"):
        ET.SubElement(group, "text", x=str(x), y=str(y),
                      attrib={"font-size": str(size), "font-weight": weight}).text = value

    rect(0, 0, width, 210, "#ffffff")
    label(margin, 30, "How each fault is known", 25, "bold")
    cumulative = 0
    for i, (key, title, color, first_line, second_line) in enumerate(LEGEND):
        count = counts[key]
        start = round(cumulative * bar_width / total)
        cumulative += count
        end = round(cumulative * bar_width / total)
        rect(margin + start, 48, end - start, 27, color)
        if i:
            rect(margin + start - 1, 48, 2, 27, "#ffffff")
        x = margin + i * 391
        label(x, 117, f"{count:,}", 32, "bold")
        rect(x, 132, 13, 13, color)
        label(x + 20, 145, f"{title} · {count / total:.0%}", 17, "bold")
        label(x, 172, first_line, 16)
        label(x, 194, second_line, 16)
    return ET.ElementTree(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("csv", nargs="?", type=Path, help="local pinned faults.csv (default: download from GitHub)")
    parser.add_argument("-o", "--output", type=Path, default=Path("evidence.svg"), help="SVG output path")
    args = parser.parse_args()
    try:
        if args.csv is None:
            with urllib.request.urlopen(CSV_URL, timeout=60) as response:
                data = response.read()
        else:
            data = args.csv.read_bytes()
        counts = evidence_counts(data)
        chart(counts).write(args.output, encoding="utf-8", xml_declaration=True)
    except (OSError, ValueError, urllib.error.URLError) as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")
    print(f"Verified {CSV_BLOB_ID}. Wrote {args.output} from {sum(counts.values()):,} rows.")
    print(caption(counts))


if __name__ == "__main__":
    main()
