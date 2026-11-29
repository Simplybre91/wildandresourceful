#!/usr/bin/env python3
"""Draws the flat category illustrations in assets/img/cat-<name>.png.
Run:  python3 _src/art.py
"""
import pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img"
W, H, S = 1600, 900, 2  # drawn at 2x then shrunk for smooth edges

DK, MD, LT = "#1f4a35", "#2d6649", "#3d7a5a"
CREAM, GOLD, GOLD2, CORAL, INK, GREY, SAND, SKY = "#faf8f3", "#e8b44a", "#b8862c", "#d9654b", "#1f1b16", "#8c877e", "#f2d49c", "#cfe0d3"


def canvas(split=640):
    im = Image.new("RGB", (W * S, H * S), DK)
    d = ImageDraw.Draw(im)
    d.rectangle([0, split * S, W * S, H * S], fill=MD)
    return im, d


def sc(pts):
    return [v * S for v in pts]


def rect(d, box, fill, r=0):
    d.rounded_rectangle(sc(box), radius=r * S, fill=fill)


def shadow(d, box, r=0):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(sc([x0 + 14, y0 + 14, x1 + 14, y1 + 14]), radius=r * S, fill="#173a29")


def poly(d, pts, fill):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)


def line(d, pts, fill, w):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S, joint="curve")


def circle(d, cx, cy, r, fill):
    d.ellipse(sc([cx - r, cy - r, cx + r, cy + r]), fill=fill)


def bars(d, x, y, widths, gap=34, h=14, col=GREY):
    for i, w in enumerate(widths):
        rect(d, [x, y + i * gap, x + w, y + i * gap + h], col)


def outdoors():
    im, d = canvas(600)
    circle(d, 1230, 230, 110, GOLD)
    poly(d, [(0, 600), (380, 250), (700, 600)], LT)
    poly(d, [(420, 600), (820, 180), (1250, 600)], "#4b8a68")
    poly(d, [(700, 285), (820, 180), (930, 300), (860, 270), (800, 310), (760, 270)], CREAM)
    rect(d, [0, 600, 1600, 900], MD)
    d.ellipse(sc([300, 680, 1300, 860]), fill="#5b9bb0")
    for x, y, s in [(130, 600, 1.2), (1380, 610, 1.4), (1500, 640, 1.0), (240, 650, 0.9)]:
        rect(d, [x - 12 * s, y - 10, x + 12 * s, y + 60 * s], "#5a3e26")
        for k in range(3):
            w, t = (110 - k * 25) * s, y - (40 + k * 70) * s
            poly(d, [(x - w, t + 120 * s), (x, t - 20 * s), (x + w, t + 120 * s)], DK if k % 2 else "#183b2a")
    line(d, [(1330, 860), (1010, 560)], INK, 8)
    line(d, [(1010, 560), (980, 770)], CREAM, 2)
    circle(d, 980, 772, 9, CORAL)
    return im


def tech():
    im, d = canvas()
    shadow(d, [300, 170, 1150, 700], 24)
    rect(d, [300, 170, 1150, 700], INK, 24)
    rect(d, [330, 200, 1120, 670], CREAM, 8)
    rect(d, [360, 230, 1090, 290], DK, 4)
    bars(d, 380, 330, [300, 420, 260], gap=44)
    rect(d, [780, 330, 1090, 520], SAND, 6)
    circle(d, 935, 425, 55, GOLD)
    rect(d, [380, 560, 600, 620], CORAL, 6)
    poly(d, [(220, 700), (1230, 700), (1290, 760), (160, 760)], "#c9c4ba")
    rect(d, [640, 700, 810, 718], GREY, 4)
    shadow(d, [1200, 330, 1420, 760], 30)
    rect(d, [1200, 330, 1420, 760], INK, 30)
    rect(d, [1218, 370, 1402, 715], CREAM, 6)
    rect(d, [1240, 395, 1380, 470], GOLD, 6)
    bars(d, 1240, 500, [130, 100, 120, 80], gap=40)
    rect(d, [1275, 732, 1345, 742], GREY, 4)
    return im


def trades():
    im, d = canvas()
    for x in range(340, 900, 90):
        if x in (610,):
            continue
        rect(d, [x, 330, x + 22, 640], SAND)
    rect(d, [520, 400, 720, 424], SAND)   # window header
    rect(d, [520, 520, 720, 540], SAND)   # window sill
    rect(d, [520, 540, 540, 640], SAND)
    rect(d, [700, 540, 720, 640], SAND)
    for y in (470, 590):
        for x0, x1 in ((362, 430), (812, 880)):
            rect(d, [x0, y, x1, y + 16], GOLD2)
    rect(d, [320, 310, 920, 336], GOLD)
    rect(d, [320, 630, 920, 656], GOLD)
    poly(d, [(300, 320), (620, 120), (940, 320), (900, 330), (620, 160), (340, 330)], GOLD2)
    for x0 in (420, 520):
        line(d, [(x0, 300), (620, 175)], SAND, 18)
    for x0 in (820, 720):
        line(d, [(x0, 300), (620, 175)], SAND, 18)
    # hammer
    line(d, [(1080, 760), (1290, 400)], "#9a6a3a", 30)
    poly(d, [(1210, 330), (1360, 420), (1330, 470), (1180, 380)], INK)
    poly(d, [(1180, 380), (1150, 330), (1210, 330)], INK)
    # tape measure
    shadow(d, [140, 650, 330, 820], 30)
    rect(d, [140, 650, 330, 820], CORAL, 30)
    circle(d, 235, 735, 45, CREAM)
    circle(d, 235, 735, 16, INK)
    rect(d, [330, 790, 760, 820], GOLD)
    for x in range(350, 760, 40):
        rect(d, [x, 790, x + 4, 806], INK)
    return im


def shopping():
    im, d = canvas()
    shadow(d, [470, 280, 980, 800], 16)
    rect(d, [470, 280, 980, 800], CORAL, 16)
    line(d, [(580, 290), (580, 200), (620, 150), (830, 150), (870, 200), (870, 290)], INK, 20)
    rect(d, [470, 280, 980, 340], "#c4553d", 16)
    rect(d, [560, 450, 890, 470], CREAM)
    rect(d, [560, 500, 800, 520], CREAM)
    shadow(d, [1050, 420, 1310, 800], 12)
    rect(d, [1050, 420, 1310, 800], CREAM, 12)
    line(d, [(1110, 430), (1110, 360), (1250, 360), (1250, 430)], INK, 14)
    rect(d, [1090, 520, 1270, 580], DK, 6)
    bars(d, 1090, 620, [170, 120, 150])
    # tag
    poly(d, [(200, 380), (360, 380), (420, 450), (360, 520), (200, 520)], GOLD)
    circle(d, 370, 450, 14, DK)
    rect(d, [225, 425, 320, 440], INK)
    rect(d, [225, 460, 300, 475], INK)
    return im


def ai():
    im, d = canvas()
    shadow(d, [260, 170, 1000, 560], 40)
    rect(d, [260, 170, 1000, 560], CREAM, 40)
    poly(d, [(360, 555), (360, 680), (480, 555)], CREAM)
    bars(d, 330, 250, [560, 480, 600, 360, 440], gap=56, h=18)
    rect(d, [330, 474, 690, 492], CORAL)
    shadow(d, [820, 470, 1350, 760], 40)
    rect(d, [820, 470, 1350, 760], GOLD, 40)
    poly(d, [(1250, 755), (1250, 850), (1160, 755)], GOLD)
    line(d, [(960, 610), (1040, 690), (1200, 540)], DK, 30)
    for cx, cy, r in [(1220, 230, 70), (1380, 340, 40), (1110, 120, 30)]:
        poly(d, [(cx, cy - r), (cx + r * .25, cy - r * .25), (cx + r, cy), (cx + r * .25, cy + r * .25),
                 (cx, cy + r), (cx - r * .25, cy + r * .25), (cx - r, cy), (cx - r * .25, cy - r * .25)], CREAM)
    return im


def deals():
    im, d = canvas()
    poly(d, [(420, 200), (950, 200), (1150, 430), (950, 660), (420, 660)], GOLD)
    poly(d, [(436, 214), (944, 214), (1130, 430), (944, 646), (436, 646)], SAND)
    circle(d, 990, 430, 34, DK)
    line(d, [(1024, 430), (1300, 330), (1360, 220)], INK, 6)
    # percent sign
    circle(d, 600, 350, 50, CORAL)
    circle(d, 600, 350, 22, SAND)
    circle(d, 790, 520, 50, CORAL)
    circle(d, 790, 520, 22, SAND)
    line(d, [(800, 320), (590, 550)], CORAL, 26)
    for i, (x, y) in enumerate([(220, 760), (300, 790), (1250, 770), (1340, 800), (1420, 760)]):
        circle(d, x, y, 58, GOLD2)
        circle(d, x, y - 8, 58, GOLD)
        circle(d, x, y - 8, 36, SAND)
    return im


def travel():
    im, d = canvas()
    # map
    poly(d, [(180, 180), (480, 120), (780, 180), (1080, 120), (1080, 600), (780, 660), (480, 600), (180, 660)], CREAM)
    poly(d, [(480, 120), (780, 180), (780, 660), (480, 600)], "#ece7dc")
    d.ellipse(sc([260, 260, 520, 420]), fill=SKY)
    d.ellipse(sc([800, 380, 1020, 560]), fill=SKY)
    for i in range(9):
        x = 300 + i * 70
        rect(d, [x, 470 - (i % 3) * 30, x + 34, 482 - (i % 3) * 30], CORAL)
    circle(d, 930, 270, 60, CORAL)
    poly(d, [(880, 300), (980, 300), (930, 400)], CORAL)
    circle(d, 930, 270, 24, CREAM)
    # suitcase
    shadow(d, [1150, 420, 1440, 800], 24)
    line(d, [(1240, 430), (1240, 360), (1350, 360), (1350, 430)], INK, 16)
    rect(d, [1150, 420, 1440, 800], DK if False else "#3b6e9a", 24)
    for x in (1210, 1370):
        rect(d, [x, 420, x + 20, 800], "#2c5577")
    rect(d, [1250, 560, 1340, 620], GOLD, 8)
    # plane trail
    for x in range(140, 600, 60):
        rect(d, [x, 90 + (x - 140) // 12, x + 30, 98 + (x - 140) // 12], CREAM)
    poly(d, [(620, 110), (700, 140), (620, 170), (640, 140)], CREAM)
    return im


ART = {"outdoors": outdoors, "tech": tech, "trades": trades, "shopping": shopping, "ai": ai, "deals": deals, "travel": travel}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in ART.items():
        fn().resize((W, H), Image.LANCZOS).save(OUT / f"cat-{name}.png", optimize=True)
        print("drew", name)
