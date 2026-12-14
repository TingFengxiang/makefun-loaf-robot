#!/usr/bin/env python3
"""Draw the flour-dusted robot hoisting its first sourdough to /output/entry.png."""
import os
from pathlib import Path

from PIL import Image, ImageDraw

CANVAS_W, CANVAS_H = 1024, 1024


def draw_scene() -> Image.Image:
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), (246, 226, 196))
    d = ImageDraw.Draw(img)
    # warm kitchen: wall, counter, window glow
    d.rectangle([0, 700, CANVAS_W, CANVAS_H], fill=(196, 138, 92))
    d.rectangle([0, 700, CANVAS_W, 724], fill=(168, 112, 70))
    d.rounded_rectangle([700, 90, 960, 420], 24, fill=(255, 240, 205), outline=(180, 130, 84), width=10)
    d.line([830, 90, 830, 420], fill=(180, 130, 84), width=8)
    d.line([700, 255, 960, 255], fill=(180, 130, 84), width=8)
    # hanging pans
    for cx in (120, 250):
        d.line([cx, 0, cx, 110], fill=(90, 90, 100), width=6)
        d.ellipse([cx - 52, 110, cx + 52, 214], fill=(120, 124, 140), outline=(80, 84, 100), width=6)
    # robot body + apron
    d.rounded_rectangle([330, 470, 690, 820], 60, fill=(168, 196, 210), outline=(70, 96, 112), width=8)
    d.rounded_rectangle([390, 540, 630, 820], 40, fill=(250, 248, 240), outline=(200, 190, 170), width=6)
    d.rectangle([390, 540, 630, 590], fill=(232, 120, 110))
    # flour dust on apron
    for x, y, r in [(450, 660, 34), (560, 720, 42), (500, 790, 28), (600, 640, 22)]:
        d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=(255, 255, 255))
    # head
    d.rounded_rectangle([350, 220, 670, 480], 70, fill=(196, 220, 232), outline=(70, 96, 112), width=8)
    d.line([510, 220, 510, 150], fill=(70, 96, 112), width=10)
    d.ellipse([486, 112, 534, 160], fill=(255, 190, 70), outline=(180, 120, 40), width=6)
    # ears
    d.rounded_rectangle([316, 320, 352, 400], 14, fill=(140, 170, 188), outline=(70, 96, 112), width=6)
    d.rounded_rectangle([668, 320, 704, 400], 14, fill=(140, 170, 188), outline=(70, 96, 112), width=6)
    # eyes: one glowing wide, one squinting with pride
    d.ellipse([420, 320, 478, 378], fill=(255, 214, 90), outline=(70, 96, 112), width=6)
    d.ellipse([440, 340, 458, 358], fill=(60, 50, 30))
    d.arc([545, 322, 612, 380], start=200, end=340, fill=(60, 50, 30), width=10)
    # proud grin
    d.arc([452, 380, 572, 470], start=15, end=165, fill=(60, 50, 30), width=10)
    # flour dusted over face and head
    for x, y, r in [(400, 260, 46), (620, 280, 38), (510, 240, 30), (380, 420, 30), (640, 430, 34), (470, 300, 20)]:
        d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=(255, 255, 255))
    # arms raised, hoisting the loaf
    d.line([360, 560, 250, 330], fill=(120, 152, 172), width=44)
    d.line([660, 560, 770, 330], fill=(120, 152, 172), width=44)
    d.ellipse([214, 292, 288, 366], fill=(196, 220, 232), outline=(70, 96, 112), width=7)
    d.ellipse([734, 292, 808, 366], fill=(196, 220, 232), outline=(70, 96, 112), width=7)
    # lopsided sagging sourdough loaf overhead
    d.pieslice([240, 60, 800, 360], start=180, end=360, fill=(222, 166, 96), outline=(160, 104, 52), width=8)
    d.ellipse([240, 196, 800, 262], fill=(238, 192, 122), outline=(160, 104, 52), width=6)
    # scoring slashes + flour on the crust
    for x in (360, 480, 600):
        d.line([x, 120, x + 60, 180], fill=(250, 238, 214), width=16)
    for x, y, r in [(420, 110, 40), (580, 96, 34), (510, 150, 26)]:
        d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=(255, 252, 244))
    # sparkles of triumph
    for x, y in [(170, 470), (870, 500), (140, 620), (900, 660)]:
        d.line([x - 22, y, x + 22, y], fill=(255, 180, 60), width=8)
        d.line([x, y - 22, x, y + 22], fill=(255, 180, 60), width=8)
    return img


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    draw_scene().save(out / "entry.png")


if __name__ == "__main__":
    main()
