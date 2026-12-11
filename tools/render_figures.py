#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Render white-background PNGs with Inkscape. --check needs only Python 3."""
import argparse
import hashlib
import os
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

sys.dont_write_bytecode = True
from reasoning import chart as reasoning_chart

ROOT = Path(__file__).resolve().parents[1]
FIGURES = (
    Path("visuals/reasoning.svg"),
    Path("visuals/coverage.svg"),
    Path("visuals/landscape.svg"),
    Path("study/lean-us-law/evidence.svg"),
)
WIDTH = 1200
SIGNATURE = b"\x89PNG\r\n\x1a\n"
END = bytes.fromhex("0000000049454e44ae426082")
KEYWORD = b"Source-SHA256 Raster-SHA256"


def provenance(svg, png):
    """A PNG tEXt chunk recording the hashes of the SVG and original raster file."""
    hashes = hashlib.sha256(svg).hexdigest() + " " + hashlib.sha256(png).hexdigest()
    payload = KEYWORD + b"\0" + hashes.encode("ascii")
    body = b"tEXt" + payload
    return struct.pack(">I", len(payload)) + body + struct.pack(">I", zlib.crc32(body))


def validate_raster(png):
    if not png.startswith(SIGNATURE) or not png.endswith(END) or png[12:16] != b"IHDR":
        raise ValueError("invalid PNG")
    width, height, depth, color = struct.unpack(">IIBB", png[16:26])
    if width != WIDTH or height <= 0 or (depth, color) != (8, 2):
        raise ValueError(f"expected {WIDTH}px wide, opaque 8-bit RGB")


def check(svg, png):
    validate_raster(png)
    # The fixed-length provenance chunk immediately precedes the end marker.
    offset = len(png) - len(END) - len(provenance(b"", b""))
    raster = png[:offset] + END
    if png[offset:-len(END)] != provenance(svg, raster):
        raise ValueError("source or raster digest differs; run python3 tools/render_figures.py")


def render(source, svg, directory):
    raw = directory / "figure.png"
    result = subprocess.run(
        [
            "inkscape", str(source), "--export-area-page", "--export-type=png",
            f"--export-filename={raw}", f"--export-width={WIDTH}", "--export-background=white",
            "--export-background-opacity=1", "--export-png-color-mode=RGB_8",
        ],
        capture_output=True, text=True,
        env={**os.environ, "INKSCAPE_PROFILE_DIR": str(directory / "profile"),
             "XDG_CACHE_HOME": str(directory / "cache")},
    )
    if result.returncode:
        raise ValueError(f"Inkscape exited {result.returncode}: {result.stderr.strip()}")
    raster = raw.read_bytes()
    validate_raster(raster)
    return raster[:-len(END)] + provenance(svg, raster) + END


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the embedded hashes without rendering")
    args = parser.parse_args()
    failed = False
    for relative in FIGURES:
        path = ROOT / relative
        png = path.with_suffix(".png")
        try:
            if relative == Path("visuals/reasoning.svg"):
                expected = reasoning_chart().encode("utf-8")
                existing = path.read_bytes() if path.exists() else None
                if expected != existing:
                    if args.check:
                        raise ValueError("reasoning SVG differs from the checked matrix; run python3 tools/render_figures.py")
                    path.write_bytes(expected)
            source = path.read_bytes()
            if args.check:
                check(source, png.read_bytes())
            else:
                with tempfile.TemporaryDirectory() as temp:
                    data = render(path, source, Path(temp))
                check(source, data)
                if not png.is_file() or png.read_bytes() != data:
                    png.write_bytes(data)
            print(f"{'Verified' if args.check else 'Rendered'} {png.relative_to(ROOT)}")
        except (OSError, ValueError, struct.error) as exc:
            print(f"{png.relative_to(ROOT)}: {exc}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
