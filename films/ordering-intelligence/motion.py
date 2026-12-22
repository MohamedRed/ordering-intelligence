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
        (1217, 1390, 689, 1170, 13, -12, -7),
        (1233, 1394, 738, 1468, 22, -14, -7),
        (1254, 1340, 583, 948, 7, -8, 3),
        (1271, 1305, 541, 859, -5, -10, 5),
        (1297, 1327, 526, 830, 4, 5, -4),
        (1319, 1287, 544, 891, 2, 16, -7),
    ]
)

shots = [
    shot(
        "voice",
        (15, 882, 1140, 3750, -89, -12, -5),
        (26, 939, 791, 2880, -89, -5, -1),
        (37, 964, 782, 2280, -88, 5, 1),
        (46, 965, 712, 1460, -66, 11, 3),
        (55, 965, 575, 960, -19, 13, 2),
        (68, 965, 535, 839, 6, 12, 1),
        (83, 964, 533, 841, -3, -10, 4),
        (94, 972, 530, 830, -4, -12, 3),
        (114, 1362, 523, 738, 0, -9, -5),
        (138, 1410, 536, 790, -5, -1, -7),
        (167, 1332, 535, 915, 2, 15, 1),
        (200, 1287, 532, 804, 3, 0, 5),
        (211, 1287, 547, 795, 0, -7, 3),
        (221, 1025, 1390, 1010, -16, -36, 22),
        (224, 1000, 1650, 990, -21, -46, 24),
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
        (510, 1353, 1144, 980, 8, 72, -26),
        (533, 1345, 529, 812, 1, 4, -2),
        (554, 1312, 533, 871, -6, -12, 5),
        (574, 962, 539, 771, 2, -42, 0),
        (596, 528, 536, 850, 0, -7, 4),
        (620, 504, 533, 880, 2, 11, -3),
        (639, 546, 538, 815, 3, 4, -4),
        (659, 966, 566, 951, -5, 76, 9),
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
        (930, 1450, 1460, 2280, -19, -31, -14),
        (948, 1407, 734, 1510, -10, -20, -6),
        (969, 1355, 572, 938, -2, -5, 1),
        (992, 1354, 539, 852, 3, 9, 5),
        (1012, 1301, 541, 801, 0, 3, 1),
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


def lift(t):
    ui = frames[t][0]
    if ui == "queue":
        return 1250 * (1 - ease(t, 936, 953)) ** 2 + 1200 * ease(t, 993, 1012) ** 2
    if ui == "menu":
        return 1130 * ease(t, 353, 375) ** 2
    if ui == "cart":
        return 1130 * ease(t, 817, 840) ** 2 + 1160 * (1 - ease(t, 733, 747)) ** 2
    if ui == "dispatch":
        return 1210 * (1 - ease(t, 1080, 1095)) ** 2
    if ui == "channel":
        return -1180 * ease(t, 460, 480) ** 2
    return 0


def screen_corners(t):
    p = project(t)
    if frames[t][0] == "channel":
        dy, zoom = fan_pose(t)
        p = (p - [960, 540]) * zoom + [960, 540 + dy]
    return np.float32(p + [0, lift(t)])
