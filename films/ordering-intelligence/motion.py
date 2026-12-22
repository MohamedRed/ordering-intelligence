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


# Keep the same lens and handset trajectory when dispatch opens the map.
handoff = glide(
    [
        (1050, 569, 714, 980, 1, 75, 20),
        (1070, 552, 536, 813, 2, 0, -5),
        (1091, 508, 532, 844, -3, -11, -5),
        (1110, 527, 521, 821, 1, 2, 1),
        (1139, 961, 540, 834, 5, 64, 1),
        (1167, 1367, 540, 820, -3, -11, 5),
        (1183, 1337, 521, 846, -4, -4, 1),
        (1199, 1330, 521, 852, 0, 5, -3),
        (1222, 1364, 537, 856, 2, 8, -5),
        (1242, 1340, 524, 823, -2, -8, 3),
        (1271, 1305, 541, 859, -5, -10, 5),
        (1297, 1327, 526, 830, 4, 5, -4),
        (1319, 1287, 544, 891, 2, 16, -7),
    ]
)

shots = [
    shot(
        "voice",
        (45, 1220, 923, 1086, 6, 75, -21),
        (63, 1321, 545, 826, 3, 9, -5),
        (89, 1354, 519, 848, -5, -12, 6),
        (117, 1307, 538, 833, 0, -6, 3),
        (149, 1320, 523, 872, 4, 12, -5),
        (174, 1346, 533, 846, 1, 9, -3),
        (207, 1324, 522, 825, -4, -12, 4),
        (222, 1328, 512, 858, -2, 1, 2),
        (239, 993, 556, 1017, 3, 76, -8),
    ),
    shot(
        "menu",
        (300, 865, 650, 1240, 0, 4, 0),
        (320, 542, 532, 806, 4, 15, 5),
        (340, 508, 525, 824, -2, 5, 1),
        (366, 536, 541, 838, -4, -12, -6),
        (380, 568, 533, 853, 1, -5, -2),
        (389, 855, 539, 878, 2, 66, 3),
    ),
    shot(
        "channel",
        (390, 942, 575, 906, -4, -72, 5),
        (407, 960, 541, 800, 1, -12, -2),
        (434, 960, 524, 810, 3, 5, 1),
        (471, 960, 534, 851, -4, -4, 0),
        (491, 960, 542, 870, -2, 0, 0),
        (509, 960, 680, 1220, 0, 0, 0),
    ),
    shot(
        "host",
        (510, 1400, 900, 1083, 8, 74, -26),
        (531, 1335, 532, 835, 1, 5, -4),
        (554, 1306, 521, 867, -6, -11, 6),
        (590, 1330, 540, 824, 0, -5, 2),
        (624, 1346, 527, 840, 5, 11, -5),
        (643, 1320, 524, 861, 2, 5, -2),
        (659, 995, 553, 923, -5, -74, 4),
    ),
    shot(
        "cart",
        (735, 870, 701, 1193, 0, 0, 1),
        (756, 555, 552, 847, 5, 14, 6),
        (773, 513, 524, 816, 3, 9, 3),
        (804, 511, 539, 837, -2, -8, -4),
        (825, 548, 537, 868, -5, -9, -4),
        (839, 670, 542, 951, 3, 65, 8),
    ),
    shot(
        "queue",
        (930, 1314, 796, 754, -10, -54, -8),
        (952, 1328, 537, 832, -4, -6, 4),
        (983, 1329, 532, 859, 3, 11, -4),
        (1007, 1277, 526, 824, 0, 3, -2),
        (1032, 1308, 532, 861, -4, -12, 6),
        (1049, 1355, 554, 912, -1, -18, 9),
    ),
    (1050, 1200, "dispatch", handoff),
    (1200, 1320, "tracking", handoff),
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


def fan_pose(t):
    amount = ease(t, 390, 413) * (1 - ease(t, 469, 495))
    return -111 * amount, 1 - 0.15 * amount


def screen_corners(t):
    p = project(t)
    if frames[t][0] == "channel":
        dy, zoom = fan_pose(t)
        p = (p - [960, 540]) * zoom + [960, 540 + dy]
    return np.float32(p)
