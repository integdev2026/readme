"""Fit an image to 1080x1350 and add the integPRO brand band (logo + phone) at the bottom.

Usage: python3 brand.py INPUT OUTPUT [--fit pad|crop]
  pad  (default) keeps the whole image and fills spare space with the brand cream colour.
  crop fills the frame by cropping the edges (good for photos).
Needs Pillow (pip install pillow).
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BAND_H = 150
PHONE = "1300 60 50 22"
NAVY = (31, 41, 61)
GOLD = (154, 130, 70)
CREAM = (251, 249, 245)
HERE = Path(__file__).resolve().parent
LOGO = HERE.parent / "assets" / "logo.png"


def font(size):
    for f in ("DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "Arial Bold.ttf", "arialbd.ttf", "LiberationSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def main(src, dst, fit="pad"):
    im = Image.open(src).convert("RGB")
    area_h = H - BAND_H
    canvas = Image.new("RGB", (W, H), CREAM)
    if fit == "crop":
        s = max(W / im.width, area_h / im.height)
        r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        l, t = (r.width - W) // 2, (r.height - area_h) // 2
        canvas.paste(r.crop((l, t, l + W, t + area_h)), (0, 0))
    else:
        s = min(W / im.width, area_h / im.height)
        r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        canvas.paste(r, ((W - r.width) // 2, (area_h - r.height) // 2))

    d = ImageDraw.Draw(canvas)
    y0 = H - BAND_H
    d.rectangle((0, y0, W, H), fill=(255, 255, 255))
    d.rectangle((0, y0, W, y0 + 6), fill=GOLD)

    logo = Image.open(LOGO).convert("RGBA")
    logo.thumbnail((420, BAND_H - 60))
    canvas.paste(logo, (50, y0 + 6 + (BAND_H - 6 - logo.height) // 2), logo)

    f_lab, f_num = font(24), font(46)
    lab, num = "Call us", PHONE
    nw = d.textlength(num, font=f_num)
    lw = d.textlength(lab, font=f_lab)
    right = W - 50
    d.text((right - lw, y0 + 32), lab, font=f_lab, fill=GOLD)
    d.text((right - nw, y0 + 64), num, font=f_num, fill=NAVY)

    canvas.save(dst, "JPEG", quality=88, optimize=True)
    print(dst)


if __name__ == "__main__":
    a = sys.argv[1:]
    fit = "crop" if "--fit" in a and a[a.index("--fit") + 1] == "crop" else "pad"
    main(a[0], a[1], fit)
