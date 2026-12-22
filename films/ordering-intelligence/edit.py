"""Output edit in frames at 30 fps. Geometry and UI share each source frame."""

from dataclasses import dataclass

from ink import END


@dataclass(frozen=True)
class Clip:
    start: int
    name: str
    source: int | None = None
    screen: str | None = None


CUTS = (
    Clip(0, "paper", 195),
    Clip(105, "prices", 300, "menu"),
    Clip(180, "phone_title"),
    Clip(210, "phone", 45, "voice"),
    Clip(390, "chat_title"),
    Clip(420, "channels", 390, "channel"),
    Clip(510, "group_title"),
    Clip(540, "host", 510, "host"),
    Clip(690, "invitation", 660),
    Clip(765, "cart", 735, "cart"),
    Clip(870, "split", 840),
    Clip(960, "ticket_title"),
    Clip(990, "kitchen", 937, "queue"),
    Clip(1065, "routes_title"),
    Clip(1110, "dispatch", 1080, "dispatch"),
    Clip(1230, "tracking", 1200, "tracking"),
    Clip(1350, "packages", 1350),
    Clip(1440, "signoff", 1440),
)


def timeline():
    frames = []
    for i, clip in enumerate(CUTS):
        stop = CUTS[i + 1].start if i + 1 < len(CUTS) else END
        if clip.start != len(frames) or stop <= clip.start:
            raise ValueError(clip)
        frames.extend([clip] * (stop - clip.start))
    return frames


EDIT = timeline()


def source_frame(t):
    shot = EDIT[t]
    return None if shot.source is None else t - shot.start + shot.source


def output_frame(source, *, shot=None):
    matches = []
    for clip in CUTS:
        if clip.source is None or (shot is not None and clip.name != shot):
            continue
        t = clip.start + source - clip.source
        if 0 <= t < END and EDIT[t] == clip:
            matches.append(t)
    if len(matches) != 1:
        raise ValueError(f"Expected one clip for cue {source}, got {matches}. Specify the shot.")
    return matches[0]
