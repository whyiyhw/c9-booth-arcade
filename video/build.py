#!/usr/bin/env python3
"""
BUG BASH — demo video builder (H.264 1920x1080, AAC, 1:26, < 3:00).

Timeline (picture)
------------------
  0.0   4.0  gflow/Veo macro beetle (cold open, native audio)
  4.0   5.0  title card
  9.0   8.3  attract loop                          real capture of the shipped build
 17.3   3.0  slogan card "FIX ONE. GET TWO."
 20.3  35.1  one full HARD round -> result card    real capture, real swatting
 55.4   6.0  gflow/Veo eruption (native audio)
 61.4  12.6  phone portrait, letterboxed           real capture
 74.0   4.0  gflow/Veo keyboard ticking (native audio)
 78.0   5.0  "Built with WebStorm" card
 83.0   3.0  end card (holds the closing line)
 -----------------------------------------------------------------
 83.0  picture cut

Narration cues are generated separately (see make_vo.py) and mixed in here.
Every cue is a separate `say` render so a re-timed line never re-renders the
whole script.

Inputs
------
video/raw/   Playwright screen recordings (reproducible, see README)
/tmp/bbart   gflow output + Playwright title cards
/tmp/bbart/vo   narration cues from make_vo.py

Why the Veo clips open the film and sting the climax
----------------------------------------------------
Measured luma: Veo clips 125 / 66 / 57, real captures 180-226. Splicing dark
stock footage into the middle of the bright roll reads as B-roll, so the dark
clips are only used where the contrast is structural: the cold open, and the
sting right after the round ends.
"""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
B = "/tmp/bbart"
R = os.path.join(HERE, "raw")
OUT = os.path.join(HERE, "bugbash-demo.mp4")
TMP = os.path.join(B, "seg3")

W, H = 1920, 1080
PAPER = "0xf2efe5"
GRADE = "eq=brightness=0.07:contrast=1.06:saturation=1.10"

SEGMENTS = [
    # (name, kind, source, duration, fade_in, fade_out)
    ("01-hook",    "veo",  f"{B}/clip1-amb.mp4",      4.0,  0.6, 0.5),
    ("02-title",   "card", f"{B}/card-title.png",     5.0,  0.4, 0.4),
    ("03-attract", "clip", f"{R}/take-attract.mp4",   8.3,  0.3, 0.3),
    ("04-slogan",  "card", f"{B}/card-slogan.png",    3.0,  0.22, 0.22),
    ("05-round",   "clip", f"{R}/take-round.mp4",    35.1,  0.3, 0.4),
    ("06-erupt",   "veo",  f"{B}/clip2-amb.mp4",      6.0,  0.4, 0.4),
    ("07-phone",   "clip", f"{R}/take-phone.mp4",    12.6,  0.3, 0.3),
    ("08-tick",    "veo",  f"{B}/clip3.mp4",          4.0,  0.3, 0.3),
    ("09-ide",     "card", f"{B}/card-ide.png",       5.0,  0.3, 0.6),
    ("10-end",     "card", f"{B}/card-end.png",       3.0,  0.5, 1.2),
]


def run(args):
    subprocess.run(args, check=True)


def fit_filters():
    return [
        f"scale={W}:{H}:force_original_aspect_ratio=decrease",
        f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color={PAPER}",
        "fps=30", "setsar=1", "format=yuv420p",
    ]


def build_card(src, dst, dur, fade_in, fade_out):
    filters = fit_filters()
    if fade_in:
        filters.append(f"fade=t=in:st=0:d={fade_in}")
    if fade_out:
        filters.append(f"fade=t=out:st={dur - fade_out}:d={fade_out}")
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-loop", "1", "-t", str(dur), "-i", src,
        "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
        "-vf", ",".join(filters),
        "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
        "-shortest", dst,
    ])


def build_clip(src, dst, dur, fade_in, fade_out, grade=None, silent=False):
    filters = fit_filters()
    if grade:
        filters.insert(2, grade)
    if fade_in:
        filters.append(f"fade=t=in:st=0:d={fade_in}")
    if fade_out:
        filters.append(f"fade=t=out:st={dur - fade_out}:d={fade_out}")
    args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-i", src, "-t", str(dur)]
    if silent:
        # Playwright's screen recordings carry no audio stream; without one the
        # concat demuxer truncates the mix at that join.
        args += ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo"]
    args += [
        "-vf", ",".join(filters),
        "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
    ]
    if silent:
        args += ["-shortest"]
    args += [dst]
    run(args)


def concat(names, dst):
    lst = os.path.join(TMP, "list.txt")
    with open(lst, "w") as fh:
        for n in names:
            fh.write(f"file '{os.path.join(TMP, n + '.mp4')}'\n")
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "concat", "-safe", "0", "-i", lst,
        "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        dst,
    ])


def mix_narration(src, cues_path, dst, bed_volume, music=None):
    """Mix the picture's own audio, an optional music bed, and every narration
    cue. Cue timing comes from cues.json so a re-timed line never forces a
    re-render of the script."""
    cues = json.load(open(cues_path))
    inputs = ["-i", src]
    parts = [f"[0:a]volume={bed_volume}[bed0]"]
    labels = ["[bed0]"]
    next_index = 1
    if music:
        inputs += ["-i", music]
        parts.append(f"[{next_index}:a]volume=0.30[mus]")
        labels.append("[mus]")
        next_index += 1
    for cid, c in sorted(cues.items()):
        inputs += ["-i", os.path.join(os.path.dirname(cues_path), cid + ".wav")]
        ms = int(c["start"] * 1000)
        parts.append(f"[{next_index}:a]adelay={ms}|{ms}[v{next_index}]")
        labels.append(f"[v{next_index}]")
        next_index += 1
    n = len(labels)
    parts.append("".join(labels) + f"amix=inputs={n}:duration=first:normalize=0[a]")
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
    ] + inputs + [
        "-filter_complex", ";".join(parts),
        "-map", "0:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        dst,
    ])


if __name__ == "__main__":
    os.makedirs(TMP, exist_ok=True)
    for name, kind, src, dur, fi, fo in SEGMENTS:
        dst = os.path.join(TMP, name + ".mp4")
        if kind == "card":
            build_card(src, dst, dur, fi, fo)
        elif kind == "veo":
            build_clip(src, dst, dur, fi, fo, grade=GRADE)
        else:
            build_clip(src, dst, dur, fi, fo, silent=True)
        print("built", name)
    cut = os.path.join(TMP, "cut.mp4")
    concat([s[0] for s in SEGMENTS], cut)
    mix_narration(cut, os.path.join(B, "vo", "cues.json"), OUT,
                  bed_volume=0.55, music=os.path.join(B, "bed-quiet.wav"))
    print("wrote", OUT)
