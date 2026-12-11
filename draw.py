#!/usr/bin/env python3
"""Fresh candidates for One Image: The Fridge at 3 A.M. — flat vector style, PIL."""
import math
from PIL import Image, ImageDraw

W = H = 1024
NAVY = (13, 22, 38)
NAVY2 = (20, 32, 54)
WALL = (27, 42, 66)
SHELF = (140, 180, 210)
SHELF_D = (90, 125, 155)
INK = (30, 30, 40)
CREAM = (250, 244, 230)
YELLOW = (250, 210, 90)

def rr(d, box, r, fill, outline=None, w=3):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)

def face(d, cx, cy, s=1.0, mood="worried"):
    # eyes
    er = 9 * s
    for dx in (-16 * s, 16 * s):
        d.ellipse([cx + dx - er, cy - er, cx + dx + er, cy + er], fill=(255, 255, 255), outline=INK, width=max(2, int(2 * s)))
        d.ellipse([cx + dx - 3.5 * s, cy - 3.5 * s, cx + dx + 3.5 * s, cy + 3.5 * s], fill=INK)
    if mood == "worried":
        d.ellipse([cx - 5 * s, cy + 9 * s, cx + 5 * s, cy + 19 * s], fill=INK)
        d.arc([cx - 27 * s, cy - 20 * s, cx - 7 * s, cy - 8 * s], 300, 60, fill=INK, width=max(2, int(3 * s)))
        d.arc([cx + 7 * s, cy - 20 * s, cx + 27 * s, cy - 8 * s], 120, 240, fill=INK, width=max(2, int(3 * s)))
    elif mood == "happy":
        d.arc([cx - 10 * s, cy + 4 * s, cx + 10 * s, cy + 20 * s], 15, 165, fill=INK, width=max(2, int(3 * s)))
    elif mood == "shock":
        d.ellipse([cx - 6 * s, cy + 8 * s, cx + 6 * s, cy + 22 * s], fill=INK)
    elif mood == "ko":
        for dx in (-16 * s, 16 * s):
            d.line([cx + dx - 6 * s, cy - 6 * s, cx + dx + 6 * s, cy + 6 * s], fill=INK, width=max(2, int(3 * s)))
            d.line([cx + dx - 6 * s, cy + 6 * s, cx + dx + 6 * s, cy - 6 * s], fill=INK, width=max(2, int(3 * s)))
        d.arc([cx - 7 * s, cy + 10 * s, cx + 7 * s, cy + 20 * s], 200, 340, fill=INK, width=max(2, int(3 * s)))

def fridge_frame(d):
    d.rectangle([0, 0, W, H], fill=NAVY)
    d.rectangle([46, 30, W - 46, H - 26], fill=WALL, outline=(70, 100, 135), width=5)
    # door bins left/right
    for side, x0 in (("l", 52), ("r", W - 118)):
        for i, (yy, col) in enumerate([(210, (200, 80, 70)), (420, (240, 190, 80)), (640, (140, 170, 230))]):
            rr(d, [x0, yy, x0 + 66, yy + 150], 10, (36, 56, 84), outline=(80, 110, 145), w=3)
            rr(d, [x0 + 16, yy + 18, x0 + 50, yy + 132], 8, col)
            d.rectangle([x0 + 26, yy + 6, x0 + 40, yy + 20], fill=CREAM)
    # bulb + glow
    d.rectangle([500, 44, 524, 66], fill=(90, 100, 115))
    d.ellipse([486, 62, 538, 114], fill=(255, 236, 160), outline=(220, 180, 90), width=3)
    d.ellipse([498, 74, 522, 100], fill=(255, 250, 215))

def clock(d, cx, cy, r=52):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CREAM, outline=INK, width=4)
    for k in range(12):
        a = k * math.pi / 6
        d.line([cx + (r - 12) * math.sin(a), cy - (r - 12) * math.cos(a),
                cx + (r - 4) * math.sin(a), cy - (r - 4) * math.cos(a)], fill=INK, width=3)
    d.line([cx, cy, cx, cy - r + 16], fill=INK, width=5)          # minute -> 12
    d.line([cx, cy, cx + r - 18, cy], fill=(210, 60, 55), width=6)  # hour -> 3
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=INK)

def egg(d, cx, cy, w=64, h=82, mood="worried"):
    d.ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=CREAM, outline=(190, 170, 140), width=3)
    face(d, cx, cy + 2, s=w / 64 * 0.8, mood=mood)

def shelf(d, y, x0=118, x1=W - 118):
    d.rectangle([x0, y, x1, y + 14], fill=SHELF)
    d.rectangle([x0, y + 14, x1, y + 22], fill=SHELF_D)

# ---------------------------------------------------------------- candidate A
def cand_a():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img, "RGBA")
    fridge_frame(d)
    clock(d, 190, 150)
    # glow cone
    d.polygon([(512, 110), (300, 560), (724, 560)], fill=(255, 230, 150, 46))
    # bunting
    pts = [(150, 250), (320, 285), (512, 298), (704, 285), (874, 250)]
    d.line(pts, fill=(200, 205, 220), width=3)
    cols = [(235, 110, 110), (250, 200, 90), (120, 210, 150), (110, 170, 240), (200, 140, 230)]
    for i in range(9):
        x = 190 + i * 80
        y = 258 + int(26 * math.sin(i / 8 * math.pi))
        d.polygon([(x - 20, y), (x + 20, y), (x, y + 34)], fill=cols[i % 5])
    shelf(d, 360)
    # bowling lane (perspective trapezoid) on main shelf area
    lane = [(330, 470), (694, 470), (880, 950), (144, 950)]
    d.polygon(lane, fill=(232, 190, 130), outline=(170, 130, 80), width=4)
    d.polygon([(330, 470), (360, 470), (220, 950), (144, 950)], fill=(110, 190, 110))
    d.polygon([(664, 470), (694, 470), (880, 950), (804, 950)], fill=(110, 190, 110))
    for yy, sc in [(560, 0.55), (660, 0.7), (780, 0.85)]:
        cx = 512
        d.polygon([(cx - 16 * sc, yy), (cx + 16 * sc, yy), (cx, yy - 26 * sc)], fill=(190, 140, 85))
    # egg pins: triangle 4-3-2-1 (back to front), worried faces
    rows = [(505, 4, 0.62), (545, 3, 0.72), (592, 2, 0.84), (648, 1, 0.98)]
    for (yy, n, sc) in rows:
        span = (n - 1) * 78 * sc
        for i in range(n):
            x = 512 - span / 2 + i * 78 * sc
            egg(d, x, yy, w=64 * sc, h=82 * sc, mood="worried")
    # knocked-out egg, tipped over right of the ball's path
    d.ellipse([452, 758, 556, 826], fill=CREAM, outline=(190, 170, 140), width=3)
    face(d, 504, 794, s=0.9, mood="ko")
    d.line([556, 770, 584, 756], fill=(200, 215, 235), width=5)
    d.line([558, 796, 588, 796], fill=(200, 215, 235), width=5)
    # tomato ball, big, bottom-left foreground
    bx, by, br = 292, 838, 104
    d.ellipse([bx - br, by - br + 70, bx + br, by + br + 70], fill=(0, 0, 0, 90))
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=(225, 55, 50), outline=(160, 35, 35), width=4)
    d.ellipse([bx - 62, by - 78, bx - 8, by - 34], fill=(255, 160, 150))
    for (hx, hy) in [(bx + 38, by - 18), (bx + 62, by + 8), (bx + 30, by + 22)]:
        d.ellipse([hx - 11, hy - 11, hx + 11, hy + 11], fill=(150, 30, 30))
    d.polygon([(bx - 6, by - br - 2), (bx - 34, by - br - 26), (bx - 8, by - br - 16), (bx + 4, by - br - 34),
               (bx + 14, by - br - 14), (bx + 36, by - br - 24), (bx + 12, by - br - 2)], fill=(70, 170, 90))
    face(d, bx - 34, by + 8, s=1.15, mood="happy")
    for i, yy in enumerate([by - 30, by + 6, by + 42]):
        d.line([bx - br - 96 + i * 14, yy, bx - br - 18, yy], fill=(200, 215, 235), width=7)
    # milk referee, right side
    mx, my = 852, 560
    d.polygon([(mx - 52, my - 40), (mx, my - 96), (mx + 52, my - 40)], fill=(90, 150, 220))
    rr(d, [mx - 52, my - 40, mx + 52, my + 84], 8, (245, 248, 252), outline=(150, 170, 195), w=3)
    for i in range(3):
        d.rectangle([mx - 52 + i * 36, my + 26, mx - 30 + i * 36, my + 84], fill=(60, 70, 90))
    face(d, mx, my - 6, s=0.95, mood="worried")
    d.line([mx + 52, my + 30, mx + 92, my - 6], fill=INK, width=6)
    d.ellipse([mx + 86, my - 16, mx + 106, my + 2], fill=(240, 200, 70), outline=INK, width=3)  # whistle
    d.line([mx - 24, my + 84, mx - 24, my + 112], fill=INK, width=6)
    d.line([mx + 24, my + 84, mx + 24, my + 112], fill=INK, width=6)
    # scoreboard with tallies
    sx, sy = 806, 720
    rr(d, [sx, sy, sx + 150, sy + 118], 8, (245, 200, 95), outline=(170, 130, 60), w=3)
    d.line([sx + 22, sy + 118, sx + 8, sy + 162], fill=(120, 90, 55), width=7)
    d.line([sx + 128, sy + 118, sx + 142, sy + 162], fill=(120, 90, 55), width=7)
    for r_i in range(3):
        yy = sy + 24 + r_i * 32
        for t_i in range(4):
            xx = sx + 24 + t_i * 26
            d.line([xx, yy, xx + 4, yy + 20], fill=INK, width=4)
        d.line([sx + 18, yy + 16, sx + 124, yy + 2], fill=(205, 60, 55), width=4)
    shelf(d, 950)
    img.save("/home/hatch/workspace/makefun/fridge-fff7da1d-fresh/candA-bowling.png")
    print("A done")

# ---------------------------------------------------------------- candidate B
def cand_b():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img, "RGBA")
    fridge_frame(d)
    clock(d, 190, 150)
    d.polygon([(512, 110), (280, 640), (744, 640)], fill=(255, 230, 150, 46))
    # bunting
    d.line([(150, 250), (512, 300), (874, 250)], fill=(200, 205, 220), width=3)
    cols = [(235, 110, 110), (250, 200, 90), (120, 210, 150), (110, 170, 240), (200, 140, 230)]
    for i in range(9):
        x = 190 + i * 80
        y = 258 + int(26 * math.sin(i / 8 * math.pi))
        d.polygon([(x - 20, y), (x + 20, y), (x, y + 34)], fill=cols[i % 5])
    # eggs on top shelf watching
    shelf(d, 360)
    rr(d, [180, 292, 470, 360], 10, (200, 165, 120), outline=(150, 120, 85), w=3)
    for i in range(4):
        egg(d, 232 + i * 62, 296, w=52, h=66, mood="shock")
    # confetti
    import random
    random.seed(7)
    for _ in range(26):
        x, y = random.randint(150, 870), random.randint(400, 620)
        c = random.choice(cols)
        d.rectangle([x, y, x + 14, y + 6], fill=c)
    # cake center stage
    cx, cy = 512, 700
    d.ellipse([cx - 215, cy + 96, cx + 215, cy + 140], fill=(225, 232, 240))
    rr(d, [cx - 185, cy - 60, cx + 185, cy + 108], 14, (252, 222, 190), outline=(215, 175, 140), w=3)
    d.rectangle([cx - 185, cy + 18, cx + 185, cy + 44], fill=(245, 150, 175))
    rr(d, [cx - 185, cy - 92, cx + 185, cy - 52], 16, (245, 130, 170))
    for i in range(7):
        x = cx - 160 + i * 53
        d.ellipse([x - 14, cy - 62, x + 14, cy - 34], fill=(245, 130, 170))
    d.ellipse([cx - 120, cy - 128, cx - 84, cy - 92], fill=(220, 50, 60))  # cherry
    d.arc([cx - 104, cy - 142, cx - 78, cy - 112], 300, 80, fill=(70, 160, 80), width=4)
    # party hat on cake
    d.polygon([(cx + 60, cy - 92), (cx + 96, cy - 172), (cx + 132, cy - 92)], fill=(90, 150, 230))
    d.line([cx + 74, cy - 120, cx + 118, cy - 120], fill=YELLOW, width=7)
    d.ellipse([cx + 86, cy - 186, cx + 106, cy - 166], fill=YELLOW)
    face(d, cx - 30, cy + 6, s=1.5, mood="shock")
    # cake arm raised mid-dance
    d.line([cx + 185, cy + 10, cx + 248, cy - 52], fill=INK, width=9)
    d.ellipse([cx + 240, cy - 64, cx + 262, cy - 42], fill=INK)
    # pizza slice dancing right
    px, py = 806, 700
    d.polygon([(px - 84, py - 90), (px + 84, py - 90), (px, py + 120)], fill=(248, 205, 110), outline=(215, 160, 80), width=3)
    rr(d, [px - 90, py - 112, px + 90, py - 82], 12, (225, 160, 85))
    for (ox, oy) in [(-42, -46), (38, -30), (0, 22)]:
        d.ellipse([px + ox - 15, py + oy - 15, px + ox + 15, py + oy + 15], fill=(210, 60, 55))
    d.polygon([(px - 26, py - 112), (px, py - 158), (px + 26, py - 112)], fill=(235, 110, 150))
    face(d, px, py - 52, s=0.95, mood="shock")
    d.line([px - 60, py - 20, px - 108, py - 66], fill=INK, width=7)
    d.line([px + 60, py - 20, px + 108, py - 66], fill=INK, width=7)
    # milk left with party blower, frozen
    mx, my = 212, 700
    d.polygon([(mx - 56, my - 46), (mx, my - 104), (mx + 56, my - 46)], fill=(90, 150, 220))
    rr(d, [mx - 56, my - 46, mx + 56, my + 104], 8, (245, 248, 252), outline=(150, 170, 195), w=3)
    d.rectangle([mx - 56, my + 8, mx + 56, my + 42], fill=(110, 175, 235))
    face(d, mx, my - 14, s=1.0, mood="shock")
    d.line([mx + 14, my + 6, mx + 74, my - 4], fill=(240, 120, 150), width=8)  # blower
    d.line([mx - 56, my + 30, mx - 100, my - 16], fill=INK, width=7)
    # door-opening light spilling from the top-right corner, so the hand
    # shadow reads as a silhouette against it
    d.polygon([(W - 46, 30), (640, 30), (760, 330), (880, 520), (W - 46, 520)], fill=(255, 240, 200, 120))
    d.polygon([(W - 46, 30), (760, 30), (830, 300), (920, 470), (W - 46, 470)], fill=(255, 244, 210, 110))
    # giant hand SHADOW reaching in from the top-right corner:
    # one palm mass + four separated fingers + thumb, angled down-left
    sh = (10, 14, 26, 235)
    palm = [(W - 46, 30), (806, 30), (726, 150), (742, 268), (812, 330), (900, 300), (W - 46, 320)]
    d.polygon(palm, fill=sh)
    fingers = [  # (x, y, length, width, tilt dx)
        (742, 268, 168, 46, -34),
        (800, 300, 196, 48, -26),
        (862, 306, 182, 46, -16),
        (920, 296, 150, 42, -6),
    ]
    for (fx, fy, ln, fw, tilt) in fingers:
        d.polygon([(fx, fy), (fx + fw, fy), (fx + fw + tilt, fy + ln - 20), (fx + tilt, fy + ln - 20)], fill=sh)
        d.ellipse([fx + tilt, fy + ln - 44, fx + fw + tilt, fy + ln], fill=sh)
    # thumb reaching left from the palm
    d.polygon([(748, 190), (706, 252), (730, 278), (776, 222)], fill=sh)
    d.ellipse([700, 240, 736, 282], fill=sh)
    shelf(d, 860)
    # sleepy bottom shelf
    d.polygon([(210, 962), (330, 918), (330, 962)], fill=(250, 205, 95), outline=(215, 160, 80), width=3)
    face(d, 292, 946, s=0.7, mood="happy")
    rr(d, [430, 922, 580, 964], 12, (250, 225, 150), outline=(215, 185, 110), w=3)
    face(d, 505, 940, s=0.7, mood="happy")
    shelf(d, 964)
    img.save("/home/hatch/workspace/makefun/fridge-fff7da1d-fresh/candB-caught.png")
    print("B done")

if __name__ == "__main__":
    cand_a()
    cand_b()
