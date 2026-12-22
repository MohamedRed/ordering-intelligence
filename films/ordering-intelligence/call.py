"""Beat-synced kinetic opening and the text of Jo’s phone order."""

from math import pi, sin

from art import mark, shade
from components import BG, CREAM, txt
from graphics import light, words
from ink import INK, LIME, WHITE, box, color, dot, line
from motion import ease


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
        v = ease(t, start, start + 24)
        if v:
            txt(c, msg[: round(v * len(msg))], 28, 454 + 57 * i, 32, LIME if i in [0, 3] else WHITE)
    if t >= 206:
        box(c, 27, 691, 330, 74, 38, LIME)
        txt(c, "Jo   /   Pickup   /   #043", 192, 737, 23, INK, "title", 0.5)
    else:
        dot(c, 192, 733, 34, "FD492C")
        line(c, [(178, 735), (182, 729), (202, 729), (206, 735)], WHITE, 5)


def hook(c, t):
    c.clear(color(LIME))
    z = ease(t, 32, 45)
    c.save()
    c.translate(960, 540 - 1050 * z * z)
    wave(c, t, -380, -285, 760, 186, INK, 49)
    words(c, t, -3, 0, 200, 383, "Hungry?", INK, "heavy", 0.5, "roll", 11)
    c.restore()


def phone(c, t):
    from optics import handset

    light(c, t, 0)
    c.save()
    c.translate(-1140 * ease(t, 216, 234) ** 2, 0)
    words(c, t, 45, 119, 367, 87, "AI voice ordering", WHITE, "thin")
    for start, end, a, b in [
        (54, 107, "Jo calls", "Otto."),
        (107, 181, "One Margherita", "Pickup."),
        (181, 239, "Ready in", "12 min."),
    ]:
        if start <= t < end:
            c.save()
            c.translate(0, -135 * ease(t, end - 7, end))
            words(c, t, start, 115, 547, 123 if start == 107 else 164, a, LIME, span=8)
            words(c, t, start + 8, 111, 726, 172, b, INK, "title", 0, "roll", 10)
            c.restore()
    c.restore()
    handset(c, t)
