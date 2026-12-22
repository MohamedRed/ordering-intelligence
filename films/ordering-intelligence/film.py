"""Frame accurate assembly, BT.709 finishing and music mux."""

import subprocess
import sys
from pathlib import Path

import skia as sk

import call
import delivery
import opening
import restaurant
import scan
from ink import END, FPS, H, W, pixels

CUTS = [
    (45, call.ring),
    (240, call.phone),
    (300, scan.paper),
    (390, scan.prices),
    (510, opening.channels),
    (660, opening.host),
    (735, opening.invitation),
    (840, restaurant.cart),
    (930, restaurant.split),
    (1050, restaurant.kitchen),
    (1200, delivery.dispatch),
    (1320, delivery.tracking),
    (1440, delivery.packages),
    (END, delivery.signoff),
]


def draw(t):
    surface = sk.Surface(W, H)
    shot = next(fn for last, fn in CUTS if t < last)
    shot(surface.getCanvas(), t)
    return surface


def encode():
    movie = ".work/Picture-Service.mp4"
    args = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "bgra",
        "-s",
        f"{W}x{H}",
        "-framerate",
        str(FPS),
        "-i",
        "-",
        "-vf",
        "scale=out_color_matrix=bt709,format=yuv420p",
        "-c:v",
        "libx264",
        "-crf",
        "14",
        "-preset",
        "fast",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-movflags",
        "+faststart",
        "-metadata",
        "title=Service • Ordering Intelligence | Liive Studio",
        ".work/cut-Service.mp4",
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as p:
        for t in range(END):
            p.stdin.write(pixels(draw(t)).data)
            if t % 30 == 0:
                print(t, flush=True)
        p.stdin.close()
        if p.wait():
            raise RuntimeError("Encoding failed")
    Path(".work/cut-Service.mp4").replace(movie)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for num in sys.argv[1:]:
            draw(int(num)).makeImageSnapshot().save(f".work/check{num}.png", sk.kPNG)
    else:
        encode()
