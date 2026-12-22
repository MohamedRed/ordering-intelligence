"""Components shared between guest and restaurant screens."""

from ink import INK, LIME, WHITE, box, label


def txt(c, s, x, y, sz, cl=WHITE, f="title", align=0):
    return label(c, s, x, y, sz, cl, f, align, -sz * (0.05 if sz > 20 else 0.018))


BG = "151515"
CREAM = "FFF5E6"
RED = "FF452D"
SUB = "B8B8B3"
CARD = "272725"


def action(c, text, active=False):
    box(c, 22, 719, 340, 66, 34, WHITE if active else LIME)
    txt(c, text, 192, 759, 21, INK, "title", 0.5)


def head(c, name, title):
    from art import mark

    mark(c, 40, 86, 35, LIME)
    txt(c, name, 69, 92, 17, WHITE, "m")
    txt(c, title, 23, 176, 48)
