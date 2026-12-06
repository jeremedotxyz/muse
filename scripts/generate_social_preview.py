#!/usr/bin/env python3
"""Generate the muse social preview card (1280 x 640).

Design: the official Muse mark, giant on the right, with the guide title
on the left. The mark is Meta's trademark, used unaltered from the official
logo (docs/assets/muse-icon-official.svg, sourced from muse.ai); the PNG
renders of it live in docs/assets/ as muse-mark-color.png (the true blue
gradient), muse-mark-white.png, and muse-mark-black.png.

Outputs docs/assets/social-preview.png and docs/assets/social-preview.svg.
Only this optional artwork task requires Pillow.

Usage: python3 scripts/generate_social_preview.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "docs" / "assets"
WIDTH, HEIGHT = 1280, 640

# The official Muse mark path, verbatim from muse-icon-official.svg.
MARK_PATH = (
    "M24.6257 16.1214C28.2365 16.1214 30.8187 18.9408 30.8187 23.3643C30.8185 27.7868 "
    "30.1055 31.7765 28.9225 40.2466C28.0743 46.1813 26.62 55.2418 26.0132 59.0088C27.1782 "
    "56.7815 29.9074 51.5757 30.3914 50.5982C36.1081 39.061 42.0657 28.7544 43.7826 "
    "26.0254C46.0594 22.382 48.062 20.9229 51.1597 20.9229C52.7685 20.923 54.6826 21.7357 "
    "55.6315 22.819C56.9178 24.2895 57.1859 26.6602 57.1411 29.244C57.0738 33.2073 56.5599 "
    "39.5264 55.8553 46.5698C55.5416 49.7057 54.9365 56.1066 54.5288 60.4004C58.1883 "
    "53.8532 64.9609 41.8109 67.6921 37.6058C70.0727 33.9402 72.466 31.5797 75.6836 "
    "31.5796C78.4595 31.5796 81.8809 33.5416 81.6772 38.7573C81.3774 46.4556 80.2673 "
    "63.2232 79.7607 70.7479C83.1662 65.7913 87.6377 58.4543 89.3148 55.6966C91.0104 "
    "52.908 92.75 50.6542 95.3898 50.5778C98.0987 50.4995 99.913 52.341 99.9959 "
    "55.1839C100.078 58.0277 98.3835 61.2256 96.1344 64.856C93.6937 68.7957 90.9621 "
    "73.0123 87.6383 76.9491C84.3148 80.8856 81.2604 83.8782 76.5991 83.8786C72.4243 "
    "83.8786 69.4869 81.1043 69.283 76.0254C69.1768 73.364 69.6804 67.6405 70.0602 "
    "63.1673C70.5 57.9875 71.0315 52.9861 71.403 49.6786C67.7337 56.3979 60.0101 70.4676 "
    "56.5348 75.9603C53.1343 81.3339 51.4774 83.2269 47.8882 83.2275C44.2977 83.2275 "
    "42.7226 80.6416 42.6717 76.7497C42.6142 72.5285 45.7852 47.1821 46.8587 38.737C45.1183 "
    "42.4616 40.839 51.6056 38.1551 57.0435C35.5587 62.3055 31.204 71.3978 28.0436 "
    "76.6357C25.7668 80.4094 23.2092 83.2273 19.4173 83.2275C15.6252 83.2275 13.4847 "
    "80.6784 13.4847 76.5788C13.4847 72.4794 14.6716 65.6492 15.9465 57.1777C16.5839 "
    "53.0781 17.3108 48.6133 18.1315 43.8761C18.7324 40.448 19.7764 34.4169 20.4183 "
    "30.7129C17.502 35.2539 12.2536 43.4278 10.6567 45.8903C8.88113 48.6291 7.28747 "
    "50.626 4.64681 50.6266C1.7329 50.6266 0.000532901 48.3522 0 45.7113C0 43.0703 1.34323 "
    "41.0344 3.52376 37.4512C6.32403 32.8465 11.3578 26.57 14.1154 23.2747C17.3656 "
    "19.3912 20.6139 16.1219 24.6257 16.1214Z"
)

# The official gradient, verbatim coordinates and stops from muse-icon-official.svg.
GRADIENT = """<linearGradient id="muse-mark-gradient" x1="133.245" y1="109.046" x2="24.9203" y2="-12.5565" gradientUnits="userSpaceOnUse">
<stop offset="0.254808" stop-color="#0082FB"/>
<stop offset="0.697115" stop-color="#0064E0"/>
<stop offset="1" stop-color="#0040DC"/>
</linearGradient>"""

BLACK = (14, 14, 14)
WHITE = (245, 245, 245)
GREY = (150, 150, 150)
DIMGREY = (110, 110, 110)

TITLE = "muse"
SUBTITLE = "the ultimate guide to muse"
CHIPS = ["spark  ·  wonder  ·  spaces  ·  voice", "mail  ·  wallet  ·  connectors  ·  charm"]
FOOTER = "jeremedotxyz  ·  dec 2026"


def _font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


def make_png():
    img = Image.new("RGB", (WIDTH, HEIGHT), BLACK)
    draw = ImageDraw.Draw(img)
    mark = Image.open(ASSETS / "muse-mark-color.png")
    bbox = mark.split()[3].getbbox()
    mark = mark.crop(bbox)
    mark = mark.resize((620, round(620 * mark.height / mark.width)), Image.LANCZOS)
    img.paste(mark, (700, 120), mark)
    draw.rectangle([64, 78, 164, 86], fill=WHITE)
    draw.text((64, 130), TITLE, font=_font(140), fill=WHITE)
    draw.text((66, 300), SUBTITLE, font=_font(44, bold=False), fill=GREY)
    draw.text((66, 380), CHIPS[0], font=_font(32, bold=False), fill=DIMGREY)
    draw.text((66, 428), CHIPS[1], font=_font(32, bold=False), fill=DIMGREY)
    draw.text((66, 552), FOOTER, font=_font(30, bold=False), fill=GREY)
    img.save(ASSETS / "social-preview.png")


def make_svg():
    # the mark's visible extent in path coords starts at y ~16.08; the
    # translate backs that out so the svg matches the png placement.
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640">
  <defs>{GRADIENT}</defs>
  <rect width="1280" height="640" fill="#0e0e0e"/>
  <g transform="translate(700,20.3) scale(6.2)"><path d="{MARK_PATH}" fill="url(#muse-mark-gradient)"/></g>
  <rect x="64" y="78" width="100" height="8" fill="#f5f5f5"/>
  <text x="64" y="250" font-family="DejaVu Sans, sans-serif" font-size="140" font-weight="bold" fill="#f5f5f5">muse</text>
  <text x="66" y="330" font-family="DejaVu Sans, sans-serif" font-size="44" fill="#969696">the ultimate guide to muse</text>
  <text x="66" y="406" font-family="DejaVu Sans, sans-serif" font-size="32" fill="#6e6e6e">spark  ·  wonder  ·  spaces  ·  voice</text>
  <text x="66" y="454" font-family="DejaVu Sans, sans-serif" font-size="32" fill="#6e6e6e">mail  ·  wallet  ·  connectors  ·  charm</text>
  <text x="66" y="576" font-family="DejaVu Sans, sans-serif" font-size="30" fill="#969696">jeremedotxyz  ·  dec 2026</text>
</svg>
"""
    (ASSETS / "social-preview.svg").write_text(svg)


if __name__ == "__main__":
    make_png()
    make_svg()
    print("wrote docs/assets/social-preview.png and social-preview.svg")
