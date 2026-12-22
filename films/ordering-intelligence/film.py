"""Frame accurate assembly, BT.709 finishing and music mux."""

import subprocess
import sys
from pathlib import Path

import skia as sk

import delivery
import opening
import restaurant
from ink import END, FPS, H, W, pixels

CUTS = [
    (60, opening.message),
    (120, opening.two),
    (270, opening.host),
    (360, opening.invitation),
    (480, opening.channels),
    (540, restaurant.merge),
    (690, restaurant.cart),
    (780, restaurant.split),
    (900, restaurant.kitchen),
    (990, restaurant.finish),
    (1140, delivery.dispatch),
    (1200, delivery.scooter),
    (1380, delivery.tracking),
    (1440, delivery.promise),
    (END, delivery.signoff),
]


def draw(t):
    surface = sk.Surface(W, H)
    shot = next(fn for last, fn in CUTS if t < last)
    shot(surface if t < 60 else surface.getCanvas(), t)
    return surface


def encode():
    movie = ".work/Picture-Together.mp4"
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
        "title=Together • Ordering Intelligence | Liive Studio",
        ".work/cut-Together.mp4",
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as p:
        for t in range(END):
            p.stdin.write(pixels(draw(t)).data)
            if t % 30 == 0:
                print(t, flush=True)
        p.stdin.close()
        if p.wait():
            raise RuntimeError("Encoding failed")
    Path(".work/cut-Together.mp4").replace(movie)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for num in sys.argv[1:]:
            draw(int(num)).makeImageSnapshot().save(f".work/check{num}.png", sk.kPNG)
    else:
        encode()
