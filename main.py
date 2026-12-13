#!/usr/bin/env python3
"""The Cat Is Innocent: a serene cat, one unmistakable paper trail."""
import math
import os
import struct
import zlib

S = 2
W = H = 1024
CW = W * S
px = bytearray(CW * CW * 3)

def C(hexs):
    return tuple(int(hexs[i:i+2], 16) for i in (0, 2, 4))

WALL = C("79c7bd")
WALL2 = C("67b8ad")
FLOOR = C("315f6b")
FLOOR2 = C("2a525e")
INK = C("21333b")
PAPER = C("fffaf0")
PAPER_SH = C("e8ddc9")
ORANGE = C("f59b3c")
ORANGE_D = C("d97a24")
CREAM = C("ffe3b3")
PINK = C("ef7d9b")
RED = C("e4574f")
TEAL_D = C("1f6f6a")
GOLD = C("ffd166")

def put(x, y, col):
    x = int(x); y = int(y)
    if 0 <= x < CW and 0 <= y < CW:
        i = (y * CW + x) * 3
        px[i:i+3] = bytes(col)

def rect(x0, y0, x1, y1, col):
    x0, y0, x1, y1 = int(x0*S), int(y0*S), int(x1*S), int(y1*S)
    row = bytes(col) * max(0, x1-x0)
    for y in range(max(0, y0), min(CW, y1)):
        i = (y*CW + max(0, x0)) * 3
        px[i:i+len(row)] = row

def ellipse(cx, cy, rx, ry, col):
    cx, cy, rx, ry = cx*S, cy*S, rx*S, ry*S
    for y in range(int(cy-ry), int(cy+ry)+1):
        if not 0 <= y < CW:
            continue
        t = (y-cy)/ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(max(0.0, 1-t*t))
        x0, x1 = int(cx-dx), int(cx+dx)
        row = bytes(col) * max(0, x1-x0)
        i = (y*CW + max(0, x0)) * 3
        px[i:i+len(row)] = row

def circle(cx, cy, r, col):
    ellipse(cx, cy, r, r, col)

def poly(points, col):
    pts = [(x*S, y*S) for x, y in points]
    ys = [p[1] for p in pts]
    for y in range(int(min(ys)), int(max(ys))+1):
        if not 0 <= y < CW:
            continue
        xs = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y-y1) * (x2-x1) / (y2-y1))
        xs.sort()
        for a, b in zip(xs[::2], xs[1::2]):
            x0, x1 = int(a), int(b)
            row = bytes(col) * max(0, x1-x0)
            i = (y*CW + max(0, x0)) * 3
            px[i:i+len(row)] = row

def thick_line(points, width, col):
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        steps = max(2, int(math.hypot(x2-x1, y2-y1) * 2))
        for i in range(steps+1):
            t = i/steps
            circle(x1+(x2-x1)*t, y1+(y2-y1)*t, width/2, col)

def arc(cx, cy, rx, ry, a0, a1, width, col):
    pts = []
    for i in range(61):
        a = math.radians(a0 + (a1-a0)*i/60)
        pts.append((cx+rx*math.cos(a), cy+ry*math.sin(a)))
    thick_line(pts, width, col)

def ribbon(points, width, col, edge=None):
    if edge:
        thick_line(points, width+10, edge)
    thick_line(points, width, col)

def draw():
    # bathroom: calm teal wall, dark floor, nothing competing with the gag
    rect(0, 0, W, 705, WALL)
    rect(0, 705, W, H, FLOOR)
    for x in range(0, W+1, 128):
        rect(x, 0, x+4, 705, WALL2)
    for y in (176, 352, 528):
        rect(0, y, W, y+4, WALL2)
    rect(0, 690, W, 712, TEAL_D)
    for x in (-200, 80, 360, 640, 920):
        thick_line([(x+180, 712), (x, 1024)], 5, FLOOR2)
    thick_line([(0, 850), (1024, 850)], 5, FLOOR2)

    # nearly empty toilet roll, high on the left
    ellipse(185, 318, 118, 112, INK)
    ellipse(185, 310, 112, 106, PAPER)
    ellipse(185, 310, 58, 54, PAPER_SH)
    ellipse(185, 310, 38, 35, C("b08968"))
    ellipse(185, 310, 20, 18, C("7c5a3e"))
    rect(58, 205, 312, 228, INK)
    circle(58, 216, 17, INK)
    circle(312, 216, 17, INK)

    # THE clue: one huge white ribbon unspooling in an S to the cat
    trail = [(185, 390), (180, 500), (205, 610), (285, 700),
             (420, 765), (565, 800), (675, 835), (720, 885)]
    ribbon(trail, 104, PAPER, PAPER_SH)
    # perforation dashes marching down the ribbon
    for (x, y, a) in [(183, 455, 0), (196, 575, 12), (262, 678, 38),
                      (392, 748, 18), (532, 790, 8), (648, 825, 22)]:
        dx, dy = 34*math.cos(math.radians(a)), 34*math.sin(math.radians(a))
        thick_line([(x-dx, y-dy), (x+dx, y+dy)], 7, C("cbbfa5"))

    # soft shadow, then the statue of innocence
    ellipse(725, 925, 235, 52, C("24444e"))
    # tail curled neatly around the side, striped tip
    arc(725, 790, 225, 145, -35, 155, 58, ORANGE_D)
    arc(725, 790, 225, 145, 118, 155, 60, CREAM)
    # body and belly
    ellipse(725, 705, 198, 238, ORANGE)
    ellipse(725, 745, 122, 178, CREAM)
    # ears
    poly([(592, 360), (565, 205), (690, 285)], ORANGE)
    poly([(858, 360), (885, 205), (760, 285)], ORANGE)
    poly([(603, 335), (590, 248), (660, 292)], PINK)
    poly([(847, 335), (860, 248), (790, 292)], PINK)
    # halo: a little too innocent
    ellipse(725, 205, 112, 30, GOLD)
    ellipse(725, 205, 82, 16, WALL)
    # head
    circle(725, 435, 172, ORANGE)
    ellipse(725, 512, 96, 68, CREAM)
    for dx in (-58, 0, 58):
        thick_line([(725+dx, 285), (725+dx, 335)], 17, ORANGE_D)
    # serenely closed eyes, tiny nose, smug little mouth
    arc(650, 445, 42, 30, 15, 165, 13, INK)
    arc(800, 445, 42, 30, 15, 165, 13, INK)
    poly([(705, 498), (745, 498), (725, 522)], PINK)
    arc(702, 522, 24, 18, 10, 150, 9, INK)
    arc(748, 522, 24, 18, 30, 170, 9, INK)
    for side in (-1, 1):
        for dy in (-18, 8, 34):
            thick_line([(725+side*105, 500+dy),
                        (725+side*205, 488+dy*2)], 7, INK)
    # front legs pressed together in perfect composure
    ellipse(665, 800, 52, 128, ORANGE)
    ellipse(785, 800, 52, 128, ORANGE)
    # the ribbon's end, trapped squarely under both neat paws
    ribbon([(640, 905), (725, 918), (815, 905)], 78, PAPER, PAPER_SH)
    ellipse(662, 908, 62, 34, CREAM)
    ellipse(788, 908, 62, 34, CREAM)
    for x in (640, 662, 684, 766, 788, 810):
        thick_line([(x, 892), (x, 912)], 6, ORANGE_D)
    # one stray sheet draped over an ear, unnoticed, allegedly
    ribbon([(845, 300), (895, 380), (880, 470)], 54, PAPER, PAPER_SH)

def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        for x in range(W):
            r = g = b = 0
            for dy in range(S):
                base = ((y*S+dy)*CW + x*S) * 3
                for dx in range(S):
                    i = base + dx*3
                    r += px[i]; g += px[i+1]; b += px[i+2]
            n = S*S
            raw += bytes((r//n, g//n, b//n))
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff))
    png = (b"\x89PNG\r\n\x1a\n" +
           chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)) +
           chunk(b"IDAT", zlib.compress(bytes(raw), 9)) +
           chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)

def main():
    draw()
    try:
        os.makedirs("/output", exist_ok=True)
        write_png("/output/entry.png")
    except OSError:
        os.makedirs("output", exist_ok=True)
        write_png("output/entry.png")

if __name__ == "__main__":
    main()
