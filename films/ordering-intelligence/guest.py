"""Concept group-order surfaces, illustrated with the same restaurant and guests."""

from art import avatar, disc, photo, shade
from components import BG, CREAM, SUB, action, head, txt
from ink import INK, LIME, WHITE, box, color, dot, line
from motion import ease


def discord(c, t):
    c.clear(color("20212A"))
    txt(c, "#   dinner", 24, 105, 28)
    avatar(c, 0, 46, 166, 24)
    txt(c, "Mia", 84, 159, 18, WHITE, "b")
    txt(c, "/liive Otto"[: round(11 * ease(t, 124, 146))], 83, 187, 22, "B4BAFF")
    ui = ease(t, 141, 160)
    if ui:
        c.save()
        c.translate(0, 615 * (1 - ui) ** 2)
        photo(c, "oven", 23, 230, 338, 179, 0.5, 22)
        txt(c, "Otto Nice", 23, 470, 43)
        txt(c, "Pizza   /   Delivery", 25, 504, 17, SUB, "m")
        txt(c, "Split payment", 25, 597, 21)
        box(c, 295, 573, 60, 34, 17, LIME)
        dot(c, 338, 590, 13, INK)
        txt(c, "Everyone pays their share", 25, 638, 16, SUB, "m")
        box(c, 22, 706, 340, 68, 34, "5865F2")
        txt(c, "Start group order", 192, 747, 21, WHITE, "b", 0.5)
        c.restore()


def invite(c, t):
    head(c, "Otto Nice", "Invite friends")
    photo(c, "oven", 24, 219, 336, 187, 0.5, 23)
    txt(c, "Mia’s group order", 24, 459, 29)
    txt(c, "Split payment   /   Delivery", 24, 494, 17, SUB, "m")
    for i, (channel, col) in enumerate([("WhatsApp", "6BE69E"), ("Telegram", "79C8FF"), ("Discord", "AFB2FF")]):
        y = 524 + 60 * i
        tap = i == 0 and t >= 218
        if tap:
            box(c, 21, y, 341, 55, 28, col)
        txt(c, channel, 39, y + 35, 21, INK if tap else col)
        line(c, [(328, y + 21), (335, y + 28), (328, y + 35)], INK if tap else WHITE, 2)
    action(c, "Copy invite link")


def host(c, t):
    discord(c, min(194, t))
    if t >= 184:
        c.save()
        c.translate(0, 830 * (1 - ease(t, 184, 202)))
        box(c, 0, 0, 384, 830, 0, BG)
        invite(c, t)
        c.restore()


def channel(c, t):
    c.clear(color("252638"))
    txt(c, "Discord", 192, 106, 30, WHITE, "b", 0.5)
    photo(c, "oven", 20, 160, 344, 200, 0.5, 27)
    txt(c, "Otto Nice", 22, 426, 44)
    txt(c, "Group order", 23, 470, 22, "B5BBFF")
    for i, (name, note) in enumerate([("Mia", "Host"), ("Sam", "Joined")]):
        y = 541 + i * 83
        avatar(c, i, 53, y, 30)
        txt(c, name, 101, y + 8, 24)
        txt(c, note, 351, y + 6, 17, SUB, "m", 1)
    box(c, 22, 718, 340, 66, 33, "5865F2")
    txt(c, "Open shared cart", 192, 760, 21, WHITE, "b", 0.5)


def snap(c, t):
    shade(c, [(0, 0), (100, 675)], [color("37271B"), color("CA662C"), color("24170D")], [0, 0.6, 1])
    txt(c, "Snapchat", 192, 106, 30, "FFFF46", "b", 0.5)
    disc(c, 191, 371, 328, 22)
    txt(c, "Margherita", 192, 614, 44, CREAM, "title", 0.5)
    txt(c, "Otto Nice   /   €12", 192, 654, 20, WHITE, "m", 0.5)
    box(c, 22, 718, 340, 66, 33, "FFFC00")
    txt(c, "Add to cart", 192, 760, 21, INK, "b", 0.5)


def telegram(c, t):
    c.clear(color("11253B"))
    txt(c, "Telegram", 192, 106, 30, "78D3FF", "b", 0.5)
    box(c, 62, 190, 298, 68, 32, "286CA5")
    txt(c, "Pizza from Otto tonight?", 211, 232, 21, WHITE, "title", 0.5)
    box(c, 20, 288, 313, 366, 27, "233E59")
    photo(c, "basil", 30, 298, 293, 173, 0.5, 19)
    txt(c, "Otto Nice", 43, 531, 38)
    txt(c, "Group order", 43, 568, 20, "8FDCFF", "m")
    box(c, 34, 589, 285, 51, 26, "386688")
    txt(c, "Join order", 176, 622, 19, WHITE, "b", 0.5)
    box(c, 20, 721, 344, 58, 29, "233E59")
    txt(c, "Message", 43, 756, 18, SUB, "m")


def cart(c, t):
    head(c, "Otto Nice", "Shared cart")
    for i, name in enumerate(["Mia", "Sam"]):
        y = 228 + 160 * i
        avatar(c, i, 46, y, 22)
        txt(c, name, 83, y + 7, 21)
        txt(c, "€12", 353, y + 7, 22, LIME, "title", 1)
        disc(c, 65, y + 79, 78, i * 65)
        txt(c, "Margherita", 122, y + 72, 24)
        txt(c, ["Classic", "Extra basil"][i], 123, y + 104, 18, LIME if i else SUB, "m")
    txt(c, "Delivery", 25, 605, 20, SUB)
    txt(c, "€3", 352, 605, 21, WHITE, "m", 1)
    txt(c, "Total", 24, 674, 31)
    txt(c, "€27", 353, 674, 34, WHITE, "title", 1)
    action(c, "Pay my share")
