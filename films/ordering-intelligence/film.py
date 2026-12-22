"""Frame accurate assembly, BT.709 finishing and music mux."""

import subprocess
import sys
from pathlib import Path

import skia as sk

import call
import delivery
import horizon
import opening
import payment
import restaurant
import scan
from edit import EDIT, source_frame
from environment import environment, finish
from ink import END, FPS, H, W, pixels
from studio import stage
from transitions import overlay

SHOTS = {
    fn.__name__: fn
    for fn in [
        scan.paper,
        scan.prices,
        call.phone,
        opening.channels,
        opening.host,
        opening.invitation,
        restaurant.cart,
        payment.split,
        restaurant.kitchen,
        delivery.dispatch,
        delivery.tracking,
        delivery.packages,
        delivery.signoff,
    ]
}


def draw(t):
    surface = sk.Surface(W, H)
    c = surface.getCanvas()
    stage(c, t)
    if not 402 <= t < 932:
        environment(c, t)
    if 383 <= t < 948:
        horizon.light(c, t)
    name = EDIT[t].name
    source = source_frame(t)
    if name in SHOTS:
        SHOTS[name](c, t if source is None else source)
    finish(c, t)
    overlay(c, t)
    return surface


def encode(start=0, stop=END, movie=".work/Picture-Ensemble.mp4"):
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
        "scale=out_color_matrix=bt709,format=yuv420p,noise=c0s=2:c0f=u",
        "-c:v",
        "libx264",
        "-crf",
        "16",
        "-preset",
        "veryfast",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-movflags",
        "+faststart",
        "-metadata",
        "title=Ensemble • Ordering Intelligence | Liive Studio",
        ".work/cut-Ensemble.mp4",
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as p:
        for t in range(start, stop):
            frame = pixels(draw(t))
            if frame[:, :, 3].min() != 255:
                raise ValueError(f"Uncovered pixels at {t}")
            p.stdin.write(frame.data)
            if t % 30 == 0:
                print(t, flush=True)
        p.stdin.close()
        if p.wait():
            raise RuntimeError("Encoding failed")
    Path(".work/cut-Ensemble.mp4").replace(movie)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for num in sys.argv[1:]:
            draw(int(num)).makeImageSnapshot().save(f".work/check{num}.png", sk.kPNG)
    else:
        encode()
