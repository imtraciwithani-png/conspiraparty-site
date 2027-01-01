
"""Render Conspiraparty share cards in the current doodle brand."""
from pathlib import Path
import zlib
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CREAM = "#FEF6EC"
INK = "#1A1A1A"
BOLD = ROOT / "assets/doodle/Poppins-Bold.ttf"
REGULAR = ROOT / "assets/doodle/Poppins-Regular.ttf"
CAST = ["agent", "pigeon", "alien", "bigfoot", "cat", "lizard", "mothman", "red-string"]

def font(size, bold=True):
    return ImageFont.truetype(str(BOLD if bold else REGULAR), size)

def choose(key):
    k = key.lower()
    rules = [
        (r"pigeon|bird", "pigeon"),
        (r"bigfoot|cryptid|sasquatch|grand-canyon", "bigfoot"),
        (r"ufo|alien|roswell|area-51|bermuda", "alien"),
        (r"cat|gift|valentine|galentine", "cat"),
        (r"lizard|office", "lizard"),
        (r"moth|christmas|halloween|winter|point-pleasant", "mothman"),
        (r"powerpoint|ppt|theory", "red-string"),
    ]
    import re
    for pattern, name in rules:
        if re.search(pattern, k):
            return f"assets/doodle/v2/{name}.webp"
    return f"assets/doodle/v2/{CAST[zlib.crc32(key.encode()) % len(CAST)]}.webp"

def wrap(draw, text, ft, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if cur and draw.textlength(trial, font=ft) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines

def fit_text(draw, text, width, height, start=58, minimum=24, bold=True):
    for size in range(start, minimum - 1, -2):
        ft = font(size, bold)
        lines = wrap(draw, text, ft, width)
        if len(lines) * size * 1.23 <= height and all(draw.textlength(x, font=ft) <= width for x in lines):
            return ft, lines, size
    ft = font(minimum, bold)
    lines = wrap(draw, text, ft, width)
    limit = max(1, int(height / (minimum * 1.23)))
    if len(lines) > limit:
        lines = lines[:limit]
        while lines[-1] and draw.textlength(lines[-1] + "…", font=ft) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + "…"
    return ft, lines, minimum

def paste_art(canvas, path, box):
    im = Image.open(path if str(path).startswith("/") else ROOT / path).convert("RGBA")
    if im.getchannel("A").getextrema()[0] < 255:
        bb = im.getchannel("A").getbbox()
        if bb:
            im = im.crop(bb)
    x, y, w, h = box
    scale = min(w / im.width, h / im.height)
    im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.Resampling.LANCZOS)
    pos = (round(x + (w - im.width) / 2), round(y + (h - im.height) / 2))
    canvas.alpha_composite(im, pos)

def brand(canvas, x=54, y=38, size=66):
    eye = Image.open(ROOT / "img/brand/eye-110.png").convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    canvas.alpha_composite(eye, (x, y))
    ImageDraw.Draw(canvas).text((x + size + 14, y + size / 2), "ConspiraParty™", font=font(round(size * .48)), fill=INK, anchor="lm")

def render_card(title, art, subtitle="", size=(1200, 630), accent="#A9D6F2", footer="conspiraparty.com"):
    w, h = size
    canvas = Image.new("RGBA", size, CREAM)
    d = ImageDraw.Draw(canvas)
    colors = ["#E66455", "#FED43B", "#65B5E4", "#A9D6F2"]
    for i, c in enumerate(colors):
        d.rectangle((i * w // 4, 0, (i + 1) * w // 4, 10), fill=c)
    if w >= h:
        brand(canvas)
        d.rounded_rectangle((750, 100, 1150, 570), radius=48, fill=accent)
        paste_art(canvas, art, (770, 120, 360, 430))
        ft, lines, sz = fit_text(d, title, 650, 300 if subtitle else 370, start=58, minimum=30)
        y = 145
        total = len(lines) * sz * 1.23
        if not subtitle:
            y = 145 + max(0, (370 - total) / 2)
        for line in lines:
            d.text((58, y), line, font=ft, fill=INK)
            y += sz * 1.23
        if subtitle:
            sf, sl, ss = fit_text(d, subtitle, 640, 110, start=27, minimum=20, bold=False)
            y += 18
            for line in sl[:3]:
                d.text((58, y), line, font=sf, fill=INK)
                y += ss * 1.25
        d.text((58, h - 48), footer, font=font(23, False), fill=INK, anchor="lm")
    else:
        brand(canvas, 60, 55, 88)
        ft, lines, sz = fit_text(d, title, w - 120, 390, start=76, minimum=40)
        y = 190
        for line in lines:
            tw = d.textlength(line, font=ft)
            d.text(((w - tw) / 2, y), line, font=ft, fill=INK)
            y += sz * 1.23
        top = int(y + 45)
        bottom = h - 130
        d.rounded_rectangle((90, top, w - 90, bottom), radius=65, fill=accent)
        paste_art(canvas, art, (130, top + 35, w - 260, bottom - top - 70))
        d.text((w / 2, h - 70), footer, font=font(30, False), fill=INK, anchor="mm")
    return canvas.convert("RGB")

def save_card(canvas, out):
    out = ROOT / out if not str(out).startswith("/") else Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix == ".webp":
        canvas.save(out, "WEBP", quality=80, method=4)
    else:
        canvas.save(out, "JPEG", quality=82, optimize=True)
