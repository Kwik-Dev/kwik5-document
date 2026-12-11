"""Annotate a screenshot with numbered callouts and a legend strip.

Used to label the editor panels in `content/essentials/_index.md`; the callouts are
regenerated, never hand-drawn. Each callout is a
colour-coded rounded rectangle around a region plus a numbered badge on its corner; the
strip on the right names them, so the picture points at things instead of describing them.

    python3 scripts/label-screenshots.py SOURCE OUT "Legend title" "1|#1565c0|3,48,33,214|left toolbar" ...

A callout is `number|colour|left,top,right,bottom|label`; the badge is placed at the
region's bottom-right by default, moved by `@x,y` after the label when that would cover
something (the window title bar, for instance).
"""

from __future__ import annotations

import sys
from PIL import Image, ImageDraw, ImageFont

BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def main(argv: list[str]) -> int:
    source, out, title, *specs = argv[1:]
    image = Image.open(source).convert("RGB")
    width, height = image.size
    strip = 360
    canvas = Image.new("RGB", (width + strip, height), (247, 247, 247))
    canvas.paste(image, (0, 0))
    draw = ImageDraw.Draw(canvas)

    f_title = ImageFont.truetype(BOLD, 21)
    f_badge = ImageFont.truetype(BOLD, 15)
    f_item = ImageFont.truetype(BOLD, 18)

    items = []
    for spec in specs:
        num, colour, rect, label = spec.split("|", 3)
        badge = None
        if "@" in label:
            label, at = label.rsplit("@", 1)
            badge = tuple(int(v) for v in at.split(","))
        x0, y0, x1, y1 = (int(v) for v in rect.split(","))
        rgb = tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))
        items.append((num, rgb, (x0, y0, x1, y1), badge, label.strip()))

    for num, rgb, (x0, y0, x1, y1), badge, _label in items:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=3, outline=rgb, width=2)
        bx, by = badge if badge else (x1 + 2, y1 - 18)
        bx = max(2, min(bx, width - 20))
        by = max(2, by)
        draw.rounded_rectangle([bx, by, bx + 18, by + 16], radius=3, fill=rgb)
        draw.text((bx + 5, by + 1), num, font=f_badge, fill=(255, 255, 255))

    sx = width + 16
    draw.text((sx, 24), title, font=f_title, fill=(20, 20, 20))
    y = 66
    for num, rgb, _rect, _badge, label in items:
        draw.rounded_rectangle([sx, y, sx + 24, y + 22], radius=3, fill=rgb)
        draw.text((sx + 7, y + 3), num, font=f_badge, fill=(255, 255, 255))
        draw.text((sx + 33, y), label, font=f_item, fill=(20, 20, 20))
        y += 50

    canvas.save(out, optimize=True)
    print(f"{out} {canvas.size}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
