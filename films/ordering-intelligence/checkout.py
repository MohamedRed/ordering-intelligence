"""The two diners have individual payment screens linked to the same ticket."""

import skia as sk

from art import photo, shade
from components import BG, CREAM, SUB, txt
from ink import INK, WHITE, box, color, dot, label, line, paint
from motion import ease
from people import GUESTS, portrait

MINT = "89F3B2"
PAY = (882, 894)


def confirm(c, x, y, r, a):
    dot(c, x, y, r, MINT)
    u = ease(a, 0.12, 0.53)
    v = ease(a, 0.5, 0.90)
    if u:
        line(
            c,
            [
                (x - 0.43 * r, y),
                (x + (-0.43 + 0.30 * u) * r, y + 0.29 * r * u),
                (x + (-0.13 + 0.57 * v) * r, y + (0.29 - 0.62 * v) * r),
            ],
            INK,
            r * 0.14,
        )


def button(c, t, when):
    tap = ease(t, when - 9, when - 5)
    sent = ease(t, when - 4, when + 1)
    w = 336 - 271 * tap
    box(c, 192 - w / 2, 698, w, 65, 32.5, CREAM, 1 - sent)
    label(c, "Pay my share", 192, 739, 24, INK, "b", 0.5, -0.9, 1 - ease(t, when - 10, when - 7))
    if 0 < tap and sent < 1:
        c.drawArc(
            sk.Rect.MakeXYWH(174, 713, 36, 36), 45 * (t - when), 244, False, paint(INK, tap * (1 - sent), 4)
        )


def share(c, i, t):
    name, _, note = GUESTS[i]
    when = PAY[i]
    done = ease(t, when - 3, when + 4)
    c.clear(color(BG))
    photo(c, "oven" if not i else "basil", 0, 0, 384, 252)
    shade(c, [(0, 0), (0, 256)], [color("100908", 0.65), color(BG, 0.11), color(BG)], [0, 0.45, 1])
    portrait(c, i, 192, 201, 61)
    label(c, name, 192, 328, 50, WHITE, "display_title", 0.5, -2)
    label(c, "€13.50", 192, 433, 99, WHITE, "display_title", 0.5, -4)
    txt(c, "Margherita", 25, 524, 26)
    txt(c, "€12", 358, 524, 25, WHITE, "title", 1)
    txt(c, note, 26, 557, 19, CREAM, "m")
    txt(c, "Shared delivery", 25, 619, 21, SUB, "m")
    txt(c, "€1.50", 358, 619, 22, WHITE, "m", 1)
    button(c, t, when)
    if done:
        u = ease(t, when - 2, when + 5)
        c.save()
        c.clipRect(sk.Rect.MakeLTRB(0, 468, 384, 794), True)
        box(c, 0, 794 - 326 * done, 384, 333, 0, BG)
        confirm(c, 192, 581 + 150 * (1 - u), 71 * done, u)
        label(c, "Paid", 192, 736, 65, MINT, "display_title", 0.5, -2, ease(u, 0.68, 1))
        c.restore()


def mia(c, t):
    share(c, 0, t)


def sam(c, t):
    share(c, 1, t)
