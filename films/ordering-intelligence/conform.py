"""Rebuild the opening and payment between keyframes, keeping the rest and the original AAC."""

import subprocess as sp
from pathlib import Path

from film import encode
from ink import END, FPS

OPEN_END, FIRST, STOP = 105, 760, 954
BASE = Path("Ensemble.mp4")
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
    if not changed or any(OPEN_END <= i < FIRST or i >= STOP for i in changed):
        raise ValueError(f"Unexpected edit range {changed[:1]} to {changed[-1:]}")
    print("Unchanged outside the edit:", END - OPEN_END - (STOP - FIRST), "frames. Original audio verified.")


def assemble():
    names = ["du-open.mp4", "du-centre.mp4", "du-payment.mp4", "du-end.mp4"]
    run(
        "-ss",
        str(OPEN_END / FPS),
        "-i",
        BASE,
        "-an",
        "-frames:v",
        str(FIRST - OPEN_END),
        "-c:v",
        "copy",
        WORK / names[1],
    )
    run("-ss", str(STOP / FPS), "-i", BASE, "-an", "-c:v", "copy", WORK / names[3])
    playlist = WORK / "duet.txt"
    spans = (OPEN_END, FIRST - OPEN_END, STOP - FIRST, END - STOP)
    playlist.write_text(
        "".join(f"file '{name}'\nduration {n / FPS:.9f}\n" for name, n in zip(names, spans, strict=True))
    )
    pending = WORK / "Duet.mp4"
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
        "title=Duet • Ordering Intelligence | Liive Studio",
        "-movflags",
        "+faststart",
        pending,
    )
    check(pending)
    pending.replace("Duet.mp4")


if __name__ == "__main__":
    if not BASE.is_file():
        raise FileNotFoundError(BASE)
    encode(0, OPEN_END, WORK / "du-open.mp4")
    encode(FIRST, STOP, WORK / "du-payment.mp4")
    assemble()
