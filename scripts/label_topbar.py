#!/usr/bin/env python3
"""Add the top-bar labels to a Kwik editor screenshot.

`book-and-page-tables.png` is a Page View screenshot with a hand-drawn green circle around the
first of the three **view selector** icons in the top bar, and no words. This produces the labelled
version the manual uses: a legend column on the right whose rows lead with the icon itself (cropped
and doubled), so nothing has to be drawn over the screenshot — three circles on icons 22 px apart
overlap each other and hide the glyphs.

Run from the repository root:

    python3 scripts/label_topbar.py content/essentials/img/book-and-page-tables.png

Writes `<name>-labelled.png` next to the source and leaves the source untouched. One-shot tooling:
the boxes below were measured on that screenshot, not a general annotator.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Measured on book-and-page-tables.png (960x622): the four selector icons in the top bar, in the
# order the editor draws them — openProject (x=11), toolLayer (33), actions (54), toolAssets (76),
# see kwik/editor/parts/selectors.lua and kwik/editor/action/index.lua (M.x = 54).
ICONS = [
    ("Page View", (3, 31, 25, 52), "the project's books, then the open book's pages"),
    ("Component View", (26, 31, 48, 52), "Layer, Audio, Group, Timer, Var, Joint, with the left toolbar"),
    ("Action panel", (46, 31, 68, 52), "the page's actions and their commands; this icon opens it"),
    ("Asset View", (68, 31, 89, 52), "audio, particles, sprite, SyncText, video"),
]

MARGIN = 330          # legend column added on the right
THUMB = 3             # how much the legend's icon is enlarged
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REGULAR = "/System/Library/Fonts/Arial Unicode.ttf"


def wrap(draw, text, font, width):
    words, lines, line = text.split(), [], ""
    for word in words:
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def main(path):
    src = Path(path)
    image = Image.open(src).convert("RGB")
    canvas = Image.new("RGB", (image.width + MARGIN, image.height), "white")
    canvas.paste(image, (0, 0))
    draw = ImageDraw.Draw(canvas)

    head_font = ImageFont.truetype(FONT_BOLD, 20)
    row_font = ImageFont.truetype(FONT_BOLD, 16)
    body_font = ImageFont.truetype(FONT_REGULAR, 14)

    x = image.width + 20
    text_x = x + (25 - 3) * THUMB + 12
    width = canvas.width - text_x - 16

    draw.text((x, 40), "View selectors", font=head_font, fill=(20, 20, 20))
    draw.text((x, 66), "The four icons left of the tab bar:", font=body_font, fill=(90, 90, 90))

    y = 96
    for label, box, lists in ICONS:
        thumb = image.crop(box)
        thumb = thumb.resize((thumb.width * THUMB, thumb.height * THUMB), Image.LANCZOS)
        canvas.paste(thumb, (x, y))
        draw.rectangle([x - 1, y - 1, x + thumb.width, y + thumb.height], outline=(200, 200, 200))
        draw.text((text_x, y + 2), label, font=row_font, fill=(20, 20, 20))
        ty = y + 24
        for line in wrap(draw, lists, body_font, width):
            draw.text((text_x, ty), line, font=body_font, fill=(70, 70, 70))
            ty += 18
        y = max(y + thumb.height + 18, ty + 10)

    out = src.with_name(src.stem + "-labelled.png")
    canvas.save(out, optimize=True)
    print(f"wrote {out} ({canvas.width}x{canvas.height})")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "content/essentials/img/book-and-page-tables.png")
