#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Render an original silent reporting scenario from the public review question.

Python 3.10+, Pillow 13, DejaVu Sans/Serif, and FFmpeg with libx264.
Run from any directory. Pass --font-dir to use an alternate installation of
the same DejaVu fonts. No network requests, private data or Lean build.
"""
import argparse
import functools
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SIZE = (960, 768)
FPS = 24
SECONDS = 36
PAPER = "#FAF8F1"
INK = "#14382E"
MUTED = "#425C51"
LINE = "#C9D1C6"
CARD = "#FFFDF7"
AMBER = "#F3C676"
BLUE = "#375489"
WHITE = "#FFFFFF"
BRICK = "#A23F2E"
FONT_NAMES = {"body": "DejaVuSans.ttf", "bold": "DejaVuSans-Bold.ttf", "serif": "DejaVuSerif.ttf"}


def ease(t, start, end):
    u = max(0, min(1, (t - start) / (end - start)))
    return u * u * (3 - 2 * u)


class Film:
    def __init__(self, font_dir):
        self.font_dir = font_dir

    @functools.lru_cache(maxsize=None)
    def font(self, style, size):
        return ImageFont.truetype(str(self.font_dir / FONT_NAMES[style]), size)

    def text(self, draw, x, y, s, size, style="body", color=INK, anchor="la"):
        draw.text((x, y), s, font=self.font(style, size), fill=color, anchor=anchor)

    def rule(self, draw, x1, y, x2, color=LINE):
        draw.line((x1, y, x2, y), fill=color, width=2)

    def page(self, label):
        image = Image.new("RGB", SIZE, PAPER)
        d = ImageDraw.Draw(image)
        self.text(d, 44, 29, "SCOPE 3  /  REVIEW 01", 22, "bold")
        self.text(d, 916, 29, label, 22, color=MUTED, anchor="ra")
        self.rule(d, 44, 73, 916)
        return image, d

    def caption(self, d, line1, line2):
        d.rectangle((0, 615, 960, 768), fill=INK)
        self.text(d, 44, 641, line1, 31, "bold", WHITE)
        self.text(d, 44, 696, line2, 27, color="#D8E6DC")

    def tag(self, d, x, y, year, color, text_color):
        # The same ticket represents the same emissions year in both reports.
        w, h = 326, 103
        d.rounded_rectangle((x+3, y+5, x+w+3, y+h+5), radius=11, fill="#DADDD1")
        d.rounded_rectangle((x, y, x+w, y+h), radius=11, fill=color)
        self.text(d, x+23, y+10, str(year), 52, "bold", text_color)
        self.text(d, x+24, y+71, "emissions year", 20, color=text_color)
        for k in range(4):
            d.line((x+w-51+k*6, y+20, x+w-51+k*6, y+81),
                   fill=text_color, width=2 if k%2 else 3)

    def ledger(self, t, poster=False):
        image, d = self.page("IFRS S1 + S2   /   JUNE 2023")
        moving = ease(t, 5.5, 8.4)
        first = t < 5.5
        comparing = t >= 11
        if poster:
            title, subtitle = "Where does 2025 go?", "Scope 3 across two annual reports"
        elif first:
            title, subtitle = "Start with the first report", "A fictional manufacturer  ·  Calendar year 2025"
        elif not comparing:
            title, subtitle = "Follow the 2025 figure", "The next report covers calendar year 2026."
        else:
            title = "Compare two 2026 reports"
            subtitle = "Same company, reporting period and relief history."
        self.text(d, 43, 94, title, 53, "serif")
        self.text(d, 46, 173, subtitle, 26, color=MUTED)
        d.rounded_rectangle((44, 231, 916, 586), radius=14, fill=CARD, outline=LINE, width=2)
        d.rounded_rectangle((45, 232, 915, 301), radius=13, fill="#E3E9DD")
        d.rectangle((45, 271, 915, 301), fill="#E3E9DD")
        report = "2025 report" if first else "2026 report"
        self.text(d, 67, 244, report, 30, "bold")
        if comparing:
            self.text(d, 894, 249, "Candidate A" if t < 16.2 else "Candidate B",
                      25, "bold", BLUE, "ra")
        d.line((480,304,480,565), fill=LINE, width=2)
        self.text(d, 70, 320, "Current figure", 27, "bold")
        self.text(d, 506, 320, "Comparative figure", 27, "bold")
        left, right, y = 95, 531, 378
        if first:
            self.text(d,right+3,407,"Prior year: 2024",27,color=MUTED)
        if moving > 0:
            # 2026 arrives from below as the prior ticket moves across the fold.
            entry = ease(t, 7.4, 9.0)
            if entry:
                tile = Image.new("RGB", (336,115), CARD)
                self.tag(ImageDraw.Draw(tile),0,0,2026,BLUE,WHITE)
                tile = Image.blend(Image.new("RGB",tile.size,CARD),tile,entry)
                image.paste(tile,(left,round(y+18*(1-entry))))
        x = round(left+(right-left)*moving)
        arc = -round(28*math.sin(moving*math.pi))
        self.tag(d,x,y+arc,2025,AMBER,INK)
        if first:
            self.text(d, 96, 509, "Omitted in year one", 24, "bold", MUTED)
        if t >= 9 and not poster:
            if comparing:
                omit=t>=16.2
                self.text(d,96,507,"Omit amount" if omit else "Present amount",28,"bold",BRICK if omit else BLUE)
                self.text(d,532,507,"Omit amount",28,"bold",MUTED)
                if omit:
                    progress=ease(t,16.2,17.3)
                    d.line((96,551,round(96+198*progress),551),fill=BRICK,width=4)
            else:
                self.text(d,96,505,"This reporting year",24,color=MUTED)
                self.text(d,532,505,"The preceding year",24,color=MUTED)
        if poster:
            self.caption(d,"One amount changes columns.","Which choice would you make in year two?")
        elif first:
            self.caption(d,"The company first applies S1 and S2 in 2025.","It uses first-year relief for its material Scope 3 amount.")
        elif not comparing:
            self.caption(d,"2025 has a different role in the 2026 report.","The company seeks to continue relief for that comparative.")
        elif t < 16.2:
            self.caption(d,"Candidate A presents the current amount.","It omits the 2025 comparative.")
        else:
            self.caption(d,"Candidate B omits the current amount.","The comparative choice and all case facts stay the same.")
        return image

    def sources(self,t):
        image,d=self.page("SOURCE READING")
        self.text(d,44,96,"Which paragraph applies?",51,"serif")
        self.text(d,46,171,"Open the June 2023 issued standards.",27,color=MUTED)
        rows=[("Current metric","IFRS S2","29(a)(i)(3)"),("Comparatives","IFRS S1","70"),
              ("First-year election","IFRS S2","C4(b)"),("Later comparatives","IFRS S2","C5")]
        for i,(name,standard,paragraph) in enumerate(rows):
            y=237+i*83
            focus=21+i*1.6 <= t < 22.6+i*1.6
            if focus:
                d.rounded_rectangle((44,y-2,916,y+69),radius=9,fill="#E8EDD9")
                d.rectangle((44,y+8,49,y+56),fill=INK)
            self.text(d,62,y+11,name,29,"bold")
            self.text(d,576,y+13,standard,26,color=MUTED)
            self.text(d,896,y+10,paragraph,31,"bold",INK,"ra")
            self.rule(d,48,y+72,912)
        self.caption(d,"Trace each decision to its source.","Record the paragraph, edition and facts in your finding.")
        return image

    def closing(self,t):
        image,d=self.page("INDEPENDENT REVIEW")
        self.text(d,43,94,"Our reading for this case",52,"serif")
        self.text(d,46,170,"The 2026 Scope 3 amount is material.",26,color=MUTED)
        cards=[
            (237, "Disclose the 2026 current amount", ["The company may omit the 2025 comparative",
                                                       "under the relief it used in 2025."]),
            (420, "What does Lean verify?", ["The public proof checks two supplied tests.",
                                            "Independent practitioner review is pending."])]
        for j,(y,title,lines) in enumerate(cards):
            d.rounded_rectangle((44,y,916,y+157),radius=11,fill=CARD,outline=LINE,width=2)
            d.rectangle((44,y+15,50,y+140),fill=INK if j==0 else BLUE)
            self.text(d,69,y+12,title,32,"bold")
            for k,line in enumerate(lines):
                self.text(d,70,y+65+37*k,line,26,color=MUTED)
        self.caption(d,"Do you reach the same conclusion?","Cite the paragraph or changed fact in the review record.")
        return image

    def frame(self,t):
        if t<21: return self.ledger(t)
        if t<28: return self.sources(t)
        return self.closing(t)


def render_gif(film, target):
    """Encode the full timeline using a shared palette and holds for static frames."""
    size = (640, 512)
    samples = (0, 6.3, 7.7, 8.5, 19, 22, 30)
    swatches = Image.new("RGB", (320, 256 * len(samples)))
    for row, t in enumerate(samples):
        swatches.paste(film.frame(t).resize((320, 256)), (0, 256 * row))
    palette = swatches.quantize(colors=192)

    frames = []
    durations = []
    previous = None
    for tick in range(SECONDS * 10):
        small = film.frame(tick / 10).resize(size, Image.Resampling.LANCZOS)
        indexed = small.quantize(palette=palette, dither=Image.Dither.NONE)
        pixels = indexed.tobytes()
        if pixels == previous:
            durations[-1] += 100
        else:
            frames.append(indexed)
            durations.append(100)
            previous = pixels
    frames[0].save(target, save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, disposal=1, optimize=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font-dir", type=Path, default=Path("/usr/share/fonts/truetype/dejavu"))
    parser.add_argument("--output-dir", type=Path, default=ROOT/"media")
    args=parser.parse_args()
    film=Film(args.font_dir)
    args.output_dir.mkdir(parents=True,exist_ok=True)
    film.ledger(10,poster=True).save(args.output_dir/"scope3-review-poster.png",optimize=True)
    target=args.output_dir/"scope3-review.mp4"
    command=["ffmpeg","-nostdin","-hide_banner","-loglevel","error","-y","-f","rawvideo",
             "-pixel_format","rgb24","-video_size","960x768","-framerate",str(FPS),"-i","pipe:0",
             "-an","-c:v","libx264","-preset","medium","-crf","18","-threads","2",
             "-pix_fmt","yuv420p","-movflags","+faststart",
             "-metadata","title=Scope 3 across two annual reports",
             "-metadata","artist=Sustainability reporting review index contributors",str(target)]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as process:
        for number in range(FPS*SECONDS):
            process.stdin.write(film.frame(number/FPS).tobytes())
        process.stdin.close()
        if process.wait():
            raise SystemExit("FFmpeg failed to encode the film.")
    render_gif(film, args.output_dir / "scope3-review.gif")


if __name__=="__main__":
    main()
