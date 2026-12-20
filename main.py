"""Caught Red-Handed: The Guilty Cat.

A wordless gag drawn entirely with Pillow primitives: an orange tabby
sits bolt upright beside a freshly toppled coffee mug, one paw raised
in a theatrical "wasn't me", eyes locked on the ceiling, a crooked
halo slipping off one ear -- while a trail of coffee paw prints leads
straight from the spill to its other, still-dripping paw.
"""

import math
import os

from PIL import Image, ImageDraw

W, H = 1400, 1000
S = 2  # supersample, then downscale for smooth edges

INK = (43, 32, 28)
WALL = (250, 238, 214)
WALL_LOW = (243, 222, 188)
FLOOR = (196, 141, 96)
FLOOR_LINE = (172, 118, 76)
RUG = (178, 74, 64)
RUG_RING = (224, 178, 120)
CAT = (242, 150, 58)
CAT_DARK = (205, 105, 34)
CAT_CREAM = (255, 233, 201)
PINK = (244, 150, 150)
COFFEE = (92, 52, 30)
COFFEE_LIGHT = (128, 79, 44)
MUG = (52, 116, 164)
MUG_DARK = (36, 84, 124)
GOLD = (245, 190, 60)
WHITE = (255, 255, 255)
SWEAT = (110, 190, 235)


def sc(points):
    return [(x * S, y * S) for x, y in points]


def ellipse(d, box, fill, outline=None, width=0):
    d.ellipse([box[0] * S, box[1] * S, box[2] * S, box[3] * S],
              fill=fill, outline=outline, width=width * S)


def poly(d, points, fill, outline=None, width=0):
    d.polygon(sc(points), fill=fill)
    if outline:
        d.line(sc(points + [points[0]]), fill=outline,
               width=width * S, joint="curve")


def line(d, points, fill, width):
    d.line(sc(points), fill=fill, width=width * S, joint="curve")
    for x, y in (points[0], points[-1]):
        r = width / 2
        ellipse(d, [x - r, y - r, x + r, y + r], fill)


def arc(d, box, start, end, fill, width):
    d.arc([box[0] * S, box[1] * S, box[2] * S, box[3] * S],
          start, end, fill=fill, width=width * S)


def blob(d, cx, cy, rx, ry, wobble, fill, seed=0):
    pts = []
    for i in range(48):
        a = 2 * math.pi * i / 48
        w = 1 + wobble * math.sin(3 * a + seed) + 0.5 * wobble * math.sin(7 * a + seed * 2)
        pts.append((cx + rx * w * math.cos(a), cy + ry * w * math.sin(a)))
    poly(d, pts, fill)


def paw_print(d, cx, cy, size, angle, fill):
    ca, sa = math.cos(angle), math.sin(angle)

    def place(dx, dy):
        return (cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)

    blob(d, *place(0, size * 0.25), size * 0.62, size * 0.5, 0.08, fill, seed=cx)
    for dx, dy in ((-0.75, -0.45), (-0.28, -0.75), (0.28, -0.75), (0.75, -0.45)):
        x, y = place(dx * size, dy * size)
        ellipse(d, [x - size * 0.24, y - size * 0.3,
                    x + size * 0.24, y + size * 0.3], fill)


def draw_room(d):
    d.rectangle([0, 0, W * S, 700 * S], fill=WALL)
    d.rectangle([0, 640 * S, W * S, 700 * S], fill=WALL_LOW)
    d.rectangle([0, 700 * S, W * S, H * S], fill=FLOOR)
    line(d, [(0, 700), (W, 700)], INK, 6)
    for y in (770, 845, 925):
        line(d, [(0, y), (W, y)], FLOOR_LINE, 4)
    for x, y in ((180, 735), (620, 808), (1080, 735), (360, 888), (900, 888)):
        line(d, [(x, y), (x, y + 62)], FLOOR_LINE, 4)
    # window with morning light, top right
    ellipse(d, [1050, 70, 1330, 350], (186, 222, 240), INK, 7)
    line(d, [(1190, 78), (1190, 342)], INK, 6)
    line(d, [(1058, 210), (1322, 210)], INK, 6)
    ellipse(d, [1230, 105, 1300, 175], (255, 214, 90), INK, 5)
    # hanging picture of a fish, knocked crooked
    poly(d, [(120, 110), (390, 80), (420, 320), (150, 355)], WHITE, INK, 8)
    poly(d, [(185, 225), (300, 165), (345, 225), (300, 285)], MUG, INK, 5)
    poly(d, [(185, 225), (140, 180), (145, 275)], MUG_DARK, INK, 5)
    ellipse(d, [308, 205, 330, 227], INK)
    # rug
    ellipse(d, [90, 740, 1310, 985], RUG, INK, 6)
    ellipse(d, [170, 775, 1230, 955], None, RUG_RING, 8)
    ellipse(d, [260, 805, 1140, 930], None, RUG_RING, 5)


def draw_spill_and_mug(d):
    # spreading coffee puddle
    blob(d, 1010, 880, 300, 78, 0.16, COFFEE, seed=1.3)
    blob(d, 960, 862, 210, 52, 0.2, COFFEE_LIGHT, seed=4.0)
    blob(d, 1150, 838, 120, 34, 0.22, COFFEE, seed=2.2)
    for x, y, r in ((700, 905, 16), (760, 940, 11), (1280, 905, 14),
                    (1245, 800, 9), (840, 800, 8)):
        ellipse(d, [x - r, y - r * 0.55, x + r, y + r * 0.55], COFFEE)
    # paw-print trail from the puddle back to the cat, out in the open
    paw_print(d, 815, 822, 36, -0.6, COFFEE)
    paw_print(d, 720, 868, 36, 0.5, COFFEE)
    paw_print(d, 640, 820, 34, -0.4, COFFEE)
    # the mug, on its side, mouth toward the puddle
    poly(d, [(1015, 700), (1185, 655), (1235, 800), (1065, 850)],
         MUG, INK, 8)
    ellipse(d, [985, 690, 1095, 860], MUG_DARK, INK, 8)
    ellipse(d, [1010, 712, 1072, 838], COFFEE, INK, 5)
    arc(d, [1140, 585, 1305, 745], -95, 130, INK, 22)
    arc(d, [1140, 585, 1305, 745], -95, 130, MUG, 11)
    # white stripe + heart on the mug body
    line(d, [(1095, 688), (1145, 832)], WHITE, 16)
    blob(d, 1175, 745, 26, 24, 0.25, (232, 84, 96), seed=0.7)
    # last drips still falling from the rim
    for x, y, r in ((1005, 880, 10), (1045, 905, 8), (980, 845, 7)):
        poly(d, [(x, y - r * 1.8), (x - r, y + r * 0.4), (x + r, y + r * 0.4)],
             COFFEE)
        ellipse(d, [x - r, y - r * 0.3, x + r, y + r], COFFEE)
    # motion ticks: it JUST went over
    for x1, y1, x2, y2 in ((960, 640, 905, 600), (1010, 610, 980, 545),
                           (1090, 590, 1095, 520)):
        line(d, [(x1, y1), (x2, y2)], INK, 9)


def draw_cat(d):
    # tail curled around the front, tip dipped in the evidence
    arc(d, [180, 690, 760, 950], 15, 205, INK, 58)
    arc(d, [180, 690, 760, 950], 15, 205, CAT, 42)
    for a in (0.55, 0.95, 1.35):
        x = 470 + 290 * math.cos(a)
        y = 820 + 130 * math.sin(a)
        line(d, [(x - 8, y - 26), (x + 10, y + 24)], CAT_DARK, 13)
    ellipse(d, [700, 832, 792, 902], CAT, INK, 6)
    ellipse(d, [748, 862, 792, 902], COFFEE)
    # body, sitting bolt upright
    ellipse(d, [300, 470, 680, 905], CAT, INK, 8)
    ellipse(d, [395, 585, 590, 885], CAT_CREAM)
    for x, y in ((345, 600), (330, 680), (640, 600), (652, 685)):
        line(d, [(x - 26, y), (x + 26, y + 14)], CAT_DARK, 14)
    # haunches and feet
    ellipse(d, [255, 745, 440, 905], CAT, INK, 7)
    ellipse(d, [545, 745, 725, 905], CAT, INK, 7)
    ellipse(d, [330, 855, 480, 925], CAT_CREAM, INK, 7)
    ellipse(d, [510, 855, 660, 925], CAT_CREAM, INK, 7)
    for x in (385, 425, 565, 605):
        line(d, [(x, 878), (x, 908)], INK, 5)
    # left front leg planted; its paw is wet with coffee
    poly(d, [(405, 660), (472, 660), (465, 870), (410, 870)], CAT, INK, 7)
    ellipse(d, [405, 625, 472, 695], CAT, INK, 7)
    ellipse(d, [412, 632, 465, 688], CAT)
    ellipse(d, [398, 845, 482, 915], COFFEE, INK, 7)
    for x in (425, 452):
        line(d, [(x, 862), (x, 892)], INK, 5)
    # right front leg raised clear of the ear: "wasn't me"
    poly(d, [(560, 615), (650, 655), (810, 455), (725, 405)], CAT, INK, 8)
    ellipse(d, [720, 325, 862, 462], CAT_CREAM, INK, 8)
    for x, y in ((756, 358), (795, 346), (830, 362)):
        ellipse(d, [x - 18, y - 23, x + 18, y + 23], PINK, INK, 4)
    ellipse(d, [768, 390, 822, 438], PINK, INK, 4)
    # ears flattened sideways in alarm
    poly(d, [(330, 300), (205, 215), (300, 405)], CAT, INK, 8)
    poly(d, [(318, 312), (248, 255), (300, 375)], PINK)
    poly(d, [(625, 285), (765, 205), (665, 400)], CAT, INK, 8)
    poly(d, [(632, 300), (712, 248), (655, 372)], PINK)
    # head
    ellipse(d, [295, 235, 680, 585], CAT, INK, 9)
    for x in (425, 490, 555):
        line(d, [(x, 252), (x - 6, 305)], CAT_DARK, 15)
    ellipse(d, [380, 420, 600, 575], CAT_CREAM)
    # huge eyes, pupils slid hard away from the mug
    ellipse(d, [345, 340, 475, 480], WHITE, INK, 7)
    ellipse(d, [505, 340, 635, 480], WHITE, INK, 7)
    ellipse(d, [352, 362, 412, 452], INK)
    ellipse(d, [512, 362, 572, 452], INK)
    ellipse(d, [366, 378, 390, 404], WHITE)
    ellipse(d, [526, 378, 550, 404], WHITE)
    # raised brows
    arc(d, [345, 300, 475, 375], 195, 330, INK, 10)
    arc(d, [505, 300, 635, 375], 210, 345, INK, 10)
    # nose and a tiny guilty "o" mouth
    poly(d, [(462, 478), (518, 478), (490, 512)], PINK, INK, 5)
    ellipse(d, [468, 522, 512, 562], (120, 55, 45), INK, 5)
    ellipse(d, [480, 540, 502, 560], PINK)
    # whiskers, stiff with panic
    for y1, y2 in ((470, 440), (500, 500), (528, 558)):
        line(d, [(375, y1), (225, y2)], INK, 5)
        line(d, [(605, y1), (755, y2 - 18)], INK, 5)
    # blush + sweat drops flying
    ellipse(d, [330, 478, 405, 522], (250, 170, 140))
    ellipse(d, [580, 478, 652, 522], (250, 170, 140))
    for x, y, r in ((255, 330, 17), (215, 420, 13), (720, 300, 15)):
        poly(d, [(x, y - r * 1.9), (x - r, y + r * 0.5), (x + r, y + r * 0.5)],
             SWEAT, INK, 4)
        ellipse(d, [x - r, y - r * 0.2, x + r, y + r], SWEAT)
    # the crooked halo, slipping off
    halo = []
    for i in range(60):
        a = 2 * math.pi * i / 60
        x = 505 + 150 * math.cos(a)
        y = 185 + 42 * math.sin(a) - 38 * math.cos(a)
        halo.append((x, y))
    d.line(sc(halo + [halo[0]]), fill=INK, width=17 * S, joint="curve")
    d.line(sc(halo + [halo[0]]), fill=GOLD, width=9 * S, joint="curve")
    for x, y in ((330, 120), (685, 95), (640, 175)):
        line(d, [(x - 16, y), (x + 16, y)], GOLD, 7)
        line(d, [(x, y - 16), (x, y + 16)], GOLD, 7)


def main():
    img = Image.new("RGB", (W * S, H * S), WALL)
    d = ImageDraw.Draw(img)
    draw_room(d)
    draw_spill_and_mug(d)
    draw_cat(d)
    img = img.resize((W, H), Image.LANCZOS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.png")
        img.save(path)
    except OSError:
        img.save("entry.png")


if __name__ == "__main__":
    main()
