"""Product choreography. Pixel centres, height, pitch, yaw and roll in degrees."""

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d


def glide(points):
    data = np.array(points, dtype=float)
    data[:, 3] = np.log(data[:, 3])
    time = np.arange(points[0][0], points[-1][0] + 1)
    path = PchipInterpolator(data[:, 0], data[:, 1:])(time)
    path = gaussian_filter1d(path, 4.1, axis=0, mode="nearest")
    path[:, 2] = np.exp(path[:, 2])
    return dict(zip(time, path))


def shot(name, *points):
    return (points[0][0], points[-1][0] + 1, name, glide(points))


shots = [
    shot(
        "host",
        (120, 1400, 900, 1083, 8, 74, -26),
        (141, 1335, 532, 835, 1, 5, -4),
        (164, 1306, 521, 867, -6, -11, 6),
        (200, 1330, 540, 824, 0, -5, 2),
        (234, 1346, 527, 840, 5, 11, -5),
        (253, 1320, 524, 861, 2, 5, -2),
        (269, 995, 553, 923, -5, -74, 4),
    ),
    shot(
        "channel",
        (360, 942, 575, 906, -4, -72, 5),
        (377, 960, 541, 800, 1, -12, -2),
        (404, 960, 524, 810, 3, 5, 1),
        (441, 960, 534, 851, -4, -4, 0),
        (461, 960, 542, 870, -2, 0, 0),
        (479, 960, 680, 1220, 0, 0, 0),
    ),
    shot(
        "cart",
        (540, 943, 674, 1215, 0, 0, 0),
        (568, 528, 531, 841, 4, 12, 6),
        (593, 515, 523, 803, 3, 9, 3),
        (621, 516, 525, 837, -2, -7, -4),
        (658, 523, 533, 852, -6, -11, -5),
        (675, 549, 527, 843, 1, 5, 2),
        (689, 636, 564, 922, 5, 65, 8),
    ),
    shot(
        "queue",
        (780, 1314, 796, 754, -10, -54, -8),
        (802, 1328, 537, 832, -4, -6, 4),
        (833, 1329, 532, 859, 3, 11, -4),
        (857, 1277, 526, 824, 0, 3, -2),
        (882, 1308, 532, 861, -4, -12, 6),
        (899, 1355, 554, 912, -1, -18, 9),
    ),
    shot(
        "dispatch",
        (990, 569, 714, 980, 1, 75, 20),
        (1010, 552, 536, 813, 2, 0, -5),
        (1031, 508, 532, 844, -3, -11, -5),
        (1050, 527, 521, 821, 1, 2, 1),
        (1079, 961, 540, 834, 5, 64, 1),
        (1107, 1367, 540, 820, -3, -11, 5),
        (1123, 1337, 521, 846, -4, -4, 1),
        (1139, 1330, 521, 852, 0, 5, -3),
    ),
    shot(
        "tracking",
        (1200, 1034, 835, 1285, -3, -24, -8),
        (1220, 1276, 556, 879, -4, -11, 4),
        (1243, 1341, 534, 817, 3, 7, -4),
        (1283, 1337, 530, 850, -4, -5, 2),
        (1310, 1309, 520, 874, -5, -11, 6),
        (1348, 1320, 525, 837, 2, -4, 1),
        (1364, 1312, 532, 860, 3, 5, -2),
        (1379, 1353, 637, 1052, 4, 36, -11),
    ),
]
frames = {t: (ui, *s[t]) for start, end, ui, s in shots for t in range(start, end)}


def ease(t, start, end):
    z = min(max((t - start) / (end - start), 0), 1)
    return z * z * (3 - 2 * z)


def rotate(ax, ay, az):
    a, b, c = np.radians([ax, ay, az])
    sx, sy, sz = np.sin([a, b, c])
    cx, cy, cz = np.cos([a, b, c])
    return np.array(
        [
            [cy * cz, sx * sy * cz - cx * sz, cx * sy * cz + sx * sz],
            [cy * sz, sx * sy * sz + cx * cz, cx * sy * sz - sx * cz],
            [-sy, sx * cy, cx * cy],
        ]
    )


def project(t, w=384, h=829):
    _, x, y, ph, *angles = frames[t]
    xyz = np.array([[-w, h, 0], [w, h, 0], [w, -h, 0], [-w, -h, 0]]) / 2
    xyz = xyz @ rotate(*angles).T
    return np.float32([x, y] + xyz[:, :2] * [1, -1] * ph / 850 / (1 - xyz[:, 2:] / 2650))
