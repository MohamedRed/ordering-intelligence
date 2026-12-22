"""Replace the middle between two existing IDR frames, preserving the bookends and AAC."""

import subprocess as sp
from pathlib import Path

from film import encode
from ink import END, FPS

FIRST, STOP = 383, 954
BASE = Path("Riviera.mp4")
WORK = Path(".work")


def run(*args):
    sp.run(["ffmpeg", "-v", "error", "-xerror", "-y", *args], check=True)


def pictures(movie):
    result = sp.check_output(
        ["ffmpeg", "-v", "error", "-xerror", "-i", movie, "-an", "-pix_fmt", "yuv420p", "-f", "framemd5", "-"],
        text=True,
    )
    frames = [row for row in result.splitlines() if not row.startswith("#")]
    if len(frames) != END:
        raise ValueError(f"{movie} has {len(frames)} frames")
    return frames


def audio(movie):
    return sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            movie,
            "-map",
            "0:a:0",
            "-c:a",
            "copy",
            "-f",
            "hash",
            "-hash",
            "sha256",
            "-",
        ]
    )


def check(movie):
    if audio(movie) != audio(BASE):
        raise ValueError("Audio changed")
    before, after = pictures(BASE), pictures(movie)
    changed = [i for i, (a, b) in enumerate(zip(before, after, strict=True)) if a != b]
    if not changed or changed[0] < FIRST or changed[-1] >= STOP:
        raise ValueError(f"Unexpected edit range {changed[:1]} to {changed[-1:]}")
    print("Unchanged outside the edit:", END - (STOP - FIRST), "frames. Original audio verified.")


def assemble():
    names = ["en-open.mp4", "en-middle.mp4", "en-end.mp4"]
    run("-i", BASE, "-an", "-frames:v", str(FIRST), "-c:v", "copy", WORK / names[0])
    run("-ss", str(STOP / FPS), "-i", BASE, "-an", "-c:v", "copy", WORK / names[2])
    playlist = WORK / "ensemble.txt"
    playlist.write_text(
        "".join(
            f"file '{name}'\nduration {n / FPS:.9f}\n"
            for name, n in zip(names, (FIRST, STOP - FIRST, END - STOP), strict=True)
        )
    )
    pending = WORK / "Ensemble.mp4"
    run(
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        playlist,
        "-i",
        BASE,
        "-map",
        "0:v",
        "-map",
        "1:a",
        "-c",
        "copy",
        "-metadata",
        "title=Ensemble • Ordering Intelligence | Liive Studio",
        "-movflags",
        "+faststart",
        pending,
    )
    check(pending)
    pending.replace("Ensemble.mp4")


if __name__ == "__main__":
    if not BASE.is_file():
        raise FileNotFoundError(BASE)
    encode(FIRST, STOP, WORK / "en-middle.mp4")
    assemble()
