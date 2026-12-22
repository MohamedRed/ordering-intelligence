"""Decode the delivery, check timing, then measure screen lock against the animated glass."""

import json
import subprocess
import sys

import cv2 as cv
import numpy as np

from edit import EDIT, source_frame
from ink import END, FPS, H, W
from motion import SECOND, frames, screen_corners

movie = sys.argv[1] if len(sys.argv) > 1 else "Duet.mp4"


def streams():
    info = json.loads(
        subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", movie])
    )
    video, audio = info["streams"]
    assert (video["width"], video["height"], video["r_frame_rate"]) == (W, H, f"{FPS}/1")
    assert audio["sample_rate"] == "48000" and audio["channels"] == 2 and audio["codec_name"] == "aac"
    for track in (video, audio):
        assert abs(float(track["duration"]) - END / FPS) < 0.01
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-xerror", "-i", movie, "-vn", "-f", "f32le", "-"])
    music = np.frombuffer(raw, np.float32).reshape(-1, 2)
    assert np.isfinite(music).all() and np.max(abs(music)) < 1
    rms = np.sqrt(np.mean(music[: (END // FPS) * 48000].reshape(-1, 48000, 2) ** 2, axis=1))
    assert np.min(rms) > 0.0001
    print("Stereo peak (dBFS)", round(20 * np.log10(np.max(abs(music))), 2))


# Per-shot static areas. Animated map and interaction regions are excluded.
HOLDS = {
    "voice": (66, 211, 65, 240),
    "menu": (325, 360, 75, 680),
    "host": (610, 641, 64, 773),
    "channel": (416, 465, 60, 730),
    "cart": (754, 825, 65, 670),
    "mia": (862, 906, 65, 459),
    "sam": (862 + SECOND, 906 + SECOND, 65, 459),
    "queue": (965, 996, 62, 694),
    "dispatch": (1160, 1192, 65, 688),
    "tracking": (1269, 1314, 80, 779),
}


def detail(im, top, bottom):
    patch = im[top:bottom, 26:358].astype("float32")
    return patch - cv.GaussianBlur(patch, (0, 0), 2.2)


def subjects(t):
    source = source_frame(t)
    if EDIT[t].name == "split" and source <= 923:
        return (("mia", source), ("sam", source + SECOND))
    if EDIT[t].screen is None:
        return ()
    return ((EDIT[t].screen, source),)


def check():
    cap = cv.VideoCapture(movie)
    refs = {
        name: cv.resize(cv.imread("assets/app/" + name + ".png", 0), (384, 829), interpolation=cv.INTER_AREA)
        for name in HOLDS
    }
    residuals = []
    dst = np.float32([[0, 0], [384, 0], [384, 829], [0, 829]])
    for t in range(END):
        ok, bgr = cap.read()
        assert ok, t
        for key, src in subjects(t):
            assert frames[src][0] == key, (t, key)
            first, last, top, bottom = HOLDS[key]
            if first <= src < last:
                mat = cv.getPerspectiveTransform(screen_corners(src), dst)
                actual = cv.warpPerspective(cv.cvtColor(bgr, cv.COLOR_BGR2GRAY), mat, (384, 829))
                a, b = detail(refs[key], top, bottom), detail(actual, top, bottom)
                # Estimate subpixel translation in the rectified UI plane.
                corr, shift = cv.findTransformECC(
                    a,
                    b,
                    np.eye(2, 3, dtype=np.float32),
                    cv.MOTION_TRANSLATION,
                    (cv.TERM_CRITERIA_EPS | cv.TERM_CRITERIA_COUNT, 30, 0.00001),
                )
                assert corr > 0.86, (key, t, corr)
                residuals.append(shift[:, 2])
    assert not cap.read()[0]
    cap.release()
    residuals = np.asarray(residuals)
    amplitude = np.max(np.linalg.norm(residuals - np.median(residuals, axis=0), axis=1))
    print(
        END,
        "decoded frames,",
        len(residuals),
        "device checks. Max registration drift in UI points",
        round(amplitude, 3),
    )
    assert amplitude < 0.75


if __name__ == "__main__":
    streams()
    check()
