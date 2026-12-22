"""Follow the entry channel of each guest across the shared order."""

from art import avatar
from branding import logo
from ink import WHITE, box

GUESTS = (("Mia", "discord", "Classic"), ("Sam", "whatsapp", "Extra basil"))


def portrait(c, i, x, y, r):
    if r < 0.5:
        return
    avatar(c, i, x, y, r)
    d = r * 0.97
    u, v = x + 0.72 * r, y + 0.67 * r
    box(c, u - d * 0.55, v - d * 0.55, 1.1 * d, 1.1 * d, d * 0.29, WHITE)
    logo(c, GUESTS[i][1], u, v, d)


def pair(c, x, y, r):
    for i in range(2):
        portrait(c, i, x + i * 2.85 * r, y, r)
