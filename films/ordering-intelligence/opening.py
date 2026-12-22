"""Message, group invitation and social ordering."""

from art import avatar, shade
from branding import logo
from graphics import light, out, words
from ink import INK, LIME, WHITE, box, color, dot, label
from motion import ease, fan_pose
from optics import handset


def host(c, t):
    light(c, t, 3)
    c.save()
    c.translate(0, -1060 * ease(t, 561, 583) ** 2)
    logo(c, "discord", 196, 257, 145 * out(t, 511, 13))
    words(c, t, 512, 121, 441, 117, "Group order", WHITE, "thin")
    words(c, t, 520, 122, 614, 110, "on", WHITE, "thin")
    words(c, t, 531, 282, 614, 162, "Discord", LIME)
    c.restore()
    if t >= 576:
        c.save()
        c.translate(-1150 * ease(t, 632, 652) ** 2, 0)
        logo(c, "whatsapp", 194, 247, 145 * out(t, 576, 13))
        words(c, t, 577, 121, 433, 134, "Invite via", WHITE, "thin")
        words(c, t, 599, 114, 622, 171, "WhatsApp", LIME)
        c.restore()
    handset(c, t)


def invitation(c, t):
    c.clear(color("0B3028"))
    q = out(t, 659, 17)
    exit = ease(t, 720, 736)
    c.save()
    c.translate(0, -1020 * exit**2)
    c.save()
    c.translate(886, 474 + 516 * (1 - q) - 121 * ease(t, 687, 710))
    c.scale(0.69 + 0.31 * q, 0.69 + 0.31 * q)
    avatar(c, 0, -511, -100, 86)
    logo(c, "whatsapp", -450, -33, 66)
    box(c, -392, -192, 1002, 384, 85, WHITE)
    label(c, "Mia", -327, -88, 56, "136749", "b", 0, -1)
    label(c, "Join my order at Otto?", -326, 8, 88, INK, "title", 0, -4)
    box(c, -328, 54, 859, 95, 49, LIME)
    if t < 693:
        label(c, "Join group order", 106, 122, 53, INK, "title", 0.5, -2)
    else:
        label(c, "Sam joined", 106, 122, 53, INK, "title", 0.5, -2)
    if 683 < t < 704:
        a = ease(t, 683, 704)
        dot(c, 364, 101, 12 + 116 * a, INK, 1 - a, 5)
    c.restore()
    if t >= 696:
        v = out(t, 696, 16)
        c.save()
        c.translate(1214 + 670 * (1 - v) ** 2, 728)
        box(c, -313, -118, 560, 236, 81, "BBF9BD")
        avatar(c, 1, 364, -23, 86)
        label(c, "Sam", -252, -28, 50, "0B5140", "b", 0, -1)
        words(c, t, 709, -255, 71, 99, "I’m in!", INK)
        c.restore()
    c.restore()


def channels(c, t):
    light(c, t, 4)
    shade(c, [(0, 698), (0, 1080)], [color(INK, 0), color("100A07", 0.92)], [0, 1])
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
        c.translate(0, 269 * (1 - a))
        for i, name in enumerate(["Snapchat", "Discord", "Telegram"]):
            start = 407 + abs(i - 1) * 6
            x = 457 + i * 503
            logo(c, name.lower(), x, 887, 142 * out(t, start, 16))
            words(c, t, start + 4, x, 1024, 62, name, WHITE, "title", 0.5, "spread", 10)
        c.restore()
