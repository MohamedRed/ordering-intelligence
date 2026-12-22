"""Prepare live action plates. Play each source exposure once at 30 fps."""

import hashlib
import json
import subprocess as sp
from pathlib import Path

CACHE = Path(".work/location")
PLATES = Path(".work/rv-plates")
GRADE = "eq=contrast=1.18:saturation=1.27,colorbalance=rs=.035:bs=-.015:rh=.05:bh=-.075"
# Source, in point in seconds, destination, exposure count, output width, image treatment.
SHOTS = [
    (1669, 1.75, 0, 15, 1920, GRADE),
    (42469, 2.2, 15, 15, 1920, GRADE),
    (42473, 1.52, 30, 15, 1920, "crop=1536:864:0:90," + GRADE),
    (42481, 1.72, 948, 117, 1920, GRADE),
    (11, 1, 1230, 120, 1600, "eq=saturation=1.48:gamma=1.15"),
    (30, 3, 1230, 120, 480, "gblur=sigma=10,eq=saturation=.44"),
]


def source(key, entry):
    path = CACHE / f"{key}.mp4"
    if not path.exists():
        temp = path.with_suffix(".part")
        sp.run(["curl", "-fLsS", "--retry", "3", entry["download"], "-o", temp], check=True)
        temp.replace(path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
        raise ValueError(f"Check the recording against {entry['page']}")
    return path


def bake():
    CACHE.mkdir(exist_ok=True, parents=True)
    PLATES.mkdir(exist_ok=True, parents=True)
    sources = json.loads(Path("footage.json").read_text())
    for key, sec, start, count, width, style in SHOTS:
        path = source(key, sources[str(key)])
        target = PLATES / str(key)
        target.mkdir(exist_ok=True)
        sp.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-ss",
                str(sec),
                "-i",
                str(path),
                "-an",
                "-vf",
                f"{style},scale={width}:-2:flags=lanczos",
                "-frames:v",
                str(count),
                "-fps_mode",
                "passthrough",
                "-q:v",
                "2",
                "-start_number",
                str(start),
                str(target / "%04d.jpg"),
            ],
            check=True,
        )
        for frame in range(start, start + count):
            if not (target / f"{frame:04}.jpg").is_file():
                raise ValueError((key, frame))


if __name__ == "__main__":
    bake()
