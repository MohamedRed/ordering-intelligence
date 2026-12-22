"""Message, group invitation and social ordering."""

import skia as sk

from branding import logo
from graphics import out, words
from horizon import blurred, contact
from ink import INK, WHITE, box, color, dot, label
from motion import ease, fan_pose
from optics import handset
from people import portrait
from studio import CHERRY, OXIDE, PAPER


def together(c, t):
    y = ease(t, 501, 518)
    c.save()
    c.translate(0, -825 * y * y)
    words(c, t, 473, 959, 246, 147, "Ordering", PAPER, "thin", 0.5, "spread", 11)
    words(c, t, 479, 940, 603, 426, "together?", WHITE, "title", 0.5, "rise", 12)
    c.restore()


def host(c, t):
    if t < 518:
        together(c, t)
    if t < 529:
        contact(c, 960, 1026, 930 - 520 * ease(t, 491, 530), 0.39 * ease(t, 480, 491) * (1 - ease(t, 502, 529)))
    if 514 <= t < 577:
        a = ease(t, 551, 574)
        c.save()
        c.translate(-851 * a * a, 0)
        portrait(c, 0, 174, 164, 64 * out(t, 514, 13))
        words(c, t, 516, 98, 358, 138, "Mia’s", WHITE, "thin")
        words(c, t, 520, 95, 481, 116, "group order", PAPER, "title", 0, "spread", 10)
        c.restore()
        c.save()
        c.translate(930 * a * a, 0)
        words(c, t, 523, 1795, 741, 106, "on", OXIDE, "thin", 1)
        words(c, t, 531, 1802, 925, 194, "Discord", OXIDE, "title", 1)
        c.restore()
    if t >= 576:
        c.save()
        c.translate(1200 * ease(t, 629, 655) ** 2, 0)
        portrait(c, 1, 1036, 330, 79 * out(t, 577, 12))
        words(c, t, 577, 923, 562, 139, "Invite Sam via", OXIDE, "thin")
        words(c, t, 599, 913, 765, 201, "WhatsApp", CHERRY)
        c.restore()
    blurred(c, lambda layer: handset(layer, t), ease(t, 648, 672))


def invitation(c, t):

    focus = ease(t, 648, 672) * (1 - ease(t, 721, 735))
    blurred(c, lambda layer: handset(layer, t), focus)
    c.drawPaint(sk.Paint(Color=color("170918", focus * 0.27)))
    q = out(t, 659, 17)
    exit = ease(t, 724, 736)
    c.save()
    c.translate(0, -1240 * exit**2)
    c.translate(-34 * ease(t, 670, 722), 0)
    c.save()
    c.translate(886, 474 + 516 * (1 - q) - 121 * ease(t, 687, 710))
    c.scale(0.69 + 0.31 * q, 0.69 + 0.31 * q)
    portrait(c, 0, -511, -100, 86)
    halo = sk.Paint(Color=color("FF8B47", 0.55 * (1 - ease(t, 670, 688))))
    halo.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, 50))
    c.drawRoundRect(sk.Rect.MakeXYWH(-401, -201, 1020, 402), 62, 62, halo)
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
        box(c, -313, -118, 560, 236, 59, "C7261C")
        portrait(c, 1, 364, -23, 86)
        label(c, "Sam", -252, -28, 50, "FFBBA8", "b", 0, -1)
        words(c, t, 709, -255, 71, 99, "I’m in!", WHITE)
        c.restore()
    c.restore()


def channels(c, t):
    c.save()
    if t >= 473:
        together(c, t)
    dy, zoom = fan_pose(t)
    # Unfold the two side handsets from behind the active storefront.
    settle = ease(t, 395, 421) * (1 - ease(t, 456, 472))
    if settle:
        for x in (457, 960, 1463):
            contact(c, x, 794 if x == 960 else 755, 244, 0.2 * settle)
    for i, ui in enumerate(["snap", "telegram"]):
        z = out(t, 396 + i * 7, 31) * (1 - ease(t, 453 - i * 4, 474 - i * 4))
        if z > 0:
            side = i * 2 - 1
            handset(
                c,
                t,
                ui,
                side * 503 * z,
                dy - 14 * z + 155 * (1 - z),
                (0.59 + 0.30 * z) * zoom,
                side * (28 - 21 * z),
            )
    handset(c, t, dy=dy, zoom=zoom)
    a = 1 - ease(t, 452, 465)
    if a:
        c.save()
        c.translate(0, 341 * (1 - a))
        for i, name in enumerate(["Snapchat", "Discord", "Telegram"]):
            start = 407 + abs(i - 1) * 6
            x = 457 + i * 503
            logo(c, name.lower(), x, 860, 112 * out(t, start, 16))
            words(c, t, start + 4, x, 994, 54, name, OXIDE, "title", 0.5, "spread", 10)
        c.restore()
    c.restore()
