"""Voice, messaging and mobile channel views for the fictional Otto pizzeria."""

from math import cos, pi, sin

from art import disc, mark, photo, shade
from components import BG, CARD, CREAM, RED, SUB, action, txt
from ink import INK, LIME, WHITE, box, color, dot
from motion import ease


def wave(c, t, x, y, w, h, col):
    for i in range(43):
        u = i / 42
        z = 0.17 + 0.83 * sin(pi * u) ** 0.8
        a = 0.17 + 0.83 * abs(cos(18 * u + t * 0.143) * sin(14 * u - t * 0.09))
        v = 4 + h * z * a
        box(c, x + i * w / 43, y - v / 2, w * 0.63 / 43, v, w * 0.31 / 43, col)


def voice(c, t):
    shade(
        c, [(0, 68), (170, 825)], [color("3F130E"), color("A52710"), color(BG), color(BG)], [0, 0.29, 0.59, 1]
    )
    mark(c, 192, 110, 61, LIME)
    txt(c, "Otto Nice", 192, 190, 45, WHITE, "title", 0.5)
    txt(c, "AI answering", 192, 223, 17, CREAM, "m", 0.5)
    wave(c, t, 47, 324, 290, 121, LIME)
    for i, (line, start) in enumerate([("Two Margheritas.", 121), ("Extra basil", 143), ("on just one.", 183)]):
        a = ease(t, start, start + 13)
        if a:
            c.save()
            c.translate(0, 34 * (1 - a))
            txt(c, line[: round(len(line) * a)], 28, 497 + i * 46, 38, LIME if i == 1 else WHITE)
            c.restore()
    dot(c, 192, 729, 37, RED)
    c.save()
    c.translate(192, 729)
    c.rotate(135)
    import skia as sk

    from ink import paint

    c.drawArc(sk.Rect.MakeXYWH(-20, -20, 40, 40), 10, 74, False, paint(WHITE, 1, 7))
    for x, y in [(20, 4), (3, 20)]:
        box(c, x - 6, y - 6, 12, 12, 4, WHITE)
    c.restore()


def app(c, t):
    box(c, 0, 0, 384, 429, 0, "FF4B2A")
    txt(c, "Otto Nice", 26, 100, 26, INK)
    txt(c, "Delivery", 355, 96, 15, INK, "m", 1)
    disc(c, 192, 265, 283, -23)
    txt(c, "Margherita", 24, 498, 48)
    txt(c, "€12", 355, 496, 28, LIME, "title", 1)
    txt(c, "San Marzano, mozzarella, basil", 25, 535, 18, SUB, "m")
    txt(c, "Extra basil", 25, 629, 21)
    box(c, 299, 604, 59, 33, 17, LIME)
    dot(c, 340, 620.5, 13, INK)
    action(c, "Add to order")


def sms(c, t):
    mark(c, 192, 99, 48, LIME)
    txt(c, "Otto Nice", 192, 164, 25, WHITE, "title", 0.5)
    txt(c, "Messages", 192, 189, 15, SUB, "m", 0.5)
    box(c, 78, 255, 284, 66, 31, "3355EE")
    txt(c, "One Margherita, please.", 220, 296, 21, WHITE, "title", 0.5)
    box(c, 22, 344, 286, 281, 28, CARD)
    photo(c, "oven", 32, 354, 266, 152, 0.5, 20)
    txt(c, "Margherita", 43, 549, 28)
    txt(c, "€12", 284, 548, 24, LIME, "title", 1)
    txt(c, "Pickup or delivery?", 43, 596, 21)
    action(c, "Pickup")


def call(c, t):
    voice(c, 224)


def menu(c, t):
    photo(c, "oven", 0, 0, 384, 256)
    shade(c, [(0, 112), (0, 255)], [color(BG, 0.08), color(BG), color(BG)], [0, 0.99, 1])
    txt(c, "Otto", 20, 241, 75)
    txt(c, "Nice", 354, 239, 24, WHITE, "title", 1)
    txt(c, "Tonight’s menu", 24, 314, 34)
    for i, (name, cost) in enumerate([("Margherita", "€12"), ("Classica", "€10"), ("Basil pesto", "€14")]):
        y = 385 + 112 * i
        photo(c, ["oven", "pizza", "basil"][i], 25, y - 39, 81, 81, 0.5, 18)
        txt(c, name, 121, y - 1, 23)
        txt(c, "Available", 121, y + 25, 15, LIME, "m")
        txt(c, cost, 354, y + 6, 21, WHITE, "title", 1)
    action(c, "Published" if t >= 618 else "Publish menu", t >= 618)
