#!/usr/bin/env python3
"""Build the free winter-storm checklist PDF and its page images.

US Letter, one page, black ink on white so it still reads if printed
in black and white. Safety lines are plain. The joke stays in the
subtitle, outside the carbon monoxide box.

Sources for the checklist wording:
  https://www.ready.gov/winter-weather
  https://www.ready.gov/power-outages
  https://www.ready.gov/food
  https://www.ready.gov/water
  https://www.weather.gov/safety/winter
  https://www.redcross.org/get-help/how-to-prepare-for-emergencies/types-of-emergencies/winter-storm.html
  https://www.redcross.org/get-help/how-to-prepare-for-emergencies/types-of-emergencies/winter-storm/frozen-pipes.html
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "downloads" / "free-winter-storm-checklist.pdf"
IMG = ROOT / "assets" / "img" / "free-winter-storm-guide.jpg"
OG = ROOT / "assets" / "og" / "free-winter-storm-guide.jpg"
PIN = ROOT / "assets" / "pins" / "free-winter-storm-guide-pin.jpg"

pdfmetrics.registerFont(TTFont("Anton", str(FONT_DIR / "Anton-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Inter", str(FONT_DIR / "Inter-Regular.ttf")))
pdfmetrics.registerFont(TTFont("InterBold", str(FONT_DIR / "Inter-Bold.ttf")))

PAGE_W, PAGE_H = letter
MARGIN = 0.5 * inch


def wrap(c, text, font, size, max_w):
    c.setFont(font, size)
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if c.stringWidth(trial, font, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines or [""]


def section_bar(c, text, x, y, width):
    c.setFillColorRGB(0, 0, 0)
    c.rect(x, y - 3, width, 15, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont("Anton", 10)
    c.drawString(x + 5, y, text)
    return y - 18


def draw_checks(c, items, x, y, width, size=8, leading=10.2):
    text_w = width - 14
    for item in items:
        lines = wrap(c, item, "InterBold", size, text_w)
        c.setStrokeColorRGB(0, 0, 0)
        c.setFillColorRGB(1, 1, 1)
        c.setLineWidth(1)
        c.rect(x, y - 1, 8, 8, fill=1, stroke=1)
        c.setFillColorRGB(0, 0, 0)
        for i, line in enumerate(lines):
            c.setFont("InterBold", size)
            c.drawString(x + 12, y, line)
            y -= leading
        y -= 1.6
    return y


def draw_paragraph(c, text, x, y, width, font="InterBold", size=8, leading=10.2):
    c.setFillColorRGB(0, 0, 0)
    for line in wrap(c, text, font, size, width):
        c.setFont(font, size)
        c.drawString(x, y, line)
        y -= leading
    return y


BEFORE = [
    "Water: at least 1 gallon per person per day for several days, for drinking and sanitation.",
    "More water for children, nursing mothers, people who are sick, and pets.",
    "No-cook food for several days: canned meat, fruit, vegetables, peanut butter, granola, shelf-stable milk.",
    "Manual can opener. Pick food people will actually eat.",
    "Infant food. Ready-to-feed formula if you use formula.",
    "About a month of medications, plus a written list of names and doses.",
    "A plan for refrigerated medicine and any device that needs power.",
    "A flashlight for every person, extra batteries, and a battery radio.",
    "Phones charged, plus a power bank.",
    "Pet food, water, and medications. Carrier or leash if you may have to leave.",
    "Diapers, if you need them, and a comfort item for kids.",
    "Cash in small bills. Copies of IDs, insurance, and medical records in a portable container.",
    "Car kit: blankets, warm clothes, water, snacks, flashlight, jumper cables, sand or cat litter, scraper, shovel, first aid.",
    "Gas tank full. Tell someone your route. Test smoke and CO alarms (battery backup).",
]

DURING = [
    "Layers, a hat, dry clothes. Close unused rooms. Towels under doors. Curtains closed.",
    "If the house is dangerously cold, go to a friend, a library, or a warming center.",
    "Frostbite: numbness, white or grayish-yellow skin, firm or waxy skin. Warm gently. Do not rub.",
    "Hypothermia: shivering, confusion, slurred speech, drowsiness. Under 95°F is an emergency.",
    "Keep the fridge and freezer closed. Closed fridge: about 4 hours. Full freezer: about 48 hours.",
    "Let cold water drip from faucets on exposed pipes. Open sink cabinets. Move cleaners up high.",
    "Keep the thermostat the same day and night. If you leave, do not set heat below 55°F.",
    "Frozen pipe: leave the faucet open. Thaw with a hair dryer or hot towels. No open flame.",
    "Burst pipe: shut off the main water valve.",
]

AFTER = [
    "Perishable food at 40°F or higher for 2 hours or more: throw it out. When in doubt, throw it out.",
    "Power out more than a day: discard refrigerated medicine unless the label says otherwise. Call a pharmacist.",
    "Check on neighbors, especially older adults and babies.",
    "Stay off the roads if you can. Stay away from downed power lines.",
]

WARNINGS = [
    "Never use a generator, grill, camp stove, or any gasoline, propane, natural gas, or charcoal device inside a home, garage, basement, crawlspace, porch, tent, or camper.",
    "A generator stays outdoors, at least 20 feet from windows, doors, and attached garages. Never plug it into a wall outlet. Keep it dry. Let it cool before you refuel.",
    "Never heat your home with a gas oven or stovetop.",
    "Carbon monoxide has no color and no smell. It can kill people and pets.",
    "Signs: headache, dizziness, weakness, nausea, vomiting, confusion, trouble breathing. It can feel like the flu.",
    "If anyone feels sick, dizzy, or weak: get everyone, including pets, outside now. Call 911 from outside. Stay out until responders say it is safe.",
]


def build_pdf():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(OUT), pagesize=letter)
    c.setTitle("Free Winter Storm Checklist — Conspiraparty")
    c.setAuthor("Conspiraparty")
    c.setFillColorRGB(1, 1, 1)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    y = PAGE_H - MARGIN
    c.setFillColorRGB(0, 0, 0)
    c.rect(MARGIN, y - 22, PAGE_W - 2 * MARGIN, 26, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont("Anton", 16)
    c.drawString(MARGIN + 8, y - 16, "WINTER STORM CHECKLIST")
    c.setFont("InterBold", 8)
    c.drawRightString(PAGE_W - MARGIN - 8, y - 14, "1 PAGE  ·  FREE")
    y -= 36

    c.setFillColorRGB(0, 0, 0)
    c.setFont("Inter", 8)
    subtitle = "My old plan was panic, then buy bread. This one fits on a page. Not paranoid. Just tired of being surprised."
    for line in wrap(c, subtitle, "Inter", 8, PAGE_W - 2 * MARGIN):
        c.drawString(MARGIN, y, line)
        y -= 10
    y -= 6

    col_gap = 12
    col_w = (PAGE_W - 2 * MARGIN - col_gap) / 2
    left_x = MARGIN
    right_x = MARGIN + col_w + col_gap
    top = y

    y_left = section_bar(c, "BEFORE THE STORM", left_x, top, col_w)
    y_left = draw_checks(c, BEFORE, left_x, y_left, col_w)

    y_right = section_bar(c, "DURING AN OUTAGE", right_x, top, col_w)
    y_right = draw_checks(c, DURING, right_x, y_right, col_w)

    y = min(y_left, y_right) - 14
    warn_h_guess = 130
    if y - warn_h_guess < MARGIN + 78:
        raise SystemExit(f"Checklist overflow before warning box (y={y:.1f})")

    # section_bar draws upward from the baseline, so the frame starts above it.
    box_top = y + 16
    inner_x = MARGIN + 8
    inner_w = PAGE_W - 2 * MARGIN - 16
    y = section_bar(c, "CARBON MONOXIDE — READ THIS", inner_x, y, inner_w)
    y -= 2
    for line in WARNINGS:
        y = draw_paragraph(c, line, inner_x, y, inner_w, size=8, leading=10)
        y -= 1.5
    box_bottom = y - 6
    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(1.75)
    c.rect(MARGIN, box_bottom, PAGE_W - 2 * MARGIN, box_top - box_bottom, fill=0, stroke=1)
    y = box_bottom - 16

    y = section_bar(c, "AFTER", MARGIN, y, PAGE_W - 2 * MARGIN)
    y = draw_checks(c, AFTER, MARGIN, y, PAGE_W - 2 * MARGIN, size=8, leading=10.2)
    y -= 4
    if y < MARGIN + 22:
        raise SystemExit(f"Checklist overflow at footer (y={y:.1f})")

    c.setFillColorRGB(0, 0, 0)
    c.setFont("Inter", 8)
    c.drawString(MARGIN, 50, "Sources: Ready.gov, National Weather Service, and the American Red Cross. Not medical advice. In an emergency, call 911.")
    c.drawString(MARGIN, 36, "conspiraparty.com/free-winter-storm-guide.html   ·   personal use   ·   one page")
    c.showPage()
    c.save()

    from pypdf import PdfReader

    reader = PdfReader(str(OUT))
    if len(reader.pages) != 1:
        raise SystemExit(f"Expected 1 page, got {len(reader.pages)}")
    box = reader.pages[0].mediabox
    width = float(box.width)
    height = float(box.height)
    if abs(width - 612) > 1 or abs(height - 792) > 1:
        raise SystemExit(f"Expected US Letter, got {width} x {height}")
    print(f"pdf {OUT} pages=1 size={OUT.stat().st_size}")


def _font(path, size):
    return ImageFont.truetype(str(path), size)


def _checkbox_rows(draw, labels, x, y, width, font, fill="#111111", gap=36):
    for label in labels:
        draw.rectangle([x, y, x + 22, y + 22], outline=fill, width=3)
        draw.text((x + 34, y - 2), label, font=font, fill=fill)
        y += gap
    return y


def build_images():
    anton = FONT_DIR / "Anton-Regular.ttf"
    elite = FONT_DIR / "SpecialElite-Regular.ttf"
    inter = FONT_DIR / "Inter-Bold.ttf"
    cream, ink, red = "#F3ECDD", "#111111", "#C8102E"

    cover = Image.new("RGB", (800, 1035), cream)
    d = ImageDraw.Draw(cover)
    d.rectangle([18, 18, 782, 1017], outline=ink, width=6)
    d.rectangle([36, 36, 764, 118], fill=ink)
    d.text((400, 78), "FREE CHECKLIST", font=_font(anton, 42), fill="#F3ECDD", anchor="mm")
    d.text((48, 150), "WINTER", font=_font(anton, 92), fill=ink)
    d.text((48, 240), "STORM", font=_font(anton, 92), fill=ink)
    guide_font = _font(anton, 92)
    d.text((48, 332), "GUIDE", font=guide_font, fill=red)
    guide_box = d.textbbox((48, 332), "GUIDE", font=guide_font)
    bar_y = guide_box[3] + 16
    d.rectangle([48, bar_y, 220, bar_y + 8], fill=red)
    subtitle = "Not paranoid.\nJust tired of being surprised."
    d.multiline_text((48, bar_y + 24), subtitle, font=_font(elite, 26), fill=ink, spacing=6)
    labels = [
        "Water and no-cook food",
        "Meds, lights, power bank",
        "Pets, kids, cash, papers",
        "Car kit and a full gas tank",
        "Stay warm. Fridge stays shut.",
        "Generators stay outside.",
    ]
    _checkbox_rows(d, labels, 48, 620, 700, _font(inter, 28), gap=48)
    d.rectangle([36, 940, 764, 1000], fill=ink)
    d.text((400, 970), "CONSPIRAPARTY.COM", font=_font(anton, 28), fill="#F3ECDD", anchor="mm")
    IMG.parent.mkdir(parents=True, exist_ok=True)
    cover.save(IMG, "JPEG", quality=90, optimize=True)

    og = Image.new("RGB", (1200, 630), cream)
    g = ImageDraw.Draw(og)
    g.rectangle([16, 16, 1184, 614], outline=red, width=8)
    card = cover.resize((430, 556), Image.Resampling.LANCZOS)
    og.paste(card, (36, 37))
    g.text((500, 150), "WINTER STORM", font=_font(anton, 72), fill=ink)
    g.text((500, 230), "GUIDE", font=_font(anton, 84), fill=red)
    g.rectangle((500, 330, 680, 338), fill=red)
    g.multiline_text(
        (500, 360),
        "Free printable checklist.\nNot paranoid. Just tired\nof being surprised.",
        font=_font(elite, 28),
        fill=ink,
        spacing=8,
    )
    g.text((500, 520), "conspiraparty.com", font=_font(inter, 26), fill=ink)
    OG.parent.mkdir(parents=True, exist_ok=True)
    og.save(OG, "JPEG", quality=90, optimize=True)

    pin = Image.new("RGB", (800, 1200), cream)
    p = ImageDraw.Draw(pin)
    p.rectangle([18, 18, 782, 1182], outline=ink, width=6)
    p.rectangle([36, 36, 764, 130], fill=ink)
    p.text((400, 84), "FREE PRINTABLE", font=_font(anton, 40), fill="#F3ECDD", anchor="mm")
    p.text((48, 170), "WINTER", font=_font(anton, 96), fill=ink)
    p.text((48, 266), "STORM", font=_font(anton, 96), fill=ink)
    pin_guide = _font(anton, 96)
    p.text((48, 362), "GUIDE", font=pin_guide, fill=red)
    pin_box = p.textbbox((48, 362), "GUIDE", font=pin_guide)
    pin_bar = pin_box[3] + 18
    p.rectangle([48, pin_bar, 230, pin_bar + 10], fill=red)
    p.multiline_text((48, pin_bar + 28), "Not paranoid.\nJust tired of being surprised.", font=_font(elite, 28), fill=ink, spacing=8)
    _checkbox_rows(
        p,
        [
            "Water and no-cook food",
            "Meds, flashlights, batteries",
            "Phone power bank",
            "Pets, kids, cash, papers",
            "Car kit. Gas tank full.",
            "Fridge and freezer stay closed",
            "Generators stay outside.",
        ],
        48,
        680,
        700,
        _font(inter, 30),
        gap=52,
    )
    p.rectangle([36, 1088, 764, 1160], fill=ink)
    p.text((400, 1124), "CONSPIRAPARTY.COM", font=_font(anton, 32), fill="#F3ECDD", anchor="mm")
    PIN.parent.mkdir(parents=True, exist_ok=True)
    pin.save(PIN, "JPEG", quality=90, optimize=True)
    print(f"images {IMG.name} {OG.name} {PIN.name}")


if __name__ == "__main__":
    build_pdf()
    build_images()
