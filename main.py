#!/usr/bin/env python3
"""Deny Everything: a golden retriever, an exploded sofa cushion, total innocence.

Stdlib-only editorial cartoon rendered as a 1024x1024 PNG.
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)

# palette
WALL = (250, 231, 196)
WALL_D = (243, 214, 168)
FLOOR = (146, 96, 62)
FLOOR_D = (122, 78, 48)
SOFA = (32, 110, 122)
SOFA_D = (22, 82, 94)
SOFA_L = (52, 138, 150)
CUSHION = (238, 120, 92)
CUSHION_D = (205, 92, 66)
FLUFF = (255, 252, 244)
FLUFF_S = (222, 214, 196)
GOLD = (232, 168, 74)
GOLD_D = (196, 128, 46)
GOLD_L = (247, 199, 116)
CREAM = (255, 238, 204)
INK = (48, 36, 28)
PINK = (238, 140, 140)
RED = (196, 58, 48)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    x0, x1 = max(0, x0), min(W - 1, x1)
    row = bytes(c) * (x1 - x0 + 1)
    for y in range(max(0, y0), min(H - 1, y1) + 1):
        i = (y * W + x0) * 3
        px[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(int(cx - dx), y, int(cx + dx), y, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def polygon(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(int(x1 + (y - y1) * (x2 - x1) / (y2 - y1)))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], y, nodes[i + 1], y, c)


def thick_line(x0, y0, x1, y1, r, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        circle(int(x0 + (x1 - x0) * s / steps), int(y0 + (y1 - y0) * s / steps), r, c)


def rounded_rect(x0, y0, x1, y1, r, c):
    rect(x0 + r, y0, x1 - r, y1, c)
    rect(x0, y0 + r, x1, y1 - r, c)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)):
        circle(cx, cy, r, c)


def fluff_blob(cx, cy, r):
    circle(cx + 4, cy + 6, r, FLUFF_S)
    for dx, dy, rr in ((-0.55, 0.1, 0.62), (0.55, 0.1, 0.62), (0, -0.45, 0.7),
                       (-0.3, -0.25, 0.6), (0.3, -0.25, 0.6), (0, 0.25, 0.75)):
        circle(int(cx + dx * r), int(cy + dy * r), int(rr * r), FLUFF)


def draw():
    # room
    rect(0, 0, W - 1, 760, WALL)
    rect(0, 760, W - 1, H - 1, FLOOR)
    for x in range(0, W, 128):
        rect(x, 760, x + 4, H - 1, FLOOR_D)
    rect(0, 752, W - 1, 762, WALL_D)
    # picture frame, knocked crooked
    polygon([(120, 110), (330, 80), (345, 250), (135, 282)], INK)
    polygon([(140, 128), (315, 102), (327, 232), (152, 260)], (178, 216, 228))
    circle(275, 150, 26, (250, 205, 80))
    polygon([(152, 260), (225, 180), (285, 245), (327, 232)], (110, 168, 110))
    # burst lines behind sofa
    for ang in range(200, 341, 20):
        a = math.radians(ang)
        thick_line(int(512 + 330 * math.cos(a)), int(470 + 300 * math.sin(a)),
                   int(512 + 410 * math.cos(a)), int(470 + 375 * math.sin(a)), 7, RED)

    # sofa: back, arms, seat, legs
    rounded_rect(150, 360, 874, 700, 70, SOFA_D)
    rounded_rect(175, 385, 849, 675, 60, SOFA)
    rounded_rect(120, 500, 285, 790, 65, SOFA_D)
    rounded_rect(739, 500, 904, 790, 65, SOFA_D)
    rounded_rect(140, 520, 268, 770, 55, SOFA_L)
    rounded_rect(756, 520, 884, 770, 55, SOFA_L)
    rounded_rect(250, 620, 774, 800, 45, SOFA)
    rect(205, 795, 240, 845, INK)
    rect(784, 795, 819, 845, INK)
    # surviving side cushions
    rounded_rect(255, 440, 420, 650, 40, CUSHION_D)
    rounded_rect(604, 440, 769, 650, 40, CUSHION_D)
    rounded_rect(272, 457, 403, 633, 34, CUSHION)
    rounded_rect(621, 457, 752, 633, 34, CUSHION)

    # the exploded middle cushion: torn shell + erupting fluff
    polygon([(415, 640), (440, 470), (500, 545), (545, 450), (590, 540),
             (612, 640), (560, 600), (512, 655), (462, 598)], CUSHION)
    polygon([(440, 640), (462, 520), (505, 575), (540, 510), (585, 640)], FLUFF_S)
    for cx, cy, r in ((512, 500, 95), (430, 545, 62), (600, 540, 66),
                      (470, 430, 55), (565, 425, 58), (512, 590, 80)):
        fluff_blob(cx, cy, r)

    # dog tail, wagging innocently off to the right
    for s in range(41):
        t = s / 40
        x = 640 + 190 * t
        y = 800 - 150 * math.sin(t * math.pi * 0.75)
        circle(int(x), int(y), int(34 - 10 * t), GOLD_D)
    fluff_blob(838, 672, 34)

    # dog body, sitting upright and proud in the wreckage
    ellipse(512, 745, 165, 165, GOLD)
    ellipse(512, 770, 105, 135, CREAM)
    # haunches + front legs + paws
    ellipse(385, 830, 80, 62, GOLD_D)
    ellipse(639, 830, 80, 62, GOLD_D)
    rounded_rect(448, 720, 498, 895, 24, GOLD)
    rounded_rect(526, 720, 576, 895, 24, GOLD)
    ellipse(468, 902, 48, 26, GOLD_L)
    ellipse(556, 902, 48, 26, GOLD_L)
    for x in (452, 468, 484, 540, 556, 572):
        thick_line(x, 890, x, 912, 3, GOLD_D)
    # collar + tag
    thick_line(430, 640, 594, 640, 15, RED)
    circle(512, 672, 17, (250, 205, 80))
    circle(512, 672, 8, (222, 170, 50))

    # ears behind head
    ellipse(388, 470, 58, 118, GOLD_D)
    ellipse(636, 470, 58, 118, GOLD_D)
    ellipse(396, 490, 34, 88, GOLD)
    ellipse(628, 490, 34, 88, GOLD)
    # head
    ellipse(512, 470, 142, 132, GOLD_L)
    ellipse(512, 430, 120, 95, GOLD)
    # snout
    ellipse(512, 545, 82, 58, CREAM)
    ellipse(512, 518, 34, 24, INK)
    ellipse(500, 510, 11, 7, (120, 105, 95))
    # smug closed-eye arcs + raised brows
    for cx in (452, 572):
        for a in range(15, 166, 6):
            t = math.radians(a)
            circle(int(cx + 34 * math.cos(t)), int(468 - 20 * math.sin(t)), 6, INK)
    thick_line(418, 408, 486, 392, 7, GOLD_D)
    thick_line(538, 392, 606, 408, 7, GOLD_D)
    # calm little smirk, one fang of pure innocence
    for a in range(200, 331, 5):
        t = math.radians(a)
        circle(int(512 + 46 * math.cos(t)), int(548 - 30 * math.sin(t)), 5, INK)
    polygon([(548, 568), (564, 568), (556, 592)], FLUFF)
    circle(408, 530, 24, PINK)
    circle(616, 530, 24, PINK)
    # fluff stuck on head and chin -- evidence he has never seen before
    fluff_blob(512, 322, 42)
    fluff_blob(452, 348, 28)
    fluff_blob(578, 600, 26)

    # torn cushion shell flaps draped either side of the dog, stuffing spilling out
    polygon([(300, 660), (345, 585), (378, 645), (408, 575), (425, 680),
             (385, 640), (350, 700), (318, 640)], CUSHION_D)
    polygon([(724, 660), (679, 585), (646, 645), (616, 575), (599, 680),
             (639, 640), (674, 700), (706, 640)], CUSHION_D)
    fluff_blob(362, 648, 34)
    fluff_blob(662, 648, 34)
    # stuffing erupting over the seat front and piling at his feet
    for cx, cy, r in ((330, 790, 52), (694, 790, 52), (512, 862, 46),
                      (405, 905, 40), (625, 905, 40)):
        fluff_blob(cx, cy, r)
    # one guilty shred of cushion fabric hanging from the sofa arm
    polygon([(838, 560), (895, 585), (880, 665), (852, 620), (830, 680)], CUSHION)
    fluff_blob(862, 640, 30)

    # fluff absolutely everywhere
    spots = [(180, 300, 40), (860, 280, 46), (770, 170, 34), (250, 640, 38),
             (820, 520, 36), (150, 860, 52), (880, 880, 56), (300, 930, 44),
             (720, 945, 48), (512, 955, 40), (95, 520, 34), (935, 680, 38),
             (350, 210, 30), (680, 300, 32), (210, 760, 36), (800, 790, 34)]
    for cx, cy, r in spots:
        fluff_blob(cx, cy, r)
    # drifting single puffs
    for cx, cy in ((300, 140), (620, 120), (905, 420), (110, 390), (455, 165), (735, 640)):
        circle(cx, cy, 13, FLUFF)
        circle(cx + 16, cy + 6, 9, FLUFF)


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    draw()
    data = png_bytes()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.png"
        with open(path, "wb") as f:
            f.write(data)
    except OSError:
        path = "./entry.png"
        with open(path, "wb") as f:
            f.write(data)
    print(path, len(data))


if __name__ == "__main__":
    main()
