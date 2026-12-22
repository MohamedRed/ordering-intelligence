"""Beat-synced kinetic opening and the text of Jo’s phone order."""

from math import pi, sin

from art import mark, shade
from components import BG, CREAM, txt
from graphics import words
from ink import INK, LIME, WHITE, box, color, dot, line
from motion import ease
from studio import PAPER


def wave(c, t, x, y, w, h, col, n=49):
    pulse = (1 + sin(2 * pi * t / 15 + pi / 2)) / 2
    for i in range(n):
        u = i / (n - 1)
        peak = (0.31 + 0.48 * pulse + 0.19 * sin(9 * u + t * 0.2)) * abs(
            sin(16 * u + t * 0.16) * sin(5 * u - t * 0.11)
        )
        v = w / n * 0.55 + h * sin(pi * u) * peak
        box(c, x + i * w / n, y - v / 2, w * 0.55 / n, v, w * 0.27 / n, col)


def voice(c, t):
    shade(
        c, [(0, 50), (190, 760)], [color("401317"), color("AE2F1F"), color(BG), color(BG)], [0, 0.32, 0.65, 1]
    )
    mark(c, 192, 110, 65, LIME)
    txt(c, "Otto Nice", 192, 194, 44, WHITE, "title", 0.5)
    txt(c, "Jo   /   Phone order", 192, 228, 17, CREAM, "m", 0.5)
    wave(c, t, 40, 320, 304, 121, LIME)
    for i, (msg, start) in enumerate(
        [
            ("What can I get you?", 66),
            ("One Margherita", 108),
            ("for pickup, please.", 143),
            ("Ready in 12 min.", 182),
        ]
    ):
        v = ease(t, start, start + (16 if i == 3 else 24))
        if v:
            txt(c, msg[: round(v * len(msg))], 28, 454 + 57 * i, 32, LIME if i in [0, 3] else WHITE)
    if t >= 198:
        box(c, 27, 691, 330, 74, 38, LIME)
        txt(c, "Jo   /   Pickup   /   #043", 192, 737, 23, INK, "title", 0.5)
    else:
        dot(c, 192, 733, 34, "FD492C")
        line(c, [(178, 735), (182, 729), (202, 729), (206, 735)], WHITE, 5)


def phone(c, t):
    from optics import handset

    if t < 111:
        c.save()
        c.translate(-850 * ease(t, 88, 108) ** 2, 0)
        words(c, t, 59, 116, 329, 141, "Jo calls", WHITE, "title", span=14)
        c.restore()
        c.save()
        c.translate(900 * ease(t, 86, 103) ** 2, 0)
        words(c, t, 70, 1796, 836, 203, "Otto.", WHITE, "title", 1, "rise", 11)
        c.restore()
    if t >= 102:
        c.save()
        c.translate(-1200 * ease(t, 198, 220) ** 2, 0)
        words(c, t, 102, 130, 362, 88, "AI voice ordering", PAPER, "thin", span=9)
        if t < 178:
            c.save()
            c.translate(0, -970 * ease(t, 162, 178) ** 2)
            words(c, t, 107, 122, 529, 126, "One Margherita", WHITE)
            words(c, t, 123, 119, 696, 179, "Pickup.", WHITE, "title", span=11)
            c.restore()
        else:
            words(c, t, 178, 123, 503, 139, "Ready in", WHITE, "thin", span=8)
            words(c, t, 181, 112, 696, 237, "12 min.", WHITE, "title", span=9)
        c.restore()
    handset(c, t)
