"""Continuing the sentence across cuts on the same stage as the product."""

from graphics import out, words
from ink import WHITE
from motion import ease
from people import portrait
from studio import CHERRY, OXIDE, PAPER


def phone(c, t):
    # The phrase folds into two baselines around the incoming phone.
    a = ease(t, 193, 207)
    c.save()
    c.translate(0, -620 * ease(t, 214, 227) ** 2)
    words(c, t, 173, 960 - 578 * a, 354 - 70 * a, 145 - 38 * a, "Order by", OXIDE, "thin", 0.5, "spread", 12)
    c.restore()
    c.save()
    c.translate(0, 675 * ease(t, 211, 224) ** 2)
    words(
        c,
        t,
        179,
        960 + 663 * a,
        578 + 82 * a - 64 * (4 * a * (1 - a)),
        294 - 162 * a,
        "phone.",
        CHERRY,
        "title",
        0.5,
        "rise",
        10,
    )
    c.restore()


def chat(c, t):
    a = ease(t, 406, 429)
    c.save()
    c.translate(-1290 * a * a, 0)
    words(c, t, 384, 939, 604, 184, "Or in", OXIDE, "thin", 1, "spread", 10)
    c.restore()
    c.save()
    c.translate(1302 * a * a, 0)
    words(c, t, 389, 981, 604, 184, "chat.", CHERRY, "title", 0, "rise", 9)
    c.restore()


def together(c, t):
    a = ease(t, 529, 550)
    c.save()
    c.translate(0, -1100 * a * a)
    words(c, t, 503, 927, 495, 154, "Ordering", OXIDE, "thin", 1, "spread", 12)
    words(c, t, 509, 805, 681, 219, "together?", CHERRY, "title", 0, "rise", 12)
    for i in (0, 1):
        k = out(t, 505 + 4 * i, 12)
        portrait(c, i, 1036 + i * 168, 439 + 80 * (1 - k), 63 * k)
    c.restore()


def ticket(c, t):
    c.save()
    c.translate(-1420 * ease(t, 982, 1000) ** 2, 0)
    words(c, t, 949, 947, 402, 151, "One", PAPER, "thin", 0.5, "spread", 10)
    words(c, t, 953, 958, 616, 277, "kitchen", WHITE, "title", 0.5, "rise", 11)
    words(c, t, 957, 1011, 795, 193, "ticket.", PAPER, "thin", 0, "rise", 10)
    c.restore()


def routes(c, t):
    a = ease(t, 1096, 1121)
    c.save()
    c.translate(-1290 * a * a, 0)
    words(c, t, 1058, 902, 490, 214, "Pickup", CHERRY, "title", 1, "rise", 12)
    c.restore()
    c.save()
    c.translate(1240 * a * a, 0)
    words(c, t, 1063, 759, 690, 139, "or", OXIDE, "thin", 0, "spread", 9)
    words(c, t, 1067, 916, 690, 214, "delivery?", OXIDE, "title", 0, "rise", 10)
    c.restore()


BRIDGES = [(173, 227, phone), (384, 429, chat), (503, 550, together), (949, 1000, ticket), (1058, 1121, routes)]


def overlay(c, t):
    for first, last, fn in BRIDGES:
        if first <= t < last:
            fn(c, t)
