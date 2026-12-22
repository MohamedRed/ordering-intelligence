"""One continuous lighting pass across all the cuts."""

from itertools import pairwise
from math import cos, sin

import skia as sk

from art import shade
from ink import color
from motion import ease

CHERRY = "BF2019"
OXIDE = "4C1111"
PAPER = "FFF8F2"
NIGHT = ("22070B", "670B14", "C41C1D", "FA4932", "FF9566")
DAWN = ("F9B69B", "FFD7BF", "FFE9DA", "FFF4EB", "FFFBF5")
PEARL = ("FFFAF5", "FFF8F3", "FFF4ED", "FFEDE4", "FFDED3")
RUBY = ("420E13", "7B101A", "BF2327", "EB4327", "F16E4B")
KEYS = [
    (0, NIGHT),
    (100, RUBY),
    (116, DAWN),
    (174, PEARL),
    (208, PEARL),
    (231, NIGHT),
    (371, RUBY),
    (393, DAWN),
    (514, PEARL),
    (659, DAWN),
    (777, PEARL),
    (849, PEARL),
    (871, RUBY),
    (943, RUBY),
    (970, NIGHT),
    (1054, RUBY),
    (1073, PEARL),
    (1135, PEARL),
    (1230, DAWN),
    (1349, PEARL),
    (1440, DAWN),
    (1472, PEARL),
    (1500, PEARL),
]


def stage(c, t):
    for (s, a), (e, b) in pairwise(KEYS):
        if s <= t < e:
            break
    k = ease(t, s, e)
    cols = []
    for left, right in zip(a, b):
        rgb = tuple(
            round(int(left[i : i + 2], 16) * (1 - k) + int(right[i : i + 2], 16) * k) for i in (0, 2, 4)
        )
        cols.append(sk.Color(*rgb))
    drift = 68 * sin(0.018 * t)
    shade(c, [(910 + drift, -60), (941 - drift, 1100)], cols, [0, 0.26, 0.51, 0.78, 1])
    # A broad moving source prevents the sweep from reading as a flat ramp.
    for centre, radius, rgb, alpha in [
        ((910 + 790 * sin(0.017 * t), 790 + 330 * cos(0.014 * t)), 1180, "FFF2CB", 0.16),
        ((905 - 1230 * sin(0.017 * t), 183), 915, "C60010", 0.062),
    ]:
        p = sk.GradientShader.MakeRadial(
            centre, radius, [color(rgb, alpha), color(rgb, alpha * 0.42), color(rgb, 0)], [0, 0.47, 1]
        )
        c.drawPaint(sk.Paint(Shader=p))
