"""Native resolution card coordinates rendered at four times scale."""

import skia as sk

from call import voice
from checkout import mia, sam
from components import BG, txt
from guest import cart, channel, host, snap, telegram
from ink import WHITE, box, color, dot, paint
from operations import dispatch, queue, tracking
from scan import menu

VIEWS = {
    fn.__name__: fn
    for fn in [voice, menu, host, channel, cart, mia, sam, snap, telegram, queue, dispatch, tracking]
}
STILLS = {
    "voice": 216,
    "menu": 374,
    "host": 239,
    "channel": 402,
    "telegram": 402,
    "snap": 402,
    "cart": 646,
    "mia": 872,
    "sam": 872,
    "queue": 806,
    "dispatch": 1124,
    "tracking": 1338,
}


def screen(c, name, t):
    c.clear(color(BG))
    VIEWS[name](c, t)
    dark = WHITE
    stamp = (
        "19:42"
        if name == "tracking" and t >= 1265
        else {"voice": "19:18", "dispatch": "19:30", "tracking": "19:38"}.get(name, "19:18")
    )
    txt(c, stamp, 38, 34, 14, dark, "b")
    box(c, 139, 12, 106, 31, 16, "050505")
    dot(c, 229, 27, 4, "131928")
    for i in range(4):
        box(c, 271 + i * 4, 31 - 2 * i, 3, 4 + 2 * i, 1, dark)
    for r in (4, 7, 10):
        c.drawArc(sk.Rect.MakeXYWH(302 - r, 34 - r, 2 * r, 2 * r), 225, 90, False, paint(dark, 1, 1.6))
    box(c, 318, 23, 23, 11, 3, dark, 0.65, 1)
    box(c, 320, 25, 19, 7, 2, dark)
    box(c, 342, 26, 1.5, 4, 0.7, dark, 0.6)
    box(c, 131, 815, 122, 4, 2, WHITE)


if __name__ == "__main__":
    for name, t in STILLS.items():
        s = sk.Surface(1536, 3316)
        c = s.getCanvas()
        c.scale(4, 4)
        screen(c, name, t)
        s.makeImageSnapshot().save(f"assets/app/{name}.png", sk.kPNG)
