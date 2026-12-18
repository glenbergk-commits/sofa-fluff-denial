#!/usr/bin/env python3
"""Paint "Sofa Fluff Denial" -- the retriever's official statement.

The scene, staged as one editorial cartoon panel:

The middle of a rust-red sofa has burst apart.  Stuffing hangs in
the air, drifts across the surviving cushions and pools on the
floorboards.  In the middle of the wreckage sits a golden retriever
-- but this time he is not facing the accusation.  He has turned
three-quarters away, nose in the air, eyes slid off to the side,
tail wagging gently, and he is giving his statement to the room in
general, in a neat speech balloon:

    "I saw nothing."

The balloon is part of the picture on purpose: this round's judge
brief says words inside the entry are read as part of the image, so
the denial gets said out loud instead of only acted.

The painting is drawn with Pillow at double size and reduced to
1024 x 1024.  A fixed seed drives every wobble, so the file that
comes out is byte-identical on every run.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SS = 2
SIZE = 1024
W = SIZE * SS

# ---------------------------------------------------------------- palette
WALL_HI = (216, 228, 205)      # pale sage wall, light at the top
WALL_LO = (188, 205, 172)
FLOOR = (196, 150, 96)         # honey oak floor
FLOOR_DK = (164, 118, 70)

SOFA = (172, 88, 60)           # rust-red sofa
SOFA_HI = (192, 108, 76)
SOFA_DK = (140, 66, 44)
SOFA_DEEP = (104, 48, 32)      # inside the burst cushion
LINING = (226, 205, 178)       # torn fabric, pale side

COAT = (228, 170, 92)          # golden coat
COAT_DK = (196, 132, 58)       # ears and shadow side
COAT_HI = (246, 204, 128)
CREAM = (250, 234, 194)        # muzzle and chest
NOSE = (62, 42, 34)
COLLAR = (52, 110, 120)        # teal collar this time
TAG = (244, 198, 92)

FLUFF = (253, 251, 245)
FLUFF_DN = (226, 222, 212)
INK = (52, 36, 26)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def X(v):
    return int(round(v * SS))


def bx(x0, y0, x1, y1):
    return [X(x0), X(y0), X(x1), X(y1)]


rng = random.Random(20261219)


def cloud_pts(cx, cy, rx, ry, n=24, wob=0.15):
    """Lumpy closed outline for one puff of stuffing."""
    ph = rng.uniform(0, math.tau)
    pts = []
    for i in range(n):
        t = ph + math.tau * i / n
        r = 1.0 + wob * math.sin(3 * t + ph) + 0.4 * wob * math.sin(5 * t + 0.9)
        pts.append((X(cx + rx * r * math.cos(t)),
                    X(cy + ry * r * math.sin(t))))
    return pts


def puff(d, cx, cy, rx, ry):
    d.polygon(cloud_pts(cx, cy, rx, ry), fill=FLUFF)
    d.polygon(cloud_pts(cx, cy + ry * 0.5, rx * 0.62, ry * 0.36),
              fill=FLUFF_DN)
    d.polygon(cloud_pts(cx, cy - ry * 0.18, rx * 0.84, ry * 0.64),
              fill=FLUFF)


# ------------------------------------------------------------------- room
def paint_room(img):
    d = ImageDraw.Draw(img)
    bands = 48
    for i in range(bands):
        t = i / (bands - 1)
        col = tuple(int(WALL_HI[c] + (WALL_LO[c] - WALL_HI[c]) * t)
                    for c in range(3))
        d.rectangle([0, X(690 * i / bands), W, X(690 * (i + 1) / bands) + 2],
                    fill=col)
    d.rectangle([0, X(690), W, W], fill=FLOOR)
    d.rectangle([0, X(690), W, X(703)], fill=FLOOR_DK)
    for fx in (140, 420, 700, 950):
        d.line([X(fx), X(703), X(fx - 36), W], fill=FLOOR_DK, width=X(3))
    # the sofa's soft shadow
    sh = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.ellipse(bx(46, 776, 978, 902), fill=(80, 44, 20, 105))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(X(16))))
    # a framed paw-print picture on the wall, knocked crooked by the blast
    frame = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle(bx(742, 84, 906, 232), radius=X(8),
                         fill=(250, 246, 236), outline=(120, 84, 50),
                         width=X(10))
    fd.ellipse(bx(788, 148, 838, 190), fill=COAT_DK)          # main pad
    for tx, ty in ((772, 128), (800, 116), (830, 122), (852, 138)):
        fd.ellipse(bx(tx, ty, tx + 22, ty + 28), fill=COAT_DK)  # toes
    frame = frame.rotate(9, resample=Image.BICUBIC, center=(X(824), X(158)))
    img.alpha_composite(frame)


# ------------------------------------------------------------------- sofa
def paint_sofa(img):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(bx(78, 366, 946, 848), radius=X(44),
                        fill=SOFA, outline=INK, width=X(4))
    d.rounded_rectangle(bx(78, 366, 946, 548), radius=X(44), fill=SOFA_HI)
    d.rectangle(bx(78, 492, 946, 548), fill=SOFA_HI)
    d.line(bx(78, 548, 946, 548), fill=SOFA_DK, width=X(4))
    # the two back cushions that survived
    for x0, x1 in ((146, 448), (596, 880)):
        d.rounded_rectangle(bx(x0, 384, x1, 544), radius=X(28),
                            fill=SOFA, outline=INK, width=X(3))
        d.rounded_rectangle(bx(x0 + 16, 398, x1 - 16, 462), radius=X(20),
                            fill=SOFA_HI)
    # armrests
    for x0, x1 in ((48, 190), (834, 976)):
        d.rounded_rectangle(bx(x0, 446, x1, 788), radius=X(38),
                            fill=SOFA_HI, outline=INK, width=X(4))
        d.rounded_rectangle(bx(x0 + 18, 464, x1 - 18, 534), radius=X(26),
                            fill=SOFA)
    # the seat cushions that survived
    for x0, x1 in ((182, 448), (612, 842)):
        d.rounded_rectangle(bx(x0, 606, x1, 720), radius=X(24),
                            fill=SOFA_HI, outline=INK, width=X(3))
    for lx in (126, 854):
        d.rectangle(bx(lx, 842, lx + 44, 888), fill=SOFA_DEEP)


# ------------------------------------------------------------- the wreckage
def paint_wreckage(img):
    d = ImageDraw.Draw(img)
    # crater where the middle cushion used to be
    d.polygon(cloud_pts(520, 672, 224, 76, wob=0.09), fill=SOFA_DEEP)
    # the mound he is enthroned on
    for cx, cy, rx, ry in ((520, 616, 156, 64), (412, 642, 106, 50),
                           (628, 642, 106, 50), (336, 672, 84, 40),
                           (706, 672, 84, 40), (468, 584, 98, 46),
                           (578, 586, 94, 44), (520, 662, 132, 54),
                           (398, 696, 98, 42), (642, 696, 98, 42)):
        puff(d, cx, cy, rx, ry)
    # one torn flap, folded back on the left, lining and stitches showing
    flap = [(452, 630), (392, 574), (322, 556), (326, 606), (288, 640),
            (330, 660), (318, 702), (378, 710), (430, 692), (456, 664)]
    d.polygon([(X(a), X(b)) for a, b in flap], fill=SOFA,
              outline=INK, width=X(4))
    inner = [(a + (512 - a) * 0.22, b + 9) for a, b in flap]
    d.polygon([(X(a), X(b)) for a, b in inner], fill=LINING)
    # the other flap, hanging off the right edge of the crater
    flap2 = [(592, 630), (652, 580), (716, 566), (712, 612), (748, 642),
             (708, 664), (716, 704), (660, 712), (610, 694), (588, 664)]
    d.polygon([(X(a), X(b)) for a, b in flap2], fill=SOFA,
              outline=INK, width=X(4))
    inner2 = [(a + (512 - a) * 0.22, b + 9) for a, b in flap2]
    d.polygon([(X(a), X(b)) for a, b in inner2], fill=LINING)
    for sx, sy in ((414, 622), (380, 602), (348, 600), (340, 632),
                   (352, 668), (630, 622), (664, 602), (694, 602),
                   (700, 634), (688, 668)):
        d.line([X(sx - 8), X(sy), X(sx + 8), X(sy)], fill=INK, width=X(4))
    # fluff that landed on the survivors
    for cx, cy, rx, ry in ((262, 600, 52, 22), (770, 600, 52, 22),
                           (118, 446, 42, 19), (908, 446, 42, 19),
                           (296, 396, 38, 16), (742, 396, 38, 16)):
        puff(d, cx, cy, rx, ry)


# -------------------------------------------------------------------- dog
def paint_dog(img):
    d = ImageDraw.Draw(img)
    # tail on the left, mid-wag: a curved plume and two motion arcs,
    # because a sorry dog's tail does not wag
    d.arc(bx(238, 668, 452, 812), start=120, end=320, fill=COAT_DK,
          width=X(34))
    d.arc(bx(238, 668, 452, 812), start=120, end=320, fill=COAT,
          width=X(22))
    for r in (36, 62):
        d.arc(bx(238 - r, 668 - r // 2, 300, 760), start=250, end=330,
              fill=INK, width=X(4))
    # hind paws planted wide, a dog entirely at ease
    for x0, x1 in ((330, 462), (596, 728)):
        d.ellipse(bx(x0, 748, x1, 822), fill=COAT, outline=INK, width=X(3))
        for tx in (x0 + 40, x0 + 80):
            d.line([X(tx), X(766), X(tx), X(788)], fill=COAT_DK, width=X(3))
    # sitting body, chest out, angled a touch away from the viewer
    body = [(566, 548), (478, 584), (440, 664), (432, 798),
            (716, 798), (706, 660), (652, 580)]
    d.polygon([(X(a), X(b)) for a, b in body], fill=COAT)
    d.line([(X(a), X(b)) for a, b in body[:3]], fill=INK, width=X(4))
    d.line([(X(a), X(b)) for a, b in body[4:]], fill=INK, width=X(4))
    d.ellipse(bx(492, 606, 668, 810), fill=CREAM)   # cream chest
    # front legs crossed at the paws: the classic "nothing to see here"
    leg_l = [(500, 664), (540, 664), (566, 796), (522, 796)]
    leg_r = [(596, 664), (636, 664), (612, 796), (568, 796)]
    for leg in (leg_l, leg_r):
        d.polygon([(X(a), X(b)) for a, b in leg], fill=COAT,
                  outline=INK, width=X(3))
    d.ellipse(bx(508, 776, 588, 824), fill=COAT_HI, outline=INK, width=X(3))
    d.ellipse(bx(556, 776, 636, 824), fill=COAT, outline=INK, width=X(3))
    # teal collar and tag
    d.rounded_rectangle(bx(496, 592, 656, 628), radius=X(15),
                        fill=COLLAR, outline=INK, width=X(3))
    d.ellipse(bx(562, 618, 594, 650), fill=TAG, outline=INK, width=X(3))

    # ---- head, turned three-quarters away, nose up ----
    # far ear: a small droop behind the skull on the right
    ear_far = cloud_pts(726, 470, 44, 108, wob=0.10)
    d.polygon(ear_far, fill=COAT_DK)
    d.line(ear_far + [ear_far[0]], fill=INK, width=X(3))
    # skull
    d.ellipse(bx(428, 306, 742, 596), fill=COAT, outline=INK, width=X(4))
    d.ellipse(bx(462, 326, 690, 452), fill=COAT_HI)
    # near ear: one long curtain of ear on the left, mid-sway
    ear = cloud_pts(452, 486, 62, 142, wob=0.10)
    d.polygon(ear, fill=COAT_DK)
    d.line(ear + [ear[0]], fill=INK, width=X(3))
    d.ellipse(bx(424, 380, 486, 560), fill=COAT)   # ear sheen
    # muzzle swung to the right: he is addressing the far wall
    d.ellipse(bx(560, 470, 786, 606), fill=CREAM, outline=INK, width=X(3))
    # nose at the far end, polished, pointing away from the evidence
    d.rounded_rectangle(bx(700, 476, 782, 534), radius=X(24),
                        fill=NOSE, outline=INK, width=X(3))
    d.ellipse(bx(716, 486, 746, 502), fill=(156, 134, 120))
    # mouth: a small straight line of total indifference, tucked low
    mouth = [(596, 578), (640, 586), (692, 584), (724, 574)]
    d.line([(X(a), X(b)) for a, b in mouth], fill=INK, width=X(5))
    # eyes: both open, both looking anywhere else -- pupils hard right
    for ex, ew in ((566, 30), (668, 26)):
        d.ellipse(bx(ex - ew, 420, ex + ew, 462), fill=(255, 252, 244))
        d.ellipse(bx(ex + ew - 30, 424, ex + ew - 2, 452), fill=INK)
        d.ellipse(bx(ex + ew - 24, 428, ex + ew - 14, 438),
                  fill=(255, 255, 255))
        d.pieslice(bx(ex - ew - 2, 406, ex + ew + 2, 460), start=180,
                   end=360, fill=COAT)
        d.arc(bx(ex - ew - 2, 406, ex + ew + 2, 460), start=180, end=360,
              fill=INK, width=X(6))
    # brows up: who, him?
    for x0, x1 in ((516, 596), (624, 700)):
        d.arc(bx(x0, 362, x1, 414), start=200, end=340, fill=COAT_DK,
              width=X(7))


# --------------------------------------------------------- speech and fluff
def paint_statement(img):
    d = ImageDraw.Draw(img)
    # the official statement, in a balloon at top left, tail aimed at him:
    # tail first, balloon over its root, so the two read as one shape
    tail = [(404, 198), (452, 206), (528, 292)]
    d.polygon([(X(a), X(b)) for a, b in tail], fill=(255, 255, 253),
              outline=INK, width=X(5))
    d.rounded_rectangle(bx(56, 58, 486, 216), radius=X(58),
                        fill=(255, 255, 253), outline=INK, width=X(5))
    text = "I saw nothing."
    size = 64
    while size > 20:
        f = ImageFont.truetype(FONT, X(size))
        tb = d.textbbox((0, 0), text, font=f)
        if tb[2] - tb[0] <= X(486 - 56 - 56):
            break
        size -= 4
    f = ImageFont.truetype(FONT, X(size))
    tb = d.textbbox((0, 0), text, font=f)
    tx = X((56 + 486) / 2) - (tb[2] - tb[0]) // 2 - tb[0]
    ty = X((58 + 216) / 2) - (tb[3] - tb[1]) // 2 - tb[1]
    d.text((tx, ty), text, font=f, fill=INK)


def paint_foreground(img):
    d = ImageDraw.Draw(img)
    for cx, cy, rx, ry in ((300, 834, 118, 32), (520, 852, 148, 34),
                           (740, 834, 118, 32), (148, 870, 94, 24),
                           (884, 870, 94, 24)):
        puff(d, cx, cy, rx, ry)
    for cx, cy, rx, ry in ((452, 800, 60, 24), (640, 800, 60, 24),
                           (520, 694, 58, 22)):
        puff(d, cx, cy, rx, ry)
    puff(d, 566, 296, 54, 24)          # the fluff hat, again unnoticed
    puff(d, 742, 462, 26, 13)          # a blob riding the nose's far side
    for cx, cy, rx, ry in ((520, 660, 28, 13), (606, 706, 25, 12),
                           (548, 748, 27, 13)):
        puff(d, cx, cy, rx, ry)        # stuck to his chest
    for cx, cy, rx, ry in ((238, 268, 32, 17), (830, 300, 34, 18),
                           (168, 452, 26, 14), (872, 500, 27, 14),
                           (352, 176, 24, 13), (660, 150, 26, 14),
                           (110, 636, 24, 13), (922, 624, 24, 13)):
        puff(d, cx, cy, rx, ry)        # still drifting in the air


def shade_edges(img):
    mask = Image.new("L", (W, W), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([-X(170), -X(170), W + X(170), W + X(170)], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(X(110)))
    dark = Image.new("RGBA", (W, W), (56, 30, 12, 255))
    img.alpha_composite(Image.composite(
        Image.new("RGBA", (W, W), (0, 0, 0, 0)), dark,
        mask.point(lambda v: 255 - v // 3)))


def build():
    img = Image.new("RGBA", (W, W), WALL_HI + (255,))
    paint_room(img)
    paint_sofa(img)
    paint_wreckage(img)
    paint_dog(img)
    paint_foreground(img)
    paint_statement(img)
    shade_edges(img)
    return img.convert("RGB").resize((SIZE, SIZE), Image.LANCZOS)


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    build().save(out, format="PNG")
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))
