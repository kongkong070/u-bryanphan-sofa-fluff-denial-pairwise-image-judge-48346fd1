#!/usr/bin/env python3
"""Sofa Fluff Denial: a golden retriever, proudly innocent, amid the evidence.

Draws one 1024x1024 editorial-cartoon PNG with Pillow at 3x supersampling,
then downscales for clean edges. Fully deterministic: every fluff puff is
placed from a fixed seed.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw, ImageFont

SS = 3
W = H = 1024 * SS

# Palette
WALL = (246, 231, 201)
WALL_SHADE = (238, 216, 178)
FLOOR = (176, 118, 74)
FLOOR_DARK = (150, 96, 58)
RUG = (176, 64, 62)
RUG_RING = (222, 170, 96)
SOFA = (35, 128, 133)
SOFA_DARK = (24, 97, 103)
SOFA_LIGHT = (63, 160, 163)
CUSHION = (224, 122, 63)
CUSHION_DARK = (193, 96, 44)
FLUFF = (255, 252, 244)
FLUFF_SHADE = (232, 222, 200)
GOLD = (232, 164, 62)
GOLD_DARK = (196, 122, 38)
GOLD_LIGHT = (250, 199, 104)
CREAM = (255, 238, 199)
INK = (58, 38, 28)
PINK = (238, 140, 140)


def s(v):
    return int(v * SS)


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for name in names:
        if os.path.exists(name):
            return ImageFont.truetype(name, s(size))
    return ImageFont.load_default()


def cloud(d, cx, cy, r, rng, fill=FLUFF, shade=FLUFF_SHADE, puffs=9):
    """One billowing puff of sofa stuffing: overlapping circles + soft shade."""
    for i in range(puffs):
        ang = rng.uniform(0, 6.283)
        dist = rng.uniform(0, r * 0.55)
        pr = r * rng.uniform(0.42, 0.72)
        x, y = cx + dist * rng.choice([-1, 1]) * abs(__import__("math").cos(ang)), cy + dist * 0.55 * __import__("math").sin(ang)
        d.ellipse([s(x - pr), s(y - pr * 0.82), s(x + pr), s(y + pr * 0.82)], fill=fill)
    d.arc([s(cx - r * 0.7), s(cy - r * 0.35), s(cx + r * 0.7), s(cy + r * 0.75)],
          start=15, end=165, fill=shade, width=s(4))


def rounded(d, box, rad, fill, outline=None, width=1):
    d.rounded_rectangle([s(box[0]), s(box[1]), s(box[2]), s(box[3])],
                        radius=s(rad), fill=fill, outline=outline, width=s(width))


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse([s(box[0]), s(box[1]), s(box[2]), s(box[3])],
              fill=fill, outline=outline, width=s(width))


def line(d, pts, fill, width):
    d.line([(s(x), s(y)) for x, y in pts], fill=fill, width=s(width), joint="curve")


def poly(d, pts, fill, outline=None, width=1):
    d.polygon([(s(x), s(y)) for x, y in pts], fill=fill, outline=outline, width=s(width))


def draw_room(d, rng):
    d.rectangle([0, 0, W, s(760)], fill=WALL)
    d.rectangle([0, s(760), W, H], fill=FLOOR)
    for y in (800, 865, 935):
        line(d, [(0, y), (1024, y - 18)], FLOOR_DARK, 5)
    # skirting + wall panels
    d.rectangle([0, s(735), W, s(762)], fill=WALL_SHADE)
    # crooked house-rule sign, knocked askew by the blast
    poly(d, [(64, 238), (286, 218), (296, 326), (74, 348)], (120, 78, 44))
    poly(d, [(80, 252), (272, 234), (280, 312), (88, 332)], (255, 248, 230))
    d.text((s(104), s(256)), "NO DOGS", font=font(34), fill=(176, 64, 62))
    d.text((s(96), s(294)), "ON SOFA!", font=font(34), fill=(176, 64, 62))
    # window with daylight, top right
    rounded(d, (742, 66, 958, 330), 18, (120, 78, 44))
    rounded(d, (758, 82, 942, 314), 12, (196, 231, 240))
    line(d, [(850, 82), (850, 314)], (120, 78, 44), 10)
    line(d, [(758, 198), (942, 198)], (120, 78, 44), 10)
    ellipse(d, [884, 104, 934, 154], (255, 214, 92))
    cloud(d, 812, 140, 34, rng, fill=(255, 255, 255), shade=(210, 230, 235), puffs=6)
    # rug
    ellipse(d, [70, 742, 954, 1006], RUG)
    ellipse(d, [128, 772, 896, 976], RUG_RING)
    ellipse(d, [182, 798, 842, 950], RUG)


def draw_sofa(d, rng):
    # The victim: a teal sofa, one cushion comprehensively exploded.
    rounded(d, (96, 392, 928, 640), 54, SOFA_DARK)          # back
    rounded(d, (118, 412, 906, 560), 44, SOFA)
    rounded(d, (70, 520, 226, 742), 48, SOFA)                # arms
    rounded(d, (798, 520, 954, 742), 48, SOFA)
    rounded(d, (86, 540, 210, 700), 40, SOFA_LIGHT)
    rounded(d, (814, 540, 938, 700), 40, SOFA_LIGHT)
    rounded(d, (206, 566, 512, 716), 34, SOFA_LIGHT)         # surviving seat
    # exploded seat: torn shell, springs, stuffing bursting out
    rounded(d, (512, 566, 818, 716), 34, SOFA_DARK)
    poly(d, [(512, 566), (640, 600), (590, 660), (700, 640), (760, 700),
             (818, 660), (818, 716), (512, 716)], (18, 74, 80))
    for cx in (590, 665, 740):
        for i in range(4):
            d.arc([s(cx - 26), s(606 + i * 20), s(cx + 26), s(640 + i * 20)],
                  start=0, end=180, fill=(190, 196, 200), width=s(6))
    # torn orange cushion, split open like a burst pillow
    poly(d, [(636, 404), (806, 378), (862, 496), (724, 556), (640, 516)], CUSHION)
    poly(d, [(618, 520), (700, 548), (660, 606), (560, 560)], CUSHION_DARK)
    poly(d, [(640, 452), (730, 436), (762, 492), (686, 520), (636, 500)], (90, 52, 34))
    cloud(d, 748, 468, 92, rng, puffs=15)
    cloud(d, 612, 540, 58, rng, puffs=10)
    cloud(d, 790, 548, 54, rng, puffs=10)
    # intact cushion, pointedly untouched, left side
    rounded(d, (252, 436, 442, 584), 36, CUSHION)
    rounded(d, (272, 456, 422, 564), 28, (236, 142, 82))
    ellipse(d, [330, 492, 364, 526], CUSHION_DARK)
    # sofa feet
    for x in (140, 856):
        d.rectangle([s(x), s(716), s(x + 34), s(756)], fill=(90, 56, 32))
    # fluff fountain arcs frozen mid-explosion
    for (x, y, r) in [(560, 360, 34), (668, 316, 44), (790, 352, 36),
                      (872, 440, 30), (486, 430, 28)]:
        cloud(d, x, y, r, rng, puffs=8)


def draw_fluff_field(d, rng):
    # drifts of stuffing across rug and floor
    drifts = [(150, 856, 74), (268, 916, 88), (806, 884, 92), (906, 806, 66),
              (700, 946, 78), (118, 950, 62), (880, 958, 70), (420, 962, 66),
              (196, 782, 48), (836, 756, 50)]
    for x, y, r in drifts:
        cloud(d, x, y, r, rng, puffs=11)
    # airborne tufts everywhere
    for _ in range(46):
        x, y = rng.uniform(40, 984), rng.uniform(120, 820)
        if 360 < x < 680 and 240 < y < 760:
            continue  # keep the star clear
        if x < 330 and y < 370:
            continue  # keep the statement and the house rule readable
        cloud(d, x, y, rng.uniform(12, 30), rng, puffs=6)
    # paw prints in the fluff, leading straight to the suspect
    for i, (x, y) in enumerate([(742, 806), (690, 848), (646, 892)]):
        ellipse(d, [x - 20, y - 14, x + 20, y + 16], FLUFF_SHADE)
        for dx in (-24, -8, 8, 24):
            ellipse(d, [x + dx - 8, y - 34, x + dx + 8, y - 16], FLUFF_SHADE)


def draw_dog(d, rng):
    cx = 512
    # tail: a feathered plume curled round the right haunch, mid-wag
    plume = [(cx + 148, 826), (cx + 224, 796), (cx + 276, 724),
             (cx + 292, 648), (cx + 272, 606)]
    line(d, plume, GOLD_DARK, 74)
    line(d, [(x - 10, y + 6) for x, y in plume], GOLD_LIGHT, 40)
    ellipse(d, [cx + 232, 566, cx + 312, 646], GOLD_LIGHT)
    # haunches + proud chest, sitting very upright
    ellipse(d, [cx - 196, 646, cx - 30, 918], GOLD_DARK)
    ellipse(d, [cx + 30, 646, cx + 196, 918], GOLD_DARK)
    poly(d, [(cx - 150, 520), (cx + 150, 520), (cx + 178, 880),
             (cx + 90, 928), (cx - 90, 928), (cx - 178, 880)], GOLD)
    poly(d, [(cx - 92, 540), (cx + 92, 540), (cx + 116, 842),
             (cx + 58, 898), (cx - 58, 898), (cx - 116, 842)], CREAM)
    # chest feathering
    for i, y in enumerate(range(624, 832, 52)):
        wdt = 66 - abs(i - 3) * 7
        line(d, [(cx - wdt, y), (cx, y + 30), (cx + wdt, y)], (240, 214, 160), 7)
    # front legs: one planted, one raised in a "who, me?" gesture
    rounded(d, (cx - 128, 700, cx - 62, 922), 30, GOLD)
    ellipse(d, [cx - 142, 892, cx - 44, 940], GOLD_LIGHT)
    for dx in (-112, -88):
        line(d, [(cx + dx, 912), (cx + dx, 934)], GOLD_DARK, 5)
    line(d, [(cx + 108, 660), (cx + 196, 560)], GOLD, 58)     # raised foreleg
    ellipse(d, [cx + 158, 498, cx + 240, 578], GOLD_LIGHT)    # raised paw
    for dx in (176, 200, 222):
        ellipse(d, [cx + dx - 13, 492, cx + dx + 13, 528], GOLD_LIGHT)
    ellipse(d, [cx + 186, 530, cx + 222, 562], PINK)          # paw pad
    # hind paws peeking out
    ellipse(d, [cx - 226, 874, cx - 118, 930], GOLD_LIGHT)
    ellipse(d, [cx + 118, 874, cx + 226, 930], GOLD_LIGHT)
    # ears first, then the great innocent head, tilted
    ellipse(d, [cx - 196, 318, cx - 96, 560], GOLD_DARK)
    ellipse(d, [cx + 96, 318, cx + 196, 560], GOLD_DARK)
    ellipse(d, [cx - 178, 352, cx - 116, 524], (214, 142, 52))
    ellipse(d, [cx + 116, 352, cx + 178, 524], (214, 142, 52))
    ellipse(d, [cx - 158, 252, cx + 158, 566], GOLD)
    ellipse(d, [cx - 118, 276, cx + 118, 470], GOLD_LIGHT)
    # muzzle: closed, virtuous smile, one incriminating tuft at the corner
    ellipse(d, [cx - 96, 414, cx + 96, 556], CREAM)
    ellipse(d, [cx - 42, 428, cx + 42, 486], INK)
    ellipse(d, [cx - 28, 436, cx - 4, 456], (120, 96, 88))
    line(d, [(cx, 486), (cx, 508)], INK, 7)
    d.arc([s(cx - 58), s(470), s(cx - 2), s(540)], start=18, end=128, fill=INK, width=s(8))
    d.arc([s(cx + 2), s(470), s(cx + 58), s(540)], start=52, end=162, fill=INK, width=s(8))
    cloud(d, cx + 88, 522, 26, rng, puffs=7)
    # eyes: huge, glossy, looking anywhere but at the sofa
    for ex in (cx - 78, cx + 78):
        ellipse(d, [ex - 34, 348, ex + 34, 424], (255, 255, 255))
        ellipse(d, [ex - 4, 362, ex + 30, 412], (92, 54, 28))   # pupils slid sideways
        ellipse(d, [ex + 4, 368, ex + 18, 384], (255, 255, 255))
    # raised brows of total innocence
    d.arc([s(cx - 122), s(306), s(cx - 36), s(366)], start=195, end=330, fill=GOLD_DARK, width=s(11))
    d.arc([s(cx + 36), s(306), s(cx + 122), s(366)], start=210, end=345, fill=GOLD_DARK, width=s(11))
    # blush + freckles
    ellipse(d, [cx - 146, 452, cx - 92, 492], (246, 170, 140))
    ellipse(d, [cx + 92, 452, cx + 146, 492], (246, 170, 140))
    # fluff crown + a tuft on the nose, worn like it means nothing
    cloud(d, cx - 30, 262, 44, rng, puffs=9)
    cloud(d, cx + 58, 282, 32, rng, puffs=7)
    cloud(d, cx - 6, 424, 18, rng, puffs=6)
    # tilted halo, slipping
    d.ellipse([s(cx - 96), s(196), s(cx + 84), s(240)], outline=(245, 196, 64), width=s(13))


def draw_speech(d):
    # speech bubble: the official statement
    rounded(d, (40, 40, 528, 198), 42, (255, 255, 255), outline=INK, width=6)
    poly(d, [(330, 188), (420, 300), (252, 196)], (255, 255, 255))
    line(d, [(330, 190), (420, 298)], INK, 6)
    line(d, [(420, 298), (256, 198)], INK, 6)
    lines = ["I have NEVER seen", "that sofa in my life."]
    f = font(40)
    for i, text in enumerate(lines):
        d.text((s(68), s(66 + i * 56)), text, font=f, fill=INK)


def main():
    rng = random.Random(48346)
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)
    draw_room(d, rng)
    draw_sofa(d, rng)
    draw_fluff_field(d, rng)
    draw_dog(d, rng)
    draw_speech(d)
    img = img.resize((1024, 1024), Image.LANCZOS)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):  # clear children only, never the dir
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)
    print("wrote", os.path.join(out_dir, "entry.png"), img.size)


if __name__ == "__main__":
    main()
