"""Letter timing and the moving studio light."""

from math import cos, pi, sin

import skia as sk

from art import shade
from ink import INK, WHITE, color, font, paint
from motion import ease

TYPED = {
    141: ("Discord", [141, 143, 145, 147, 149, 151, 153]),
    209: ("WhatsApp", [209, 211, 213, 215, 217, 219, 221, 223]),
    319: ("I’m in!", [319, 320, 322, 323, 324, 326, 328]),
    624: ("Extra basil", [624, 626, 628, 629, 630, 631, 633, 635, 637, 639, 641]),
    821: ("Extra basil", [821, 822, 824, 826, 828, 829, 830, 832, 835, 837, 839]),
    1321: ("Delivered.", [1321, 1323, 1325, 1326, 1328, 1329, 1330, 1332, 1335, 1337]),
}


def out(t, start, d=15):
    return 1 - (1 - ease(t, start, start + d)) ** 2


def words(c, t, start, x, y, size, text, col=WHITE, face="title", align=0, mode="rise", span=14):
    if t < start:
        return
    track = -0.046 * size
    ft = font(face, size)
    x -= (ft.measureText(text) + track * (len(text) - 1)) * align
    if start in TYPED:
        assert text == TYPED[start][0] and len(text) == len(TYPED[start][1])
    for i, ch in enumerate(text):
        w = ft.measureText(ch)
        ratio = i / max(1, len(text) - 1)
        delay = ratio * span * 0.67
        a = out(t, start + delay, span)
        dx, dy = 0, size * 0.48 * (1 - a)
        if start in TYPED:
            a = out(t, TYPED[start][1][i] - 1, 4)
            dy = 0
        elif mode == "spread":
            dx = (ratio - 0.5) * size * 1.9 * (1 - a)
            dy = 0
        elif mode == "roll":
            dy -= size * 0.2 * sin(pi * a)
        if a and ch != " ":
            c.save()
            c.translate(x + dx, y + dy)
            if mode == "roll":
                c.rotate(-24 * (1 - a), w / 2, -0.3 * size)
            c.drawString(ch, 0, 0, ft, paint(col, min(1, a * 1.9)))
            c.restore()
        x += w + track


def centred(c, t, start, text, s, col=INK, y=625, mode="spread", span=12):
    words(c, t, start, 960, y, s, text, col, "title", 0.5, mode, span)


def light(c, t, style):
    palettes = [
        ["2E0707", "92150B", "F94923", "FFAC67", "FFF4C5"],
        ["17160F", "39361B", "A7A724", "EDFF36", "FFFFDE"],
        ["FFAB7B", "FFD29C", "FFE0BA", "FFF0D9", "FFFCF2"],
        ["0C0A1C", "1D1B46", "4843AE", "8983F9", "D9E5FF"],
        ["15130F", "181513", "29211B", "9E3618", "FA6424"],
    ]
    drift = 183 * sin(t * 0.04)
    shade(
        c,
        [(900 - drift, 0), (940 + drift, 1080)],
        [color(v) for v in palettes[style]],
        [0, 0.30, 0.57, 0.85, 1],
    )
    p = sk.GradientShader.MakeRadial(
        (930 + 621 * cos(t * 0.037), 680 + drift), 970, [color("FFF4DB", 0.18), color(WHITE, 0)]
    )
    c.drawPaint(sk.Paint(Shader=p))
