"""Restaurant and courier surfaces. All people, places and transactions are illustrative."""

from functools import lru_cache

import numpy as np
import skia as sk

from art import mark, photo, shade
from branding import logo
from components import BG, CARD, CREAM, RED, SUB, action, head, txt
from ink import INK, LIME, WHITE, box, color, dot, line, paint
from motion import ease
from people import GUESTS, pair


def queue(c, t):
    head(c, "Otto Nice", "In the kitchen")
    txt(c, "3 open orders", 26, 213, 17, SUB, "m")
    a = ease(t, 854, 867)
    box(c, 19, 248, 346, 271, 28, CREAM)
    txt(c, "#042", 38, 312, 43, INK)
    txt(c, "Group", 340, 306, 19, INK, "m", 1)
    txt(c, "1   Margherita", 39, 367, 23, INK)
    txt(c, "1   Margherita", 39, 406, 23, INK)
    for i, (name, channel, note) in enumerate(GUESTS):
        y = 367 + 39 * i
        logo(c, channel, 270, y - 7, 26)
        txt(c, name, 340, y, 18, INK, "m", 1)
    box(c, 64, 416, 142, 36, 18, RED)
    txt(c, "Extra basil", 135, 440, 19, WHITE, "b", 0.5)
    txt(c, "Delivery", 40, 492, 17, INK, "m")
    txt(c, "€27   Paid", 339, 492, 17, INK, "m", 1)
    for i, (source, method) in enumerate([("Jo • AI call", "Pickup"), ("App", "Delivery")]):
        y = 538 + 79 * i
        box(c, 20, y, 344, 68, 21, CARD)
        txt(c, f"#{43 + i:03d}", 36, y + 43, 24)
        txt(c, source, 138, y + 41, 18, SUB, "m")
        txt(c, method, 340, y + 41, 18, WHITE, "m", 1)
    action(c, "In progress" if a > 0.4 else "Start order", a > 0.4)


def dispatch(c, t):
    delivery = t >= 1079
    head(c, "Otto Nice", "Dispatch" if delivery else "Ready now")
    photo(c, "ride" if delivery else "basil", 22, 217, 340, 219, 0.65, 26)
    txt(c, "#042" if delivery else "#043", 26, 518, 59)
    txt(c, "Delivery" if delivery else "Pickup", 355, 512, 22, LIME, "m", 1)
    txt(c, "Luca   /   Scooter" if delivery else "Jo   /   Counter", 26, 581, 27)
    txt(c, "2 Margheritas" if delivery else "1 Margherita", 26, 622, 20, SUB, "m")
    if delivery:
        pair(c, 274, 597, 24)
        txt(c, "One with extra basil", 26, 657, 18, SUB, "m")
    done = t >= 1117
    action(c, ("Driver assigned" if done else "Assign driver") if delivery else "Notify Jo", done)


@lru_cache(None)
def streets():
    rng = np.random.default_rng(71)
    s = sk.Surface(1536, 2120)
    c = s.getCanvas()
    c.scale(4, 4)
    c.clear(color("38403D"))
    c.save()
    c.rotate(-23, 192, 271)
    for y in range(-200, 780, 27):
        x = -150
        while x < 600:
            w = int(rng.integers(12, 38))
            box(c, x + 1, y + 1, w - 2, 25, 2, rng.choice(["242829", "262B2C", "282D2F", "1C4734"]), 0.95)
            x += w
    for y in range(-80, 570, 108):
        line(c, [(-210, y), (690, y)], "505451", 4)
    c.restore()
    sea = sk.Path()
    sea.moveTo(-25, 338)
    sea.cubicTo(150, 352, 188, 506, 408, 444)
    sea.lineTo(414, 565)
    sea.lineTo(-25, 565)
    sea.close()
    c.drawPath(sea, paint("164556"))
    c.drawPath(sea, paint("829184", 0.72, 4))
    for x, y, r in [(40, 123, 56), (310, 359, 73)]:
        dot(c, x, y, r, "135337", 0.64)
    txt(c, "Nice", 182, 158, 32, "A1ABAC", "title", 0.5)
    txt(c, "Le Port", 306, 391, 16, "A1ABAC", "m")
    txt(c, "Libération", 55, 217, 14, "A1ABAC", "m")
    return s.makeImageSnapshot()


def tracking(c, t):
    c.save()
    c.scale(0.25, 0.25)
    c.drawImage(streets(), 0, 0)
    c.restore()
    shade(c, [(0, 0), (0, 107)], [color(BG, 0.94), color(BG, 0)], [0, 1])
    pts = [(50, 311), (104, 288), (115, 313), (221, 268), (210, 243), (304, 203), (327, 250)]
    guide = sk.Path()
    guide.addPoly(pts, False)
    m = sk.PathMeasure(guide, False)
    z = ease(t, 1202, 1265)
    c.drawPath(guide, paint(WHITE, 0.53, 5))
    drawn = sk.Path()
    m.getSegment(0, m.getLength() * z, drawn, True)
    c.drawPath(drawn, paint(LIME, 1, 6))
    dot(c, 50, 311, 17, LIME)
    mark(c, 50, 311, 25, INK)
    dot(c, 327, 250, 10, WHITE)
    p, _ = m.getPosTan(m.getLength() * z)
    dot(c, *p, 26, LIME, 0.19)
    dot(c, *p, 11, LIME)
    dot(c, *p, 6, INK)
    box(c, 12, 460, 360, 351, 32, BG)
    txt(c, "Otto Nice    /    #042", 31, 515, 19, LIME, "m")
    pair(c, 284, 509, 23)
    txt(c, "Delivered" if z == 1 else "On the way", 28, 587, 48)
    txt(c, "19:42" if z == 1 else "Arriving at 19:42", 31, 632, 22, SUB)
    txt(c, "2 Margheritas   /   €27", 31, 677, 18, WHITE, "m")
    action(c, "View receipt" if z == 1 else "Message Luca", z == 1)
