"""Message, group invitation and social ordering."""

from branding import logo
from graphics import out, words
from ink import INK, WHITE, box, dot, label
from motion import ease, fan_pose
from optics import handset
from people import portrait
from studio import CHERRY, OXIDE


def host(c, t):
    c.save()
    c.translate(-1150 * ease(t, 552, 574) ** 2, 0)
    portrait(c, 0, 198, 323, 68 * out(t, 516, 14))
    words(c, t, 516, 306, 359, 102, "Mia’s group order", OXIDE, "thin")
    words(c, t, 523, 120, 596, 125, "on", OXIDE, "thin")
    words(c, t, 531, 286, 596, 199, "Discord", CHERRY)
    c.restore()
    if t >= 576:
        c.save()
        c.translate(1200 * (ease(t, 632, 653) ** 2), 0)
        portrait(c, 1, 1020, 427, 68 * out(t, 577, 14))
        words(c, t, 577, 1131, 459, 100, "Invite Sam via", OXIDE, "thin")
        words(c, t, 599, 944, 682, 183, "WhatsApp", CHERRY)
        c.restore()
    handset(c, t)


def invitation(c, t):

    q = out(t, 659, 17)
    exit = ease(t, 724, 736)
    c.save()
    c.translate(0, -1020 * exit**2)
    c.save()
    c.translate(886, 474 + 516 * (1 - q) - 121 * ease(t, 687, 710))
    c.scale(0.69 + 0.31 * q, 0.69 + 0.31 * q)
    portrait(c, 0, -511, -100, 86)
    box(c, -392, -192, 1002, 384, 58, WHITE)
    label(c, "Mia", -327, -88, 56, CHERRY, "b", 0, -1)
    label(c, "Join my order at Otto?", -326, 8, 88, INK, "title", 0, -4)
    box(c, -328, 54, 859, 95, 48, OXIDE)
    if t < 693:
        label(c, "Join group order", 106, 122, 50, WHITE, "title", 0.5, -2)
    else:
        label(c, "Sam joined", 106, 122, 50, WHITE, "title", 0.5, -2)
    if 683 < t < 704:
        a = ease(t, 683, 704)
        dot(c, 364, 101, 12 + 116 * a, INK, 1 - a, 5)
    c.restore()
    if t >= 696:
        v = out(t, 696, 16)
        c.save()
        c.translate(1214 + 670 * (1 - v) ** 2, 728)
        box(c, -313, -118, 560, 236, 59, OXIDE)
        portrait(c, 1, 364, -23, 86)
        label(c, "Sam", -252, -28, 50, "FFBBA8", "b", 0, -1)
        words(c, t, 709, -255, 71, 99, "I’m in!", WHITE)
        c.restore()
    c.restore()


def channels(c, t):
    c.save()
    dy, zoom = fan_pose(t)
    for i, ui in enumerate(["snap", "telegram"]):
        z = out(t, 395 + i * 6, 31) * (1 - ease(t, 476 - i * 4, 500 - i * 4))
        if z > 0:
            side = i * 2 - 1
            handset(c, t, ui, side * 503 * z, dy - 14 * z, 0.89 * zoom, side * 7 * z)
    handset(c, t, dy=dy, zoom=zoom)
    a = 1 - ease(t, 468, 486)
    if a:
        c.save()
        c.translate(0, 269 * (1 - a) - 1180 * ease(t, 460, 480) ** 2)
        for i, name in enumerate(["Snapchat", "Discord", "Telegram"]):
            start = 407 + abs(i - 1) * 6
            x = 457 + i * 503
            logo(c, name.lower(), x, 860, 112 * out(t, start, 16))
            words(c, t, start + 4, x, 994, 54, name, OXIDE, "title", 0.5, "spread", 10)
        c.restore()
    c.restore()
