"""Corgi astronaut slurping ramen in zero gravity.

One original flat illustration drawn with Pillow at 2x, downscaled to
a 1024x1024 PNG at /output/entry.png (MAKEFUN_OUTPUT_DIR overrides).
A cheerful corgi in a tiny spacesuit floats by a porthole over Earth,
slurping instant ramen whose noodles drift weightlessly to its mouth.
"""
import math
import os
import random

from PIL import Image, ImageDraw

S = 2
W = H = 1024 * S
ORANGE = (232, 145, 62)
CREAM = (255, 244, 224)
SUIT = (245, 248, 252)
SUIT_SHADOW = (198, 210, 226)
RED = (226, 72, 72)
TEAL = (46, 178, 178)


def xy(*pts):
    return [(x * S, y * S) for x, y in pts]


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def draw_background(d):
    for y in range(1024):
        t = y / 1024
        d.line([(0, y * S), (W, y * S)],
               fill=(int(18 + 22 * t), int(24 + 30 * t), int(58 + 46 * t)),
               width=S)
    rng = random.Random(42)
    for _ in range(160):
        x, y, r = rng.uniform(0, 1024), rng.uniform(0, 1024), rng.uniform(1, 3.2)
        c = rng.choice([(255, 255, 255), (255, 240, 200), (190, 220, 255)])
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=c)
    for x in (90, 934):
        d.line(xy((x, 0), (x, 1024)), fill=(52, 70, 110), width=3 * S)
    for y in range(70, 1024, 130):
        for x in (90, 934):
            d.ellipse(box(x - 7, y - 7, x + 7, y + 7), fill=(110, 135, 175))


def draw_window(img):
    cx, cy, r = 700, 360, 285
    layer = Image.new("RGB", (W, H), (10, 18, 48))
    d = ImageDraw.Draw(layer)
    ex, ey, er = 720, 560, 300
    d.ellipse(box(ex - er, ey - er, ex + er, ey + er), fill=(46, 120, 220))
    for (x, y, rx, ry) in [(600, 430, 95, 55), (790, 390, 80, 45),
                           (680, 520, 110, 60), (860, 500, 70, 50),
                           (560, 560, 60, 40)]:
        d.ellipse(box(x - rx, y - ry, x + rx, y + ry), fill=(74, 184, 110))
    for (x, y, rx, ry) in [(640, 470, 120, 26), (800, 450, 100, 22),
                           (700, 580, 140, 28), (580, 380, 80, 18)]:
        d.ellipse(box(x - rx, y - ry, x + rx, y + ry), fill=(240, 248, 255))
    d.arc(box(ex - er, ey - er, ex + er, ey + er), 180, 360,
          fill=(150, 210, 255), width=10 * S)
    rng = random.Random(7)
    for _ in range(40):
        x, y = rng.uniform(cx - 240, cx + 240), rng.uniform(cy - 260, cy - 60)
        if (x - cx) ** 2 + (y - cy) ** 2 < (r - 18) ** 2:
            d.ellipse(box(x - 2.5, y - 2.5, x + 2.5, y + 2.5),
                      fill=(255, 255, 255))
    d.arc(box(cx - r + 34, cy - r + 34, cx + r - 34, cy + r - 34),
          120, 205, fill=(210, 235, 255), width=14 * S)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=255)
    img.paste(layer, (0, 0), mask)
    d = ImageDraw.Draw(img)
    d.ellipse(box(cx - r - 26, cy - r - 26, cx + r + 26, cy + r + 26),
              outline=(150, 165, 190), width=26 * S)
    d.ellipse(box(cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4),
              outline=(96, 112, 140), width=8 * S)
    for a in range(0, 360, 30):
        x = cx + (r + 19) * math.cos(math.radians(a))
        y = cy + (r + 19) * math.sin(math.radians(a))
        d.ellipse(box(x - 8, y - 8, x + 8, y + 8), fill=(70, 84, 108))


def draw_corgi(d):
    d.rounded_rectangle(box(215, 760, 330, 845), 40 * S, fill=SUIT)
    d.rounded_rectangle(box(400, 790, 520, 870), 40 * S, fill=SUIT)
    d.ellipse(box(195, 790, 275, 865), fill=RED)
    d.ellipse(box(480, 820, 565, 895), fill=RED)
    d.ellipse(box(225, 520, 545, 830), fill=SUIT)
    d.ellipse(box(225, 520, 545, 830), outline=SUIT_SHADOW, width=6 * S)
    d.ellipse(box(300, 610, 475, 790), fill=(255, 255, 255))
    d.rounded_rectangle(box(330, 635, 445, 715), 16 * S, fill=(52, 70, 100))
    for i, c in enumerate([RED, (255, 196, 64), TEAL]):
        x = 358 + i * 34
        d.ellipse(box(x - 11, 652, x + 11, 674), fill=c)
    d.rounded_rectangle(box(348, 688, 428, 702), 7 * S, fill=(140, 220, 255))
    d.ellipse(box(255, 575, 315, 635), fill=(46, 120, 220))
    d.ellipse(box(268, 592, 300, 612), fill=(74, 184, 110))
    d.arc(box(240, 660, 530, 850), 20, 160, fill=TEAL, width=16 * S)
    d.line(xy((265, 600), (150, 500)), fill=SUIT, width=72 * S)
    d.ellipse(box(105, 450, 195, 540), fill=SUIT)
    d.ellipse(box(105, 450, 195, 540), outline=SUIT_SHADOW, width=5 * S)
    for dx in (-26, 0, 26):
        d.ellipse(box(150 + dx - 15, 425, 150 + dx + 15, 480), fill=SUIT)
    d.line(xy((500, 620), (620, 690)), fill=SUIT, width=72 * S)
    d.ellipse(box(585, 650, 675, 740), fill=SUIT)
    d.ellipse(box(585, 650, 675, 740), outline=SUIT_SHADOW, width=5 * S)
    hx, hy = 385, 385
    d.polygon(xy((hx - 130, hy - 70), (hx - 165, hy - 225), (hx - 40, hy - 140)),
              fill=ORANGE)
    d.polygon(xy((hx + 130, hy - 70), (hx + 165, hy - 225), (hx + 40, hy - 140)),
              fill=ORANGE)
    d.polygon(xy((hx - 118, hy - 95), (hx - 138, hy - 195), (hx - 62, hy - 132)),
              fill=(255, 183, 197))
    d.polygon(xy((hx + 118, hy - 95), (hx + 138, hy - 195), (hx + 62, hy - 132)),
              fill=(255, 183, 197))
    d.ellipse(box(hx - 155, hy - 150, hx + 155, hy + 155), fill=ORANGE)
    d.ellipse(box(hx - 95, hy - 30, hx + 95, hy + 150), fill=CREAM)
    d.polygon(xy((hx - 34, hy - 148), (hx + 34, hy - 148), (hx, hy - 10)),
              fill=CREAM)
    d.arc(box(hx - 105, hy - 78, hx - 38, hy - 18), 15, 165,
          fill=(60, 38, 28), width=11 * S)
    d.arc(box(hx + 38, hy - 78, hx + 105, hy - 18), 15, 165,
          fill=(60, 38, 28), width=11 * S)
    d.ellipse(box(hx - 30, hy + 28, hx + 30, hy + 68), fill=(52, 36, 36))
    d.ellipse(box(hx - 14, hy + 34, hx + 2, hy + 48), fill=(255, 255, 255))
    d.pieslice(box(hx - 52, hy + 62, hx + 52, hy + 158), 0, 180,
               fill=(122, 48, 52))
    d.ellipse(box(hx - 30, hy + 112, hx + 34, hy + 168), fill=(255, 128, 150))
    d.line(xy((hx + 2, hy + 122), (hx + 2, hy + 160)),
           fill=(226, 96, 120), width=5 * S)
    d.ellipse(box(hx - 140, hy + 30, hx - 82, hy + 72), fill=(255, 170, 150))
    d.ellipse(box(hx + 82, hy + 30, hx + 140, hy + 72), fill=(255, 170, 150))
    d.ellipse(box(hx - 215, hy - 235, hx + 215, hy + 215),
              outline=(190, 225, 255), width=10 * S)
    d.arc(box(hx - 195, hy - 215, hx + 195, hy + 195), 115, 200,
          fill=(255, 255, 255), width=16 * S)
    d.arc(box(hx - 215, hy - 235, hx + 215, hy + 215), 35, 145,
          fill=(170, 185, 205), width=26 * S)
    d.line(xy((hx + 180, hy - 170), (hx + 245, hy - 265)),
           fill=(170, 185, 205), width=9 * S)
    d.ellipse(box(hx + 228, hy - 292, hx + 264, hy - 256), fill=RED)
    d.ellipse(box(hx + 236, hy - 286, hx + 248, hy - 274),
              fill=(255, 255, 255))


def draw_ramen(d):
    cx, cy = 700, 800
    mouth = (392, 512)
    for i, off in enumerate([-38, -14, 12, 36]):
        pts = []
        for t in range(21):
            u = t / 20
            x = (cx - 30 + off) * (1 - u) + mouth[0] * u
            y = (cy - 95) * (1 - u) + mouth[1] * u
            x += math.sin(u * math.pi * 3 + i * 1.7) * 26 * math.sin(u * math.pi)
            pts.append((x * S, y * S))
        d.line(pts, fill=(255, 214, 120), width=9 * S)
    d.polygon(xy((cx - 125, cy - 90), (cx + 125, cy - 90),
                 (cx + 92, cy + 115), (cx - 92, cy + 115)), fill=RED)
    d.polygon(xy((cx - 116, cy - 30), (cx + 116, cy - 30),
                 (cx + 108, cy + 22), (cx - 108, cy + 22)), fill=CREAM)
    d.ellipse(box(cx - 52, cy - 22, cx + 52, cy + 16), fill=(255, 196, 64))
    d.ellipse(box(cx - 125, cy - 122, cx + 125, cy - 58), fill=(255, 176, 84))
    d.ellipse(box(cx - 105, cy - 112, cx + 105, cy - 68), fill=(255, 205, 120))
    d.ellipse(box(cx - 78, cy - 108, cx - 18, cy - 72), fill=(255, 252, 240))
    d.ellipse(box(cx - 62, cy - 100, cx - 34, cy - 80), fill=(255, 170, 40))
    for (x, y) in [(cx + 30, cy - 96), (cx + 58, cy - 86), (cx + 8, cy - 82)]:
        d.ellipse(box(x - 13, y - 9, x + 13, y + 9), fill=(88, 190, 96))
    d.polygon(xy((cx - 125, cy - 95), (cx - 215, cy - 160), (cx - 95, cy - 130)),
              fill=(205, 215, 228))
    for (x, y, r) in [(560, 640, 13), (600, 585, 10), (520, 720, 11),
                      (845, 640, 12), (880, 730, 9), (480, 600, 8)]:
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 196, 96))
        d.ellipse(box(x - r // 2, y - r // 2, x, y), fill=(255, 240, 210))
    d.ellipse(box(838, 548, 902, 612), fill=(255, 252, 248))
    d.arc(box(852, 562, 888, 598), 0, 300, fill=(255, 128, 160), width=8 * S)
    for i, x0 in enumerate([cx - 55, cx + 5, cx + 60]):
        pts = []
        for t in range(17):
            u = t / 16
            pts.append(((x0 + math.sin(u * 5 + i) * 18 + u * 46) * S,
                        (cy - 140 - u * 95) * S))
        d.line(pts, fill=(225, 240, 255), width=8 * S)
    d.line(xy((618, 648), (742, 782)), fill=(150, 96, 52), width=13 * S)
    d.line(xy((652, 632), (782, 762)), fill=(190, 128, 72), width=13 * S)
    d.ellipse(box(600, 628, 640, 668), fill=SUIT)


def draw_extras(d):
    for (x, y) in [(140, 300), (205, 190), (95, 640), (880, 880), (150, 880)]:
        d.polygon(xy((x, y - 26), (x + 8, y - 8), (x + 26, y), (x + 8, y + 8),
                     (x, y + 26), (x - 8, y + 8), (x - 26, y), (x - 8, y - 8)),
                  fill=(255, 214, 90))
    pts = []
    for t in range(41):
        u = t / 40
        x = 250 * (1 - u) + 95 * u + math.sin(u * math.pi * 4) * 34
        y = 700 * (1 - u) + 950 * u
        pts.append((x * S, y * S))
    d.line(pts, fill=(255, 196, 64), width=8 * S)


def main():
    img = Image.new("RGB", (W, H), (18, 24, 58))
    d = ImageDraw.Draw(img)
    draw_background(d)
    draw_window(img)
    d = ImageDraw.Draw(img)
    draw_extras(d)
    draw_corgi(d)
    draw_ramen(d)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.resize((1024, 1024), Image.LANCZOS).save(
        os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
