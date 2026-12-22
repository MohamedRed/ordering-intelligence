"""Letter timing and the moving studio light."""

from ink import WHITE
from motion import ease
from type_motion import set_line

TYPED = {
    107: ("One Margherita", [107, 108, 110, 111, 113, 114, 115, 116, 118, 120, 121, 122, 124, 125]),
    531: ("Discord", [531, 533, 535, 537, 539, 541, 543]),
    599: ("WhatsApp", [599, 601, 603, 605, 607, 609, 611, 613]),
    709: ("I’m in!", [709, 710, 712, 713, 714, 716, 718]),
    793: ("Extra basil", [793, 795, 797, 798, 799, 800, 802, 804, 806, 808, 810]),
    958: ("Extra basil", [958, 959, 961, 962, 963, 964, 965, 967, 969, 971, 972]),
    1270: ("Delivered.", [1270, 1272, 1274, 1275, 1277, 1278, 1279, 1281, 1284, 1286]),
}


def out(t, start, d=15):
    return 1 - (1 - ease(t, start, start + d)) ** 2


def words(c, t, start, x, y, size, text, col=WHITE, face="title", align=0, mode="rise", span=14):
    set_line(c, t, start, x, y, size, text, col, face, align, mode, span, TYPED.get(start))
