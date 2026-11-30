#!/usr/bin/env python3
"""Draws the images that sit inside posts: assets/img/<slug>-<n>.png
Wide flat illustrations (1600x900) and tall summary cards (1200x1500, Pinterest-friendly).
Run:  python3 _src/inpost.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from art import DK, MD, LT, CREAM, GOLD, GOLD2, CORAL, INK, GREY, SAND, SKY, S, sc, rect, shadow, poly, line, circle, bars

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img"
FONTS = ROOT / "_src" / "fonts"


def serif(size):
    return ImageFont.truetype(str(FONTS / "Newsreader-700.ttf"), size * S)


def sans(size, weight="Regular"):
    f = ImageFont.truetype(str(FONTS / "SourceSans3[wght].ttf"), size * S)
    f.set_variation_by_name(weight)
    return f


def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=font, fill=fill, anchor=anchor)


def wrap(d, s, font, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width * S:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur]


def save(im, name, size):
    im.resize(size, Image.LANCZOS).save(OUT / name, optimize=True)
    print("drew", name)


# ---------- wide illustrations ----------

def wide(split=640):
    W, H = 1600, 900
    im = Image.new("RGB", (W * S, H * S), DK)
    d = ImageDraw.Draw(im)
    d.rectangle([0, split * S, W * S, H * S], fill=MD)
    return im, d


def ai_source():
    im, d = wide()
    shadow(d, [200, 180, 860, 520], 40)
    rect(d, [200, 180, 860, 520], CREAM, 40)
    poly(d, [(290, 515), (290, 630), (400, 515)], CREAM)
    bars(d, 260, 250, [520, 440, 560, 300], gap=56, h=18)
    rect(d, [260, 418, 560, 436], CORAL)
    # source document
    shadow(d, [1000, 150, 1360, 640], 8)
    rect(d, [1000, 150, 1360, 640], CREAM, 8)
    rect(d, [1040, 200, 1250, 228], DK)
    bars(d, 1040, 270, [280, 240, 280, 200, 260, 220, 280, 180], gap=40)
    # magnifier
    circle(d, 1000, 470, 130, GOLD)
    circle(d, 1000, 470, 100, SKY)
    rect(d, [945, 440, 1055, 454], DK)
    rect(d, [945, 480, 1025, 494], DK)
    line(d, [(1090, 565), (1230, 720)], GOLD2, 44)
    return im


def subs_sort():
    im, d = wide(600)
    labels = [("KEEP", LT), ("CANCEL", CORAL), ("DOWNGRADE", GOLD)]
    for i, (lab, col) in enumerate(labels):
        x = 170 + i * 460
        shadow(d, [x, 380, x + 340, 760], 18)
        rect(d, [x, 380, x + 340, 760], col, 18)
        rect(d, [x - 20, 360, x + 360, 410], INK if col != GOLD else GOLD2, 10)
        text(d, (x + 170, 560), lab, sans(46, "Bold"), CREAM if col != GOLD else INK, "mm")
        for k in range(2):
            cx, cy = x + 90 + k * 140, 270 - k * 50 - i * 10
            rect(d, [cx, cy, cx + 120, cy + 74], CREAM, 10)
            rect(d, [cx, cy + 16, cx + 120, cy + 30], INK)
            rect(d, [cx + 14, cy + 46, cx + 60, cy + 58], GREY)
    return im


def license_lien():
    im, d = wide()
    shadow(d, [260, 120, 760, 780], 10)
    rect(d, [260, 120, 760, 780], CREAM, 10)
    text(d, (510, 190), "CONTRACT", sans(40, "Bold"), INK, "mm")
    bars(d, 310, 250, [400, 360, 400, 320, 380], gap=40)
    rect(d, [300, 470, 720, 640], SAND, 8)
    text(d, (510, 515), "Pre-lien notice", serif(40), INK, "mm")
    bars(d, 340, 560, [340, 300], gap=36, col=GOLD2)
    line(d, [(320, 730), (420, 700), (480, 735), (560, 705)], DK, 6)
    # calendar
    shadow(d, [930, 220, 1350, 640], 26)
    rect(d, [930, 220, 1350, 640], CREAM, 26)
    rect(d, [930, 220, 1350, 330], CORAL, 26)
    rect(d, [930, 300, 1350, 330], CORAL)
    for x in (1020, 1260):
        rect(d, [x - 14, 190, x + 14, 260], INK, 10)
    text(d, (1140, 470), "10", serif(170), DK, "mm")
    text(d, (1140, 590), "DAYS", sans(40, "Bold"), INK, "mm")
    return im


def cleaning_day():
    im, d = wide(600)
    # timeline bar
    rect(d, [140, 420, 1460, 470], CREAM, 25)
    rect(d, [260, 420, 1340, 470], GOLD, 0)
    for x, t, lab in [(200, "8:00", "Drop-off"), (1400, "3:00", "Pickup")]:
        circle(d, x, 445, 46, CORAL)
        text(d, (x, 340), t, serif(56), CREAM, "mm")
        text(d, (x, 540), lab, sans(36, "SemiBold"), CREAM, "mm")
    text(d, (800, 340), "8:30 – 2:30", serif(64), GOLD, "mm")
    text(d, (800, 540), "your work window", sans(38, "SemiBold"), CREAM, "mm")
    # bus + spray bottle
    rect(d, [180, 660, 520, 820], GOLD, 24)
    for x in (220, 310, 400):
        rect(d, [x, 690, x + 70, 740], SKY, 6)
    circle(d, 260, 830, 34, INK); circle(d, 450, 830, 34, INK)
    rect(d, [1180, 690, 1290, 860], SKY, 16)
    rect(d, [1200, 640, 1260, 690], CREAM)
    poly(d, [(1200, 640), (1330, 640), (1330, 670), (1260, 670)], CREAM)
    rect(d, [1200, 740, 1270, 800], CREAM, 6)
    return im


def bid_receipt():
    im, d = wide()
    shadow(d, [470, 70, 1130, 860], 6)
    rect(d, [470, 70, 1130, 860], CREAM, 6)
    text(d, (520, 120), "BID: worked example", sans(36, "Bold"), DK)
    rows = [("Materials", "$4,000"), ("+ 10% waste", "$400"), ("Labor", "$3,200"),
            ("Delivery + dumpster", "$350"), ("Permit", "$180")]
    f = sans(36, "Regular")
    for i, (a, b) in enumerate(rows):
        y = 210 + i * 72
        text(d, (520, y), a, f, INK)
        text(d, (1080, y), b, f, INK, "ra")
        rect(d, [520, y + 54, 1080, y + 56], "#e4e1db")
    y = 210 + 5 * 72 + 10
    rect(d, [520, y, 1080, y + 6], INK)
    text(d, (520, y + 30), "Subtotal", sans(40, "Bold"), INK)
    text(d, (1080, y + 30), "$8,130", sans(40, "Bold"), INK, "ra")
    rect(d, [500, y + 120, 1100, y + 230], GOLD, 8)
    text(d, (800, y + 175), "+ overhead + profit ON TOP", sans(38, "Bold"), INK, "mm")
    # pencil + calculator
    line(d, [(1250, 760), (1450, 380)], GOLD, 40)
    poly(d, [(1235, 790), (1232, 740), (1270, 760)], GOLD2)
    rect(d, [140, 420, 370, 760], DK, 20)
    rect(d, [165, 445, 345, 520], SKY, 8)
    for r in range(3):
        for c in range(3):
            rect(d, [170 + c * 60, 545 + r * 65, 220 + c * 60, 590 + r * 65], CREAM if (r, c) != (2, 2) else GOLD, 6)
    return im


# ---------- tall summary cards ----------

def card(kicker, title, items, foot, numbered=True):
    W, H = 1200, 1500
    im = Image.new("RGB", (W * S, H * S), CREAM)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W * S, 430 * S], fill=DK)
    text(d, (90, 100), kicker.upper(), sans(34, "Bold"), GOLD)
    tf = serif(76)
    y = 160
    for ln in wrap(d, title, tf, 1020):
        text(d, (90, y), ln, tf, CREAM); y += 90
    y = 500
    gap = (1240 - 500) // len(items)
    for i, (head, sub) in enumerate(items, 1):
        circle(d, 140, y + 36, 42, GOLD if numbered else LT)
        text(d, (140, y + 36), str(i) if numbered else "✓", serif(46) if numbered else sans(46, "Bold"), INK, "mm")
        text(d, (220, y), head, sans(46, "Bold"), INK)
        for k, ln in enumerate(wrap(d, sub, sans(34), 880)[:2]):
            text(d, (220, y + 60 + k * 42), ln, sans(34), "#5d5850")
        y += gap
    d.rectangle([0, 1330 * S, W * S, H * S], fill=MD)
    text(d, (90, 1415), foot, sans(34, "SemiBold"), CREAM, "lm")
    text(d, (1110, 1415), "wildandresourceful.com", sans(32, "Regular"), SAND, "rm")
    return im


CARDS = {
    "check-ai-answers-before-you-use-them-2": card("Save this", "4 checks before you trust an AI answer", [
        ("Does it change?", "Prices, laws, hours: look it up on the official site."),
        ("Where's the source?", "Ask for it. If you can't open it, it's a guess."),
        ("Redo the numbers", "Totals, percents, dates: use your phone calculator."),
        ("Ask a second way", "New wording or another tool. Disagree? Slow down."),
    ], "About 2 minutes"),
    "find-cancel-forgotten-subscriptions-2": card("The 30-minute check", "Find the subscriptions you forgot about", [
        ("Pull 3 months", "Banks, cards, PayPal, Apple, Google Play, Amazon."),
        ("Highlight repeats", "Even when the amount changes a little."),
        ("Keep, cancel or downgrade", "Used it in the last 30 days? If not, cancel."),
        ("Cancel the right way", "In account settings. Deleting the app won't stop it."),
        ("Stop it next time", "Free trial end date goes in your calendar."),
    ], "Screenshot every cancellation"),
    "how-to-get-contractor-license-minnesota-2": card("Minnesota", "The contractor exam at a glance", [
        ("110 questions", "All multiple choice."),
        ("5.5 hours", "About 3 minutes per question."),
        ("70% to pass", "About 60% building code, the rest MN law and rules."),
        ("Open book", "Code book and reference manual provided. Know the big numbers cold."),
    ], "Fail? Wait 30 days, reapply", numbered=False),
    "start-house-cleaning-business-school-hours-2": card("Worked example", "Pricing your first clean", [
        ("3 bed, 2 bath", "Cleaned every two weeks."),
        ("About 2.5 hours", "Time yourself on your own house first."),
        ("Fits school hours", "Inside the 8:30 to 2:30 window."),
        ("$145 flat", "A number you can say out loud without flinching."),
    ], "Then ask for one referral", numbered=False),
    "write-contractor-bid-without-underpricing-2": card("Before you send it", "5 lines bids forget", [
        ("Waste and overage", "Around 10% on materials, more on cut-heavy jobs."),
        ("Delivery and dump fees", "Lumber drop, dumpster, dump runs."),
        ("Drive time and setup", "45 minutes away is 1.5 paid hours a day."),
        ("Permits and inspections", "Find the fee before you bid."),
        ("Overhead and profit", "On top of the subtotal, not inside it."),
    ], "Change orders: in writing, signed"),
}

WIDE = {
    "check-ai-answers-before-you-use-them-1": ai_source,
    "find-cancel-forgotten-subscriptions-1": subs_sort,
    "how-to-get-contractor-license-minnesota-1": license_lien,
    "start-house-cleaning-business-school-hours-1": cleaning_day,
    "write-contractor-bid-without-underpricing-1": bid_receipt,
}

if __name__ == "__main__":
    for name, fn in WIDE.items():
        save(fn(), f"{name}.png", (1600, 900))
    for name, im in CARDS.items():
        save(im, f"{name}.png", (1200, 1500))
