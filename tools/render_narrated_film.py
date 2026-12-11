#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Build the 38-second film using the published narration and English caption cues."""

import argparse
import subprocess
from pathlib import Path

from PIL import ImageDraw

from render_review_film import AMBER, BLUE, CARD, FPS, INK, LINE, MUTED, WHITE, Film

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "media"
RUNTIME = 38


def seconds(stamp):
    hours, minutes, secs = stamp.split(":")
    return 3600 * int(hours) + 60 * int(minutes) + float(secs)


def captions():
    blocks = (MEDIA / "scope3-narrated.vtt").read_text().strip().split("\n\n")
    cues = []
    for block in blocks[1:]:
        timing, *lines = block.splitlines()
        start, end = map(seconds, timing.split(" --> "))
        cues.append((start, end, lines))
    return cues


def decision(film, time):
    image, draw = film.page("JUNE 2023  /  IFRS S1 + S2")
    film.text(draw, 43, 94, "Our reading for this case", 52, "serif")
    film.text(draw, 46, 174, "A material Scope 3 amount in the 2026 report.", 28, color=MUTED)
    cells = [
        (44, "2026", "Current year", "Disclose", BLUE, WHITE, 18.22),
        (488, "2025", "Comparative", "May omit", AMBER, INK, 21.26),
    ]
    for left, year, role, verdict, color, label_color, reveal in cells:
        draw.rounded_rectangle((left, 240, left + 428, 558), 14, fill=CARD, outline=LINE, width=2)
        draw.rounded_rectangle((left + 22, 271, left + 190, 353), 8, fill=color)
        film.text(draw, left + 38, 278, year, 44, "bold", label_color)
        film.text(draw, left + 23, 379, role, 29, color=MUTED)
        film.rule(draw, left + 22, 442, left + 403)
        if time >= reveal:
            film.text(draw, left + 22, 463, verdict, 43, "bold")
    return image


def sources(film, time):
    image, draw = film.page("JUNE 2023  /  PARAGRAPH REFERENCES")
    film.text(draw, 43, 94, "Trace the reporting choice", 51, "serif")
    rows = [
        ("Comparatives", "IFRS S1", "70", 26.50),
        ("Scope 3 metric", "IFRS S2", "29(a)(i)(3)", 28.74),
        ("First-year election", "IFRS S2", "C4(b)", 30.61),
        ("Later comparatives", "IFRS S2", "C5", 31.42),
    ]
    current = sum(time >= row[3] for row in rows) - 1
    for index, (role, standard, paragraph, _) in enumerate(rows):
        y = 207 + index * 91
        if index == current:
            draw.rounded_rectangle((44, y, 916, y + 74), 8, fill="#E8EDD9")
            draw.rectangle((44, y + 11, 50, y + 62), fill=INK)
        film.text(draw, 65, y + 14, role, 29, "bold")
        film.text(draw, 569, y + 16, standard, 25, color=MUTED)
        film.text(draw, 894, y + 10, paragraph, 33, "bold", anchor="ra")
        film.rule(draw, 46, y + 79, 914)
    return image


def dates(film):
    image, draw = film.page("AMENDED IFRS S2  /  PARAGRAPH C1B")
    film.text(draw, 43, 94, "Which edition applies?", 52, "serif")
    film.text(draw, 46, 173, "The company has a calendar year-end.", 27, color=MUTED)
    cards = [
        (233, "1 January 2026", "Case reporting period begins", BLUE),
        (396, "1 January 2027", "Mandatory start for annual periods", INK),
    ]
    for top, date, meaning, color in cards:
        draw.rounded_rectangle((44, top, 916, top + 144), 12, fill=CARD, outline=LINE, width=2)
        draw.rectangle((44, top + 15, 50, top + 128), fill=color)
        film.text(draw, 68, top + 12, date, 37, "bold")
        film.text(draw, 70, top + 77, meaning, 28, color=MUTED)
    return image


def frame(film, cues, t):
    if t < 6.26:
        image = film.ledger(1)
    elif t < 14.28:
        # Hold the opening position until the narrator describes the ticket moving.
        motion = max(0, min(1, (t - 8.97) / 3.8))
        image = film.ledger(5.5 + motion * 4.5)
    elif t < 26.5:
        image = decision(film, t)
    elif t < 32.32:
        image = sources(film, t)
    else:
        image = dates(film)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 615, 960, 768), fill=INK)
    for start, end, lines in cues:
        if start <= t < end:
            first_y = 641 if len(lines) == 2 else 665
            for index, line in enumerate(lines):
                film.text(draw, 45, first_y + 46 * index, line, 33, "bold", WHITE)
            break
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font-dir", type=Path, default=Path("/usr/share/fonts/truetype/dejavu"))
    parser.add_argument("--output", type=Path, default=MEDIA / "scope3-narrated.mp4")
    args = parser.parse_args()
    film, cues = Film(args.font_dir), captions()
    command = [
        "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", "960x768",
        "-framerate", str(FPS), "-i", "pipe:0", "-i", str(MEDIA / "scope3-narrated.mp3"),
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-crf", "18",
        "-pix_fmt", "yuv420p", "-threads:v", "2", "-c:a", "aac", "-b:a", "96k",
        "-af", "apad", "-ar", "48000", "-t", str(RUNTIME), "-movflags", "+faststart",
        "-map_metadata", "-1", "-metadata", "title=Where does the 2025 Scope 3 figure go?",
        "-metadata:s:a:0", "language=eng", str(args.output),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
        for number in range(FPS * RUNTIME):
            process.stdin.write(frame(film, cues, number / FPS).tobytes())
        process.stdin.close()
        if process.wait():
            raise SystemExit("FFmpeg failed to encode the narrated film.")


if __name__ == "__main__":
    main()
