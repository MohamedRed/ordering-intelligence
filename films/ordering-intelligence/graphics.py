"""Letter timing and the moving studio light."""

from math import cos, pi, sin

import skia as sk

from art import shade
from ink import WHITE, color, font, paint
from motion import ease

TYPED = {
    107: ("One Margherita", [107, 108, 110, 111, 113, 114, 115, 116, 118, 120, 121, 122, 124, 125]),
    531: ("Discord", [531, 533, 535, 537, 539, 541, 543]),
    599: ("WhatsApp", [599, 601, 603, 605, 607, 609, 611, 613]),
    709: ("I’m in!", [709, 710, 712, 713, 714, 716, 718]),
    793: ("Extra basil", [793, 795, 797, 798, 799, 800, 802, 804, 806, 808, 810]),
    958: ("Extra basil", [958, 959, 961, 962, 963, 964, 965, 967, 969, 971, 972]),
    1270: ("Delivered.", [1270, 1272, 1274, 1275, 1277, 1278, 1279, 1281, 1284, 1286]),
}


def out(t, start, d=15):
    return 1 - (1 - ease(t, start, start + d)) ** 2


def words(c, t, start, x, y, size, text, col=WHITE, face="title", align=0, mode="rise", span=14):
    if t < start:
        return
    track = -0.046 * size
    ft = font(face, size)
    extra = 0.078 * size
    x -= (ft.measureText(text) + track * (len(text) - 1) + extra * text.count(" ")) * align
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
        x += w + track + (extra if ch == " " else 0)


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
