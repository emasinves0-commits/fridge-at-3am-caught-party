#!/usr/bin/env python3
"""Draw three candidate scenes for 'One Image: The Fridge at 3 A.M.'
Vector illustration rendered with PIL at 2x, downscaled to 1024x1024.
Scene 1 CAUGHT: a fridge party frozen mid-dance by a giant reaching hand.
Scene 2 OPEN MIC: a strawberry does stand-up in the fridge bulb spotlight.
Scene 3 BOWLING: a cherry tomato bowls at a rack of terrified eggs.
"""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S


def sc(v):
    return int(v * S)


def canvas(top, bottom):
    img = Image.new("RGB", (W, W), top)
    d = ImageDraw.Draw(img)
    for y in range(W):
        t = y / W
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img


def glow(img, cx, cy, r, color, alpha=120):
    layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([sc(cx - r), sc(cy - r), sc(cx + r), sc(cy + r)], fill=color + (alpha,))
    layer = layer.filter(ImageFilter.GaussianBlur(sc(r * 0.55)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"), (0, 0))
    return img


def shadow(d, cx, cy, rx, ry, alpha=90):
    d.ellipse([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)], fill=(5, 8, 18))


def capsule(d, x1, y1, x2, y2, w, fill, outline=None, ow=0):
    d.line([sc(x1), sc(y1), sc(x2), sc(y2)], fill=fill, width=sc(w))
    for (x, y) in [(x1, y1), (x2, y2)]:
        d.ellipse([sc(x - w / 2), sc(y - w / 2), sc(x + w / 2), sc(y + w / 2)], fill=fill)
    if outline:
        pass


def face(d, cx, cy, s=1.0, look=(0, -1), mood="shock"):
    ex = 13 * s
    if mood == "sleep":
        for sx in (-1, 1):
            d.arc([sc(cx + sx * ex - 8 * s), sc(cy - 8 * s), sc(cx + sx * ex + 8 * s), sc(cy + 4 * s)], 15, 165, fill=(30, 25, 40), width=sc(3.5 * s))
        d.arc([sc(cx - 6 * s), sc(cy + 9 * s), sc(cx + 6 * s), sc(cy + 19 * s)], 20, 160, fill=(30, 25, 40), width=sc(2.5 * s))
        return
    for sx in (-1, 1):
        exx = cx + sx * ex
        d.ellipse([sc(exx - 8 * s), sc(cy - 10 * s), sc(exx + 8 * s), sc(cy + 10 * s)],
                  fill=(255, 255, 255), outline=(30, 25, 40), width=sc(2 * s))
        px = exx + look[0] * 3.5 * s
        py = cy + look[1] * 4 * s
        d.ellipse([sc(px - 3.4 * s), sc(py - 3.4 * s), sc(px + 3.4 * s), sc(py + 3.4 * s)], fill=(25, 20, 35))
    if mood == "shock":
        d.ellipse([sc(cx - 5 * s), sc(cy + 13 * s), sc(cx + 5 * s), sc(cy + 23 * s)], fill=(90, 30, 45), outline=(30, 25, 40), width=sc(2 * s))
    elif mood == "sing":
        d.pieslice([sc(cx - 11 * s), sc(cy + 6 * s), sc(cx + 11 * s), sc(cy + 28 * s)], 0, 180, fill=(110, 35, 50), outline=(30, 25, 40), width=sc(2 * s))
    elif mood == "grin":
        d.arc([sc(cx - 12 * s), sc(cy + 4 * s), sc(cx + 12 * s), sc(cy + 22 * s)], 10, 170, fill=(30, 25, 40), width=sc(3 * s))
    elif mood == "sleep":
        for sx in (-1, 1):
            d.arc([sc(cx + sx * ex - 7 * s), sc(cy - 5 * s), sc(cx + sx * ex + 7 * s), sc(cy + 6 * s)], 20, 160, fill=(30, 25, 40), width=sc(3 * s))
        d.arc([sc(cx - 6 * s), sc(cy + 10 * s), sc(cx + 6 * s), sc(cy + 20 * s)], 20, 160, fill=(30, 25, 40), width=sc(2.5 * s))
    elif mood == "determined":
        d.line([sc(cx - 9 * s), sc(cy + 16 * s), sc(cx + 9 * s), sc(cy + 13 * s)], fill=(30, 25, 40), width=sc(3 * s))


def sweat(d, x, y, s=1.0):
    d.polygon([(sc(x), sc(y - 14 * s)), (sc(x - 7 * s), sc(y + 4 * s)), (sc(x + 7 * s), sc(y + 4 * s))], fill=(140, 210, 255))
    d.ellipse([sc(x - 7 * s), sc(y - 2 * s), sc(x + 7 * s), sc(y + 10 * s)], fill=(140, 210, 255))


def party_hat(d, cx, cy, w=54, h=64, color=(255, 90, 120), tilt=0):
    pts = [(cx - w / 2, cy), (cx + w / 2, cy), (cx + tilt, cy - h)]
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=color, outline=(35, 25, 45), width=sc(3))
    d.line([sc(cx - w * 0.28), sc(cy - h * 0.35), sc(cx + w * 0.30), sc(cy - h * 0.35)], fill=(255, 220, 90), width=sc(7))
    d.line([sc(cx - w * 0.16), sc(cy - h * 0.62), sc(cx + w * 0.20), sc(cy - h * 0.62)], fill=(90, 200, 255), width=sc(6))
    d.ellipse([sc(cx + tilt - 9), sc(cy - h - 9), sc(cx + tilt + 9), sc(cy - h + 9)], fill=(255, 230, 120), outline=(35, 25, 45), width=sc(2))


def arm(d, x1, y1, x2, y2, color=(35, 28, 48)):
    capsule(d, x1, y1, x2, y2, 7, color)
    d.ellipse([sc(x2 - 8), sc(y2 - 8), sc(x2 + 8), sc(y2 + 8)], fill=color)


def leg(d, x1, y1, x2, y2, color=(35, 28, 48)):
    capsule(d, x1, y1, x2, y2, 7, color)
    d.ellipse([sc(x2 - 11), sc(y2 - 5), sc(x2 + 11), sc(y2 + 6)], fill=(40, 35, 60), outline=(20, 18, 35), width=sc(2))


def shelf(d, y, x0=70, x1=954, glow_edge=True):
    d.rectangle([sc(x0), sc(y), sc(x1), sc(y + 16)], fill=(120, 165, 200), outline=(45, 70, 105), width=sc(3))
    d.rectangle([sc(x0), sc(y), sc(x1), sc(y + 5)], fill=(205, 232, 250))
    if glow_edge:
        d.rectangle([sc(x0), sc(y + 16), sc(x1), sc(y + 22)], fill=(70, 105, 145))


def bulb(d, cx, cy):
    d.rectangle([sc(cx - 12), sc(cy - 34), sc(cx + 12), sc(cy - 12)], fill=(150, 155, 170), outline=(40, 45, 70), width=sc(3))
    d.ellipse([sc(cx - 30), sc(cy - 16), sc(cx + 30), sc(cy + 44)], fill=(255, 240, 170), outline=(120, 90, 30), width=sc(3))
    d.ellipse([sc(cx - 14), sc(cy - 6), sc(cx + 2), sc(cy + 18)], fill=(255, 255, 225))


def string_lights(d, x0, x1, y, sag=46, n=11):
    pts = []
    for i in range(41):
        t = i / 40
        x = x0 + (x1 - x0) * t
        yy = y + sag * 4 * t * (1 - t)
        pts.append((sc(x), sc(yy)))
    d.line(pts, fill=(30, 35, 60), width=sc(3))
    cols = [(255, 95, 110), (255, 205, 80), (110, 220, 150), (100, 190, 255), (200, 140, 255)]
    for i in range(n):
        t = (i + 0.5) / n
        x = x0 + (x1 - x0) * t
        yy = y + sag * 4 * t * (1 - t)
        d.line([sc(x), sc(yy), sc(x), sc(yy + 12)], fill=(30, 35, 60), width=sc(3))
        d.ellipse([sc(x - 9), sc(yy + 10), sc(x + 9), sc(yy + 30)], fill=cols[i % len(cols)], outline=(35, 30, 55), width=sc(2))


def bunting(d, x0, x1, y, sag=38, n=9):
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((sc(x0 + (x1 - x0) * t), sc(y + sag * 4 * t * (1 - t))))
    d.line(pts, fill=(30, 35, 60), width=sc(3))
    cols = [(255, 110, 130), (255, 210, 90), (120, 225, 170), (110, 195, 255), (215, 150, 255)]
    for i in range(n):
        t0 = i / n
        t1 = (i + 0.85) / n
        xa = x0 + (x1 - x0) * t0
        xb = x0 + (x1 - x0) * t1
        ya = y + sag * 4 * t0 * (1 - t0)
        yb = y + sag * 4 * t1 * (1 - t1)
        d.polygon([(sc(xa), sc(ya)), (sc(xb), sc(yb)), (sc((xa + xb) / 2), sc(max(ya, yb) + 34))],
                  fill=cols[i % len(cols)], outline=(35, 30, 55), width=sc(2))


def clock3(d, cx, cy, r=40):
    d.ellipse([sc(cx - r), sc(cy - r), sc(cx + r), sc(cy + r)], fill=(250, 248, 240), outline=(40, 40, 65), width=sc(5))
    for a in range(0, 360, 30):
        x1 = cx + (r - 9) * math.sin(math.radians(a))
        y1 = cy - (r - 9) * math.cos(math.radians(a))
        d.ellipse([sc(x1 - 3), sc(y1 - 3), sc(x1 + 3), sc(y1 + 3)], fill=(60, 60, 85))
    # minute hand up (12), hour hand right (3) -> 3:00
    d.line([sc(cx), sc(cy), sc(cx), sc(cy - r + 13)], fill=(35, 35, 60), width=sc(5))
    d.line([sc(cx), sc(cy), sc(cx + r - 16), sc(cy)], fill=(220, 60, 80), width=sc(6))
    d.ellipse([sc(cx - 5), sc(cy - 5), sc(cx + 5), sc(cy + 5)], fill=(35, 35, 60))


def fridge_frame(img):
    d = ImageDraw.Draw(img)
    # interior walls
    d.rectangle([sc(46), sc(30), sc(978), sc(994)], outline=(90, 130, 170), width=sc(10))
    d.rectangle([sc(46), sc(30), sc(70), sc(994)], fill=(28, 48, 80))
    d.rectangle([sc(954), sc(30), sc(978), sc(994)], fill=(28, 48, 80))
    # door bottles silhouettes on side bars
    for bx, by, col in [(58, 300, (200, 80, 70)), (58, 520, (240, 190, 80)), (966, 380, (120, 200, 140)), (966, 610, (150, 170, 240))]:
        d.rounded_rectangle([sc(bx - 14), sc(by - 46), sc(bx + 14), sc(by + 46)], sc(10), fill=col, outline=(25, 30, 55), width=sc(3))
        d.rectangle([sc(bx - 6), sc(by - 62), sc(bx + 6), sc(by - 46)], fill=(230, 230, 235), outline=(25, 30, 55), width=sc(2))
    return d


def cake(d, cx, cy, s=1.0, look=(1, -1)):
    w, h = 210 * s, 120 * s
    shadow(d, cx, cy + h / 2 + 6 * s, w * 0.52, 14 * s)
    # plate
    d.ellipse([sc(cx - w * 0.62), sc(cy + h / 2 - 8 * s), sc(cx + w * 0.62), sc(cy + h / 2 + 16 * s)], fill=(225, 235, 245), outline=(70, 90, 120), width=sc(3))
    # body layers
    d.rounded_rectangle([sc(cx - w / 2), sc(cy - h / 2), sc(cx + w / 2), sc(cy + h / 2)], sc(16 * s), fill=(255, 214, 170), outline=(90, 55, 35), width=sc(4))
    d.rectangle([sc(cx - w / 2), sc(cy + 6 * s), sc(cx + w / 2), sc(cy + 20 * s)], fill=(255, 140, 165))
    d.rectangle([sc(cx - w / 2), sc(cy + 38 * s), sc(cx + w / 2), sc(cy + 50 * s)], fill=(255, 140, 165))
    # frosting top with drips
    d.rounded_rectangle([sc(cx - w / 2 - 4 * s), sc(cy - h / 2 - 12 * s), sc(cx + w / 2 + 4 * s), sc(cy - h / 2 + 26 * s)], sc(18 * s), fill=(255, 120, 155), outline=(120, 45, 75), width=sc(3))
    for dx in (-70, -30, 15, 55, 85):
        d.ellipse([sc(cx + dx * s - 9 * s), sc(cy - h / 2 + 14 * s), sc(cx + dx * s + 9 * s), sc(cy - h / 2 + 40 * s)], fill=(255, 120, 155))
    # bite missing from top-right corner: small notch matching the lit backdrop, crumb arc inside
    bgc = (66, 61, 50)
    d.ellipse([sc(cx + w / 2 - 26 * s), sc(cy - h / 2 - 30 * s), sc(cx + w / 2 + 14 * s), sc(cy - h / 2 + 6 * s)], fill=bgc)
    d.arc([sc(cx + w / 2 - 26 * s), sc(cy - h / 2 - 30 * s), sc(cx + w / 2 + 14 * s), sc(cy - h / 2 + 6 * s)], 95, 255, fill=(255, 236, 200), width=sc(4 * s))
    for dx, dy in [(-10, -2), (-2, 2)]:
        d.ellipse([sc(cx + w / 2 + dx * s - 3 * s), sc(cy - h / 2 + dy * s - 3 * s), sc(cx + w / 2 + dx * s + 3 * s), sc(cy - h / 2 + dy * s + 3 * s)], fill=(255, 236, 200))
    # cherry
    d.ellipse([sc(cx - 52 * s), sc(cy - h / 2 - 40 * s), sc(cx - 16 * s), sc(cy - h / 2 - 6 * s)], fill=(225, 40, 70), outline=(110, 20, 45), width=sc(3))
    d.arc([sc(cx - 38 * s), sc(cy - h / 2 - 58 * s), sc(cx - 8 * s), sc(cy - h / 2 - 26 * s)], 300, 90, fill=(70, 140, 70), width=sc(4))
    d.ellipse([sc(cx - 46 * s), sc(cy - h / 2 - 34 * s), sc(cx - 34 * s), sc(cy - h / 2 - 22 * s)], fill=(255, 170, 185))
    face(d, cx - 8 * s, cy + 2 * s, 1.25 * s, look=look, mood="shock")
    sweat(d, cx + 62 * s, cy - 30 * s, 0.9 * s)
    party_hat(d, cx + 34 * s, cy - h / 2 - 8 * s, 52 * s, 62 * s, (110, 195, 255), tilt=int(10 * s))


def pizza(d, cx, cy, s=1.0):
    shadow(d, cx, cy + 96 * s, 70 * s, 12 * s)
    # legs: one planted, one kicked up frozen mid-dance
    leg(d, cx - 14 * s, cy + 62 * s, cx - 22 * s, cy + 96 * s)
    leg(d, cx + 16 * s, cy + 58 * s, cx + 58 * s, cy + 66 * s)
    # slice body (triangle point down)
    pts = [(cx - 66 * s, cy - 62 * s), (cx + 66 * s, cy - 62 * s), (cx, cy + 74 * s)]
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=(255, 205, 95), outline=(150, 95, 30), width=sc(4))
    # crust
    d.rounded_rectangle([sc(cx - 72 * s), sc(cy - 84 * s), sc(cx + 72 * s), sc(cy - 52 * s)], sc(16 * s), fill=(240, 170, 85), outline=(150, 95, 30), width=sc(4))
    # cheese drips
    for dx, ln in [(-38, 30), (2, 44), (36, 26)]:
        d.ellipse([sc(cx + dx * s - 8 * s), sc(cy - 58 * s), sc(cx + dx * s + 8 * s), sc(cy - 58 * s + ln * s)], fill=(255, 220, 120))
    # pepperoni
    for dx, dy in [(-34, -24), (30, -28), (-2, 8), (18, 34)]:
        d.ellipse([sc(cx + dx * s - 13 * s), sc(cy + dy * s - 13 * s), sc(cx + dx * s + 13 * s), sc(cy + dy * s + 13 * s)], fill=(205, 60, 55), outline=(140, 35, 35), width=sc(3))
        d.ellipse([sc(cx + dx * s - 5 * s), sc(cy + dy * s - 5 * s), sc(cx + dx * s + 1 * s), sc(cy + dy * s + 1 * s)], fill=(240, 130, 110))
    face(d, cx, cy - 14 * s, 1.05 * s, look=(1, -1), mood="shock")
    # arms up frozen
    arm(d, cx - 52 * s, cy - 20 * s, cx - 84 * s, cy - 58 * s)
    arm(d, cx + 52 * s, cy - 20 * s, cx + 86 * s, cy - 52 * s)
    party_hat(d, cx - 30 * s, cy - 82 * s, 46 * s, 56 * s, (255, 90, 120), tilt=int(-8 * s))
    # freeze ticks
    for dx, dy in [(-95, -80), (95, -85), (80, 40)]:
        d.line([sc(cx + dx * s), sc(cy + dy * s), sc(cx + dx * s + (10 if dx < 0 else -10) * s), sc(cy + dy * s - 12 * s)], fill=(230, 245, 255), width=sc(4))


def milk(d, cx, cy, s=1.0, blower=True, referee=False):
    w, h = 96 * s, 150 * s
    shadow(d, cx, cy + h / 2 + 6 * s, w * 0.55, 11 * s)
    leg(d, cx - 18 * s, cy + h / 2, cx - 20 * s, cy + h / 2 + 22 * s)
    leg(d, cx + 18 * s, cy + h / 2, cx + 24 * s, cy + h / 2 + 22 * s)
    # gable top
    d.polygon([(sc(cx - w / 2), sc(cy - h / 2 + 26 * s)), (sc(cx), sc(cy - h / 2 - 16 * s)), (sc(cx + w / 2), sc(cy - h / 2 + 26 * s))], fill=(90, 160, 235), outline=(40, 70, 120), width=sc(3))
    d.rounded_rectangle([sc(cx - w / 2), sc(cy - h / 2 + 22 * s), sc(cx + w / 2), sc(cy + h / 2)], sc(8 * s), fill=(250, 252, 255), outline=(40, 70, 120), width=sc(4))
    d.rectangle([sc(cx - w / 2), sc(cy + 18 * s), sc(cx + w / 2), sc(cy + 44 * s)], fill=(90, 160, 235))
    d.ellipse([sc(cx - 16 * s), sc(cy + 22 * s), sc(cx + 16 * s), sc(cy + 40 * s)], fill=(255, 255, 255))
    if referee:
        for i in range(4):
            d.rectangle([sc(cx - w / 2 + i * w / 4), sc(cy + 18 * s), sc(cx - w / 2 + (i + 0.5) * w / 4), sc(cy + 44 * s)], fill=(35, 35, 55))
        face(d, cx, cy - 8 * s, 1.0 * s, look=(-1, 0), mood="determined")
    else:
        face(d, cx, cy - 8 * s, 1.0 * s, look=(1, -1), mood="shock")
    if blower:
        # party blower unrolled from mouth toward right, frozen
        d.line([sc(cx + 10 * s), sc(cy + 8 * s), sc(cx + 66 * s), sc(cy - 6 * s)], fill=(255, 95, 140), width=sc(9 * s))
        d.line([sc(cx + 66 * s), sc(cy - 6 * s), sc(cx + 78 * s), sc(cy + 8 * s)], fill=(255, 95, 140), width=sc(7 * s))
    arm(d, cx - w / 2, cy + 6 * s, cx - w / 2 - 30 * s, cy - 26 * s)
    arm(d, cx + w / 2, cy + 6 * s, cx + w / 2 + 28 * s, cy + 30 * s)


def pickle_jar(d, cx, cy, s=1.0):
    w, h = 104 * s, 150 * s
    shadow(d, cx, cy + h / 2 + 6 * s, w * 0.55, 11 * s)
    d.rounded_rectangle([sc(cx - w / 2), sc(cy - h / 2 + 18 * s), sc(cx + w / 2), sc(cy + h / 2)], sc(14 * s), fill=(190, 230, 200), outline=(60, 110, 80), width=sc(4))
    # brine
    d.rectangle([sc(cx - w / 2 + 6 * s), sc(cy - h / 2 + 40 * s), sc(cx + w / 2 - 6 * s), sc(cy + h / 2 - 6 * s)], fill=(215, 240, 190))
    # pickles pressed to glass
    for dx, dy, ln in [(-24, 6, 96), (8, 14, 104), (32, 2, 84)]:
        d.rounded_rectangle([sc(cx + dx * s - 14 * s), sc(cy + dy * s - ln / 2 * s), sc(cx + dx * s + 14 * s), sc(cy + dy * s + ln / 2 * s)], sc(13 * s), fill=(95, 170, 85), outline=(50, 110, 55), width=sc(3))
        for bz in (-30, 0, 28):
            d.ellipse([sc(cx + dx * s - 3 * s), sc(cy + dy * s + bz * s - 3 * s), sc(cx + dx * s + 3 * s), sc(cy + dy * s + bz * s + 3 * s)], fill=(150, 210, 130))
    face(d, cx + 8 * s, cy - 16 * s, 0.8 * s, look=(1, -1), mood="shock")
    # lid askew
    d.rounded_rectangle([sc(cx - w / 2 - 2 * s), sc(cy - h / 2 - 2 * s), sc(cx + w / 2 + 10 * s), sc(cy - h / 2 + 22 * s)], sc(8 * s), fill=(230, 80, 90), outline=(120, 40, 55), width=sc(3))
    # glass highlight
    d.line([sc(cx - w / 2 + 16 * s), sc(cy - 30 * s), sc(cx - w / 2 + 16 * s), sc(cy + 40 * s)], fill=(255, 255, 255), width=sc(6))


def cheese_sleep(d, cx, cy, s=1.0):
    shadow(d, cx, cy + 34 * s, 80 * s, 10 * s)
    pts = [(cx - 86 * s, cy + 30 * s), (cx + 86 * s, cy + 30 * s), (cx + 86 * s, cy - 44 * s)]
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=(255, 205, 80), outline=(170, 120, 25), width=sc(4))
    for dx, dy, r in [(-30, 12, 13), (28, -6, 10), (52, 16, 8)]:
        d.ellipse([sc(cx + dx * s - r * s), sc(cy + dy * s - r * s), sc(cx + dx * s + r * s), sc(cy + dy * s + r * s)], fill=(240, 175, 50), outline=(170, 120, 25), width=sc(2))
    face(d, cx + 6 * s, cy + 2 * s, 0.95 * s, look=(0, 0), mood="sleep")
    # nightcap
    d.polygon([(sc(cx + 40 * s), sc(cy - 40 * s)), (sc(cx + 88 * s), sc(cy - 42 * s)), (sc(cx + 96 * s), sc(cy - 78 * s))], fill=(90, 110, 220), outline=(40, 50, 110), width=sc(3))
    d.ellipse([sc(cx + 88 * s), sc(cy - 88 * s), sc(cx + 106 * s), sc(cy - 70 * s)], fill=(255, 240, 200), outline=(120, 100, 60), width=sc(2))


def giant_hand(d):
    skin = (240, 193, 155)
    skin_dark = (214, 158, 118)
    outline = (120, 75, 50)
    # forearm from top-right corner, lit by the fridge bulb
    d.polygon([(sc(1024), sc(0)), (sc(1024), sc(250)), (sc(905), sc(230)), (sc(835), sc(60)), (sc(885), sc(0))], fill=skin_dark)
    d.line([sc(1024), sc(250), sc(905), sc(230)], fill=outline, width=sc(4))
    # palm
    d.ellipse([sc(755), sc(105), sc(965), sc(335)], fill=skin, outline=outline, width=sc(4))
    d.ellipse([sc(790), sc(150), sc(900), sc(280)], fill=(248, 210, 175))
    # fingers fanned, reaching down-left toward the cake
    fingers = [
        (785, 235, 618, 322, 46),   # thumb
        (800, 285, 618, 452, 48),   # index, reaching for the cake
        (845, 305, 700, 488, 52),   # middle
        (892, 300, 788, 468, 48),   # ring
        (930, 275, 862, 412, 42),   # pinky
    ]
    for x1, y1, x2, y2, w in fingers:
        capsule(d, x1, y1, x2, y2, w + 7, outline)
    for x1, y1, x2, y2, w in fingers:
        capsule(d, x1, y1, x2, y2, w, skin)
    # knuckle creases + nails
    for x1, y1, x2, y2, w in fingers:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        d.arc([sc(mx - w * 0.32), sc(my - w * 0.32), sc(mx + w * 0.32), sc(my + w * 0.32)], 200, 340, fill=skin_dark, width=sc(3))
        nx = x2 + (x2 - x1) * 0.06
        ny = y2 + (y2 - y1) * 0.06
        d.ellipse([sc(nx - 11), sc(ny - 8), sc(nx + 11), sc(ny + 8)], fill=(255, 228, 215), outline=(180, 130, 105), width=sc(2))
    # palm crease
    d.arc([sc(795), sc(200), sc(905), sc(300)], 200, 330, fill=skin_dark, width=sc(3))


def confetti(d):
    cols = [(255, 110, 130), (255, 215, 90), (120, 230, 170), (115, 200, 255), (220, 155, 255)]
    spots = [(250, 430), (330, 470), (470, 440), (560, 480), (640, 450), (300, 520), (520, 530), (700, 520), (420, 490), (180, 500), (760, 470), (600, 420)]
    for i, (x, y) in enumerate(spots):
        d.rounded_rectangle([sc(x - 9), sc(y - 4), sc(x + 9), sc(y + 4)], sc(3), fill=cols[i % len(cols)])
    for i, (x, y) in enumerate([(280, 455), (500, 465), (660, 490), (390, 545), (720, 445)]):
        d.ellipse([sc(x - 5), sc(y - 5), sc(x + 5), sc(y + 5)], fill=cols[(i + 2) % len(cols)])


def scene_caught():
    img = canvas((24, 38, 72), (10, 16, 34))
    img = glow(img, 512, 150, 340, (255, 215, 130), 90)
    d = fridge_frame(img)
    # light cone
    cone = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cone)
    cd.polygon([(sc(470), sc(120)), (sc(554), sc(120)), (sc(860), sc(700)), (sc(164), sc(700))], fill=(255, 220, 140, 46))
    img.paste(Image.alpha_composite(img.convert("RGBA"), cone).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    bulb(d, 512, 86)
    clock3(d, 152, 138, 42)
    string_lights(d, 120, 904, 210, 40)
    bunting(d, 130, 640, 268, 34)
    shelf(d, 372)
    shelf(d, 700)
    shelf(d, 936)
    # top shelf: eggs peeking from carton
    d.rounded_rectangle([sc(150), sc(316), sc(330), sc(372)], sc(10), fill=(205, 175, 140), outline=(120, 95, 60), width=sc(3))
    for i, ex in enumerate([185, 240, 295]):
        d.ellipse([sc(ex - 24), sc(268), sc(ex + 24), sc(330)], fill=(252, 246, 235), outline=(140, 120, 95), width=sc(3))
        face(d, ex, 292, 0.62, look=(1, -1), mood="shock")
    # top shelf right: yogurt cups audience
    for i, (yx, col) in enumerate([(700, (255, 150, 180)), (782, (150, 205, 255))]):
        d.polygon([(sc(yx - 34), sc(316)), (sc(yx + 34), sc(316)), (sc(yx + 26), sc(372)), (sc(yx - 26), sc(372))], fill=col, outline=(60, 60, 95), width=sc(3))
        face(d, yx, 338, 0.6, look=(1, -1), mood="shock")
    # main party shelf
    milk(d, 205, 585, 1.0)
    cake(d, 445, 600, 1.12)
    pizza(d, 680, 588, 1.05)
    pickle_jar(d, 860, 600, 0.95)
    confetti(d)
    # tipping juice cup, droplets frozen
    d.polygon([(sc(300), sc(668)), (sc(344), sc(656)), (sc(352), sc(692)), (sc(312), sc(700))], fill=(255, 170, 70), outline=(150, 90, 30), width=sc(3))
    for dx, dy in [(368, 660), (388, 646), (356, 636)]:
        d.ellipse([sc(dx - 5), sc(dy - 5), sc(dx + 5), sc(dy + 5)], fill=(255, 190, 90))
    # bottom shelf sleeper + jars
    cheese_sleep(d, 255, 880, 1.0)
    # butter dish asleep under its lid, unaware of the party upstairs
    d.ellipse([sc(390), sc(918), sc(540), sc(942)], fill=(225, 235, 245), outline=(70, 90, 120), width=sc(3))
    d.rounded_rectangle([sc(408), sc(872), sc(522), sc(922)], sc(12), fill=(255, 228, 130), outline=(170, 130, 40), width=sc(3))
    d.arc([sc(408), sc(838), sc(522), sc(906)], 180, 360, fill=(200, 225, 245), width=sc(6))
    d.ellipse([sc(456), sc(830), sc(474), sc(848)], fill=(200, 225, 245), outline=(90, 120, 160), width=sc(2))
    face(d, 465, 894, 0.7, look=(0, 0), mood="sleep")
    d.rounded_rectangle([sc(560), sc(812), sc(660), sc(936)], sc(12), fill=(235, 240, 250), outline=(90, 110, 150), width=sc(3))
    d.rectangle([sc(560), sc(812), sc(660), sc(838)], fill=(230, 80, 90))
    face(d, 610, 880, 0.7, look=(0, 0), mood="sleep")
    d.rounded_rectangle([sc(730), sc(830), sc(820), sc(936)], sc(12), fill=(250, 230, 170), outline=(150, 115, 55), width=sc(3))
    d.rectangle([sc(730), sc(830), sc(820), sc(852)], fill=(110, 190, 120))
    face(d, 775, 892, 0.65, look=(1, -1), mood="shock")
    giant_hand(d)
    # vignette
    vig = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.ellipse([sc(-260), sc(-200), sc(1284), sc(1224)], outline=(0, 0, 0, 0))
    return img


def strawberry(d, cx, cy, s=1.0):
    # body
    pts = []
    for i in range(41):
        t = i / 40 * math.pi * 2
        x = cx + 95 * s * math.sin(t) * (1 - 0.22 * math.cos(t))
        y = cy + 105 * s * math.cos(t) - 8 * s
        if y > cy:
            x = cx + (x - cx) * (1 - (y - cy) / (105 * s) * 0.55)
        pts.append((sc(x), sc(y)))
    d.polygon(pts, fill=(240, 55, 85), outline=(130, 25, 50), width=sc(4))
    # seeds
    for dx, dy in [(-55, -20), (0, -35), (55, -20), (-35, 25), (35, 25), (0, 55), (-60, 40), (60, 40), (0, 0)]:
        d.ellipse([sc(cx + dx * s - 5 * s), sc(cy + dy * s - 8 * s), sc(cx + dx * s + 5 * s), sc(cy + dy * s + 8 * s)], fill=(255, 215, 150))
    # leaf hair
    for ang in (-50, -25, 0, 25, 50):
        x2 = cx + 70 * s * math.sin(math.radians(ang))
        y2 = cy - 105 * s - 26 * s * math.cos(math.radians(ang))
        d.polygon([(sc(cx - 12 * s), sc(cy - 96 * s)), (sc(cx + 12 * s), sc(cy - 96 * s)), (sc(x2), sc(y2))], fill=(70, 180, 95), outline=(35, 110, 55), width=sc(2))
    d.line([sc(cx), sc(cy - 100 * s), sc(cx + 14 * s), sc(cy - 128 * s)], fill=(45, 130, 65), width=sc(6 * s))
    face(d, cx, cy - 6 * s, 1.35 * s, look=(0, 0), mood="sing")
    # blush
    for sx in (-1, 1):
        d.ellipse([sc(cx + sx * 52 * s - 13 * s), sc(cy + 16 * s), sc(cx + sx * 52 * s + 13 * s), sc(cy + 32 * s)], fill=(255, 140, 160))
    # bowtie
    d.polygon([(sc(cx), sc(cy + 62 * s)), (sc(cx - 34 * s), sc(cy + 48 * s)), (sc(cx - 34 * s), sc(cy + 78 * s))], fill=(70, 140, 240), outline=(35, 70, 140), width=sc(3))
    d.polygon([(sc(cx), sc(cy + 62 * s)), (sc(cx + 34 * s), sc(cy + 48 * s)), (sc(cx + 34 * s), sc(cy + 78 * s))], fill=(70, 140, 240), outline=(35, 70, 140), width=sc(3))
    d.ellipse([sc(cx - 8 * s), sc(cy + 54 * s), sc(cx + 8 * s), sc(cy + 70 * s)], fill=(50, 110, 210), outline=(35, 70, 140), width=sc(2))
    # arm raised + mic arm
    arm(d, cx - 80 * s, cy + 10 * s, cx - 128 * s, cy - 44 * s)
    arm(d, cx + 80 * s, cy + 16 * s, cx + 118 * s, cy + 34 * s)
    d.line([sc(cx + 118 * s), sc(cy + 34 * s), sc(cx + 132 * s), sc(cy - 6 * s)], fill=(40, 40, 60), width=sc(7 * s))
    d.ellipse([sc(cx + 116 * s), sc(cy - 34 * s), sc(cx + 150 * s), sc(cy - 2 * s)], fill=(55, 55, 80), outline=(20, 20, 40), width=sc(3))
    d.arc([sc(cx + 120 * s), sc(cy - 30 * s), sc(cx + 146 * s), sc(cy - 6 * s)], 200, 330, fill=(170, 180, 210), width=sc(3))
    # legs
    leg(d, cx - 26 * s, cy + 96 * s, cx - 30 * s, cy + 124 * s)
    leg(d, cx + 26 * s, cy + 96 * s, cx + 34 * s, cy + 124 * s)


def note(d, x, y, s=1.0, col=(255, 225, 140)):
    d.ellipse([sc(x - 13 * s), sc(y - 9 * s), sc(x + 13 * s), sc(y + 9 * s)], fill=col, outline=(90, 70, 25), width=sc(2))
    d.line([sc(x + 12 * s), sc(y), sc(x + 12 * s), sc(y - 42 * s)], fill=col, width=sc(5 * s))
    d.polygon([(sc(x + 12 * s), sc(y - 42 * s)), (sc(x + 34 * s), sc(y - 34 * s)), (sc(x + 12 * s), sc(y - 24 * s))], fill=col)


def scene_openmic():
    img = canvas((16, 24, 52), (6, 10, 24))
    img = glow(img, 512, 130, 300, (255, 220, 140), 110)
    d = fridge_frame(img)
    cone = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cone)
    cd.polygon([(sc(480), sc(110)), (sc(544), sc(110)), (sc(820), sc(760)), (sc(204), sc(760))], fill=(255, 225, 150, 58))
    img.paste(Image.alpha_composite(img.convert("RGBA"), cone).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    bulb(d, 512, 80)
    clock3(d, 856, 140, 40)
    string_lights(d, 120, 904, 196, 38)
    # lettuce curtains: wavy leaf edges tied back (side -1 = left, +1 = right)
    for side in (-1, 1):
        outer = 70 if side < 0 else 954
        inward = -side
        for i in range(3):
            pts = []
            top = 238 + i * 14
            for k in range(13):
                t = k / 12
                y = top + t * (756 - top)
                wave = 22 * math.sin(t * math.pi * 5 + i * 1.3)
                x = outer + inward * (i * 30 + 52 + wave) * (1 - t * 0.3)
                pts.append((sc(x), sc(y)))
            pts.append((sc(outer), sc(756)))
            pts.append((sc(outer), sc(top)))
            d.polygon(pts, fill=(74 + i * 16, 168 + i * 9, 88), outline=(35, 100, 50), width=sc(3))
            d.line([sc(outer + inward * (34 + i * 28)), sc(top + 30), sc(outer + inward * (26 + i * 24)), sc(720)], fill=(120, 205, 120), width=sc(3))
    shelf(d, 756, 120, 904)
    # stage: inverted yogurt tub with label band and rim
    d.polygon([(sc(400), sc(756)), (sc(624), sc(756)), (sc(596), sc(628)), (sc(428), sc(628))], fill=(250, 244, 252), outline=(110, 90, 140), width=sc(4))
    d.polygon([(sc(414), sc(690)), (sc(610), sc(690)), (sc(602), sc(726)), (sc(422), sc(726))], fill=(255, 120, 165))
    d.ellipse([sc(478), sc(696), sc(546), sc(722)], fill=(255, 240, 248))
    d.ellipse([sc(418), sc(614), sc(606), sc(644)], fill=(255, 252, 255), outline=(110, 90, 140), width=sc(4))
    d.ellipse([sc(452), sc(622), sc(572), sc(638)], fill=(235, 225, 242))
    d.ellipse([sc(440), sc(626), sc(584), sc(642)], fill=(214, 204, 224))
    strawberry(d, 512, 470, 1.25)
    note(d, 330, 330, 1.1)
    note(d, 700, 300, 1.3, (160, 225, 255))
    note(d, 660, 430, 0.9, (255, 170, 200))
    note(d, 350, 480, 0.85, (190, 255, 190))
    # side audience on shelf: egg + pickle laughing
    d.ellipse([sc(196), sc(636), sc(272), sc(744)], fill=(252, 246, 235), outline=(140, 120, 95), width=sc(3))
    face(d, 234, 686, 0.85, look=(1, 0), mood="grin")
    d.rounded_rectangle([sc(752), sc(628), sc(812), sc(756)], sc(28), fill=(105, 185, 95), outline=(50, 115, 55), width=sc(3))
    face(d, 782, 680, 0.8, look=(-1, 0), mood="grin")
    for bz in (660, 700, 730):
        d.ellipse([sc(764), sc(bz), sc(776), sc(bz + 12)], fill=(160, 220, 140))
    # foreground audience: backs of food heads with warm rim light
    sil = (12, 16, 34)
    rim = (255, 205, 130)
    # egg heads
    for cx, cy, r in [(185, 955, 92), (855, 955, 92)]:
        d.ellipse([sc(cx - r), sc(cy - r * 1.3), sc(cx + r), sc(cy + r)], fill=sil)
        d.arc([sc(cx - r), sc(cy - r * 1.3), sc(cx + r), sc(cy + r)], 180, 360, fill=rim, width=sc(5))
    # pickle head
    d.rounded_rectangle([sc(350), sc(855), sc(450), sc(1024)], sc(48), fill=sil)
    d.arc([sc(350), sc(855), sc(450), sc(960)], 180, 360, fill=rim, width=sc(5))
    # cheese wedge
    d.polygon([(sc(540), sc(1024)), (sc(700), sc(1024)), (sc(700), sc(885))], fill=sil)
    d.line([sc(540), sc(1024), sc(700), sc(885)], fill=rim, width=sc(5))
    d.ellipse([sc(625), sc(950), sc(655), sc(980)], fill=(30, 36, 60))
    return img


def egg_pin(d, cx, cy, s=1.0, mood="shock", tilt=0):
    layer = Image.new("RGBA", (sc(140 * s), sc(180 * s)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([sc(14 * s), sc(6 * s), sc(126 * s), sc(168 * s)], fill=(252, 246, 235), outline=(140, 120, 95), width=sc(3))
    if mood == "dizzy":
        for sx in (-1, 1):
            x = 70 * s + sx * 18 * s
            ld.line([sc(x - 8 * s), sc(62 * s), sc(x + 8 * s), sc(78 * s)], fill=(30, 25, 40), width=sc(4))
            ld.line([sc(x + 8 * s), sc(62 * s), sc(x - 8 * s), sc(78 * s)], fill=(30, 25, 40), width=sc(4))
        ld.arc([sc(58 * s), sc(92 * s), sc(84 * s), sc(108 * s)], 180, 360, fill=(30, 25, 40), width=sc(3))
    else:
        face(ld, 70 * s, 74 * s, 0.85 * s, look=(-1, 0), mood=mood)
    if tilt:
        layer = layer.rotate(tilt, expand=True, resample=Image.BICUBIC)
    return layer


def scene_bowling():
    img = canvas((22, 36, 70), (9, 15, 32))
    img = glow(img, 512, 140, 320, (255, 215, 130), 85)
    d = fridge_frame(img)
    bulb(d, 512, 84)
    clock3(d, 150, 140, 40)
    string_lights(d, 120, 904, 205, 38)
    shelf(d, 360)
    # lane perspective on main shelf area
    d.polygon([(sc(190), sc(930)), (sc(834), sc(930)), (sc(660), sc(470)), (sc(364), sc(470))], fill=(235, 190, 120), outline=(150, 105, 45), width=sc(4))
    for i in range(1, 6):
        t = i / 6
        xa = 364 + (190 - 364) * t
        xb = 660 + (834 - 660) * t
        ya = 470 + (930 - 470) * t
        d.line([sc(xa), sc(ya), sc(xb), sc(ya)], fill=(205, 155, 85), width=sc(3))
    # gutters: pickle spears
    d.polygon([(sc(150), sc(930)), (sc(190), sc(930)), (sc(364), sc(470)), (sc(336), sc(470))], fill=(105, 185, 95), outline=(50, 115, 55), width=sc(3))
    d.polygon([(sc(834), sc(930)), (sc(874), sc(930)), (sc(688), sc(470)), (sc(660), sc(470))], fill=(105, 185, 95), outline=(50, 115, 55), width=sc(3))
    # egg pins rack (triangle)
    rows = [(512, 430, 0.62), (470, 472, 0.7), (554, 472, 0.7), (428, 520, 0.78), (512, 520, 0.78), (596, 520, 0.78),
            (386, 576, 0.86), (470, 576, 0.86), (554, 576, 0.86), (638, 576, 0.86)]
    for cx, cy, s in rows:
        shadow(d, cx, cy + 62 * s, 44 * s, 9 * s)
        pin = egg_pin(d, cx, cy, s)
        img.paste(pin, (sc(cx) - pin.width // 2, sc(cy) - pin.height // 2), pin)
    d = ImageDraw.Draw(img)
    # one toppled dizzy pin front-left
    pin = egg_pin(d, 330, 640, 0.9, mood="dizzy", tilt=72)
    img.paste(pin, (sc(330) - pin.width // 2, sc(645) - pin.height // 2), pin)
    d = ImageDraw.Draw(img)
    for dx, dy in [(-70, -60), (60, -70), (0, -85)]:
        d.polygon([(sc(330 + dx), sc(600 + dy)), (sc(330 + dx + 7), sc(600 + dy + 14)), (sc(330 + dx - 7), sc(600 + dy + 14))], fill=(255, 225, 110), outline=(150, 115, 25), width=sc(2))
    # cherry tomato ball rolling in, speed lines trailing behind
    for dy, ln in [(-46, 74), (0, 96), (46, 74)]:
        d.line([sc(196 - ln), sc(760 + dy), sc(196), sc(760 + dy)], fill=(205, 230, 252), width=sc(6))
    shadow(d, 300, 852, 95, 14)
    d.ellipse([sc(205), sc(660), sc(395), sc(850)], fill=(235, 55, 60), outline=(140, 30, 40), width=sc(4))
    d.ellipse([sc(232), sc(688), sc(282), sc(728)], fill=(255, 160, 155))
    # finger holes
    for dx, dy in [(40, -30), (62, -6), (36, 6)]:
        d.ellipse([sc(300 + dx - 9), sc(760 + dy - 9), sc(300 + dx + 9), sc(760 + dy + 9)], fill=(120, 25, 35))
    # stem
    d.line([sc(300), sc(664), sc(316), sc(636)], fill=(45, 130, 65), width=sc(7))
    d.polygon([(sc(316), sc(636)), (sc(348), sc(648)), (sc(318), sc(656))], fill=(70, 180, 95), outline=(35, 110, 55), width=sc(2))
    face(d, 278, 756, 1.15, look=(1, 0), mood="determined")
    # cheese scoreboard with tally marks
    d.rounded_rectangle([sc(724), sc(640), sc(902), sc(800)], sc(12), fill=(255, 205, 80), outline=(170, 120, 25), width=sc(4))
    d.rectangle([sc(724), sc(640), sc(902), sc(674)], fill=(240, 175, 50))
    for row, n in [(700, 4), (736, 3), (772, 5)]:
        for i in range(n):
            x = 748 + i * 26
            d.line([sc(x), sc(row - 12), sc(x + 8), sc(row + 12)], fill=(90, 60, 20), width=sc(5))
        d.line([sc(744), sc(row + 8), sc(744 + n * 26), sc(row - 8)], fill=(200, 60, 60), width=sc(4))
    d.line([sc(790), sc(800), sc(770), sc(860)], fill=(120, 85, 40), width=sc(8))
    d.line([sc(840), sc(800), sc(860), sc(860)], fill=(120, 85, 40), width=sc(8))
    # milk referee with whistle, right side on shelf
    milk(d, 872, 470, 0.72, blower=False, referee=True)
    d.line([sc(892), sc(492), sc(918), sc(506)], fill=(60, 60, 80), width=sc(4))
    d.ellipse([sc(914), sc(498), sc(934), sc(516)], fill=(200, 205, 220), outline=(60, 60, 80), width=sc(2))
    shelf(d, 936)
    return img


def main():
    import os
    out = os.path.dirname(os.path.abspath(__file__))
    # The shipped entry is scene 1 (CAUGHT). The other two scenes are kept
    # as candidates the vision duel compared against.
    img = scene_caught().resize((1024, 1024), Image.LANCZOS)
    p = os.path.join(out, "entry.png")
    img.save(p, optimize=True)
    print(p, os.path.getsize(p))
    for name, fn in [("cand2-openmic", scene_openmic), ("cand3-bowling", scene_bowling)]:
        img = fn().resize((1024, 1024), Image.LANCZOS)
        p = os.path.join(out, name + ".png")
        img.save(p, optimize=True)
        print(p, os.path.getsize(p))


if __name__ == "__main__":
    main()
