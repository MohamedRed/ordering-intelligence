"""Paper menu ingestion, local pricing and restaurant ticket."""

import skia as sk

from art import cover
from components import CREAM, RED
from graphics import light, out, words
from ink import INK, LIME, WHITE, box, color, label, line, paint
from motion import ease
from optics import handset


def scan(c, t):
    c.clear(color("EDDFCC"))
    c.save()
    z = 1.18 - 0.19 * out(t, 480, 29) + 0.56 * ease(t, 525, 541) ** 2
    c.translate(960, 540)
    c.scale(z, z)
    c.rotate(-9 + 9 * out(t, 478, 36))
    shadow = paint("2A0E0A", 0.3)
    shadow.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, 35))
    c.drawRect(sk.Rect.MakeXYWH(-392, -439, 820, 945), shadow)
    box(c, -410, -471, 820, 942, 4, CREAM)
    label(c, "Otto", 0, -219, 215, RED, "heavy", 0.5, -15)
    label(c, "N I C E", 0, -137, 45, INK, "b", 0.5)
    line(c, [(-326, -72), (326, -72)], INK, 3)
    yscan = -450 + 919 * ease(t, 485, 530)
    for i, (name, price) in enumerate([("Margherita", "€12"), ("Classica", "€10"), ("Basil pesto", "€14")]):
        y = 63 + 123 * i
        if yscan > y - 27:
            box(c, -355, y - 74, 710, 104, 14, LIME)
        label(c, name, -320, y, 64, INK, "title", 0, -2.5)
        label(c, price, 319, y, 62, INK, "title", 1, -2)
    if 485 < t < 531:
        p = paint(RED, 0.9, 7)
        p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, 9))
        c.drawLine(-420, yscan, 420, yscan, p)
        line(c, [(-425, yscan), (425, yscan)], RED, 3)
    c.restore()
    c.drawPaint(paint(CREAM, ease(t, 533, 540)))


def menu(c, t):
    light(c, t, 2)
    c.save()
    c.translate(0, -990 * ease(t, 603, 627) ** 2)
    words(c, t, 552, 927, 475, 170, "Scan the", INK, "thin")
    words(c, t, 558, 1017, 671, 207, "menu.", RED)
    c.restore()
    if t >= 613:
        words(c, t, 614, 931, 390, 88, "Margherita prices", INK, "title")
        for i, (city, price) in enumerate([("Nice", "€12"), ("Cannes", "€13")]):
            y = 563 + 149 * i
            words(c, t, 621 + i * 12, 932, y, 136, city, INK, "thin", span=10)
            words(c, t, 625 + i * 12, 1760, y, 135, price, "AF2410", "title", 1, "roll", 11)
    handset(c, t)


def receipt(c, t):
    c.clear(color(LIME))
    u = out(t, 689, 25)
    v = ease(t, 769, 781)
    c.save()
    c.translate(960, -523 + 1066 * u + 1130 * v * v)
    c.rotate(7 * (1 - u) - 3 * v)
    z = 0.86 + 0.14 * u + 0.038 * ease(t, 704, 771)
    c.scale(z, z)
    p = sk.Path()
    p.moveTo(-355, -451)
    p.lineTo(355, -451)
    for i in range(41):
        p.lineTo(355 - 710 * i / 40, 449 - (i % 2) * 11)
    p.close()
    shadow = paint("281A00", 0.23)
    shadow.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, 25))
    c.save()
    c.translate(9, 22)
    c.drawPath(p, shadow)
    c.restore()
    c.drawPath(p, paint("FFFCF4"))
    label(c, "Otto Nice", 0, -345, 54, INK, "title", 0.5, -2)
    label(c, "#042", 0, -154, 210, INK, "title", 0.5, -12)
    line(c, [(-281, -97), (281, -97)], INK, 2)
    for i, (item, cost) in enumerate([("Margherita", "€12"), ("Margherita", "€12"), ("Delivery", "€3")]):
        y = -15 + i * 68 + (65 if i == 2 else 0)
        label(c, item, -273, y, 47, INK, "title", 0, -1.7)
        label(c, cost, 273, y, 47, INK, "title", 1, -1.7)
    w = out(t, 708, 16)
    box(c, -283, 67, 257 * w, 62, 12, LIME)
    words(c, t, 709, -267, 112, 44, "Extra basil", INK, "b", 0, "spread", 9)
    line(c, [(-281, 230), (281, 230)], INK, 2)
    label(c, "Total", -272, 311, 61, INK, "title", 0, -2)
    label(c, "€27", 273, 311, 61, INK, "title", 1, -2)
    c.restore()
    for i, text in enumerate(["Order", "paid."]):
        words(c, t, 716 + 8 * i, [304, 1610][i], 589, 142, text, INK, "title", 0.5, "roll")


def kitchen(c, t):
    light(c, t, 4)
    c.save()
    c.translate(0, -940 * ease(t, 866, 891) ** 2)
    words(c, t, 784, 126, 384, 111, "One kitchen.", WHITE, "thin")
    words(c, t, 795, 125, 547, 159, "Order #042", WHITE)
    a = out(t, 812, 16)
    if a:
        box(c, 122, 605, 649 * a, 155, 79, LIME)
        words(c, t, 821, 184, 717, 111, "Extra basil", INK)
    c.restore()
    handset(c, t)


def finish(c, t):
    if t < 920:
        cover(c, "oven", 1.26 - 0.212 * ease(t, 900, 921))
        return
    cover(c, "basil", 1.015 + 0.087 * ease(t, 920, 990))
    words(c, t, 922, 105, 411, 129, "On just", WHITE, "thin")
    words(c, t, 931, 97, 596, 203, "one.", LIME, "title", 0, "roll")
