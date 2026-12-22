"""Animated handoffs overlap the end of one action and the start of the next."""

import skia as sk

from call import wave
from components import CREAM
from graphics import out, words
from ink import INK, LIME, WHITE, box, dot, paint
from motion import ease
from people import portrait


def mix(a, b, k):
    return a + (b - a) * k


def phone(c, t):
    # A tap on the menu's publish control expands into an audio waveform.
    a = ease(t, 165, 180)
    x, y = mix(510, 960, a), mix(860, 540, a)
    w, h = mix(48, 2130, a), mix(48, 1290, a)
    c.translate(0, -1210 * ease(t, 207, 224) ** 2)
    box(c, x - w / 2, y - h / 2, w, h, h * 0.46 * (1 - a), LIME)
    if t >= 174:
        k = out(t, 174, 13)
        wave(c, t, 960 - 443 * k, 304, 886 * k, 210, INK, 55)
        words(c, t, 176, 960, 711, 223, "Order by phone.", INK, "title", 0.5, "roll", 11)


def chat(c, t):
    # The shape of a chat bubble becomes the stage for the three channels.
    a = ease(t, 376, 390)
    b = ease(t, 416, 434)
    x = mix(1320, 960, a)
    y = mix(736, 540, a) - 1300 * b * b
    w, h = 1940 * a, 1100 * a
    r = min(h / 2, 128 * (1 - ease(t, 383, 390)))
    box(c, x - w / 2, y - h / 2, w, h, r, "142B24")
    if t > 381:
        c.translate(0, -1300 * b * b)
        q = out(t, 381, 14)
        c.translate(960, 540)
        c.scale(q, q)
        box(c, -709, -182, 1418, 364, 159, "C6F9C1")
        tail = sk.Path()
        tail.moveTo(-610, 87)
        tail.quadTo(-604, 161, -685, 219)
        tail.quadTo(-558, 215, -486, 151)
        tail.close()
        c.drawPath(tail, paint("C6F9C1"))
        words(c, t, 385, 0, 74, 219, "Or in chat.", INK, "title", 0.5, "spread", 10)


def together(c, t):
    # The two faces meet above the question and carry through into Discord.
    q = ease(t, 495, 510)
    leave = ease(t, 535, 553)
    c.translate(0, -1190 * leave * leave)
    box(c, 0, 1080 * (1 - q), 1920, 1130, 0, "E2E6FF")
    if t < 501:
        return
    k = out(t, 501, 18)
    for i in (0, 1):
        d = 1 if i else -1
        x = 960 + d * (144 + 950 * (1 - k) ** 2)
        portrait(c, i, x, 325 + 62 * (1 - k), 119 * k)
    words(c, t, 505, 960, 742, 170, "Ordering together?", "252073", "title", 0.5, "roll", 12)


def ticket(c, t):
    # Two payments converge on one printed ticket. Its edge reveals the kitchen.
    a = ease(t, 944, 960)
    b = ease(t, 986, 1000)
    c.translate(0, -1220 * b * b)
    y = mix(1296, -40, a)
    box(c, -8, y, 1936, 1270, 0, "281B15")
    if t < 948:
        return
    k = out(t, 948, 14)
    c.translate(960, 540 + 680 * (1 - k))
    c.rotate(-3 * (1 - k))
    w = 1410
    box(c, -w / 2, -454, w, 905, 7, CREAM)
    for side in [-1, 1]:
        for i in range(30):
            dot(c, -w / 2 + (i + 0.5) * w / 30, side * 454, 14, "281B15")
    words(c, t, 950, 0, -148, 144, "One", INK, "thin", 0.5, "spread", 9)
    words(c, t, 953, 0, 65, 226, "kitchen", INK, "title", 0.5, "roll", 9)
    words(c, t, 957, 0, 297, 242, "ticket.", "AC1E0E", "heavy", 0.5, "roll", 8)


def routes(c, t):
    a = ease(t, 1050, 1065)
    b = ease(t, 1109, 1124)
    # Two opposing panels open on the pickup and courier shots.
    for i, (text, back, front) in enumerate([("Pickup", CREAM, "241F61"), ("delivery?", "241F61", WHITE)]):
        d = 1 if i else -1
        c.save()
        c.translate(960 + d * (480 + 985 * (1 - a + b * b)), 0)
        box(c, -481, -4, 962, 1090, 0, back)
        words(c, t, 1058 + 9 * i, 0, 600, 166 if i else 198, text, front, "title", 0.5, "roll", 10)
        c.restore()
    k = out(t, 1062, 10) * (1 - ease(t, 1105, 1115))
    if k > 0:
        dot(c, 960, 540, 103 * k, LIME)
        c.translate(960, 540)
        c.scale(k, k)
        words(c, t, 1063, 0, 27, 93, "or", INK, "title", 0.5, "spread", 6)


BRIDGES = [(165, 224, phone), (376, 434, chat), (495, 553, together), (944, 1000, ticket), (1050, 1124, routes)]


def overlay(c, t):
    for first, last, paint_frame in BRIDGES:
        if first <= t < last:
            c.save()
            paint_frame(c, t)
            c.restore()
