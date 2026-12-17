#!/usr/bin/env python3
"""Build a beat sheet: one numbered still per key moment of a video, on one page.

Usage:
    python3 beat_sheet.py video.mp4 beats.txt [--out beat-sheet]

beats.txt has one beat per line:  time | words spoken | what is on screen
    0:00 | Most people edit the wrong way round. | Hook card
    0:04 | They start with the timeline.         | Caption only
Lines starting with # are skipped. Time is seconds (12.5) or m:ss (0:12).

Writes <out>.jpg (the numbered stills in a grid) and <out>.md (the same beats as a table).
Needs ffmpeg on the PATH. Nothing leaves your computer.
"""
import argparse, math, pathlib, shutil, subprocess, sys, tempfile


def seconds(text):
    parts = [float(p) for p in text.strip().split(":")]
    return sum(value * 60 ** i for i, value in enumerate(reversed(parts)))


def clock(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def read_beats(path):
    beats = []
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        cells = [c.strip() for c in line.split("|")] + ["", ""]
        beats.append((seconds(cells[0]), cells[1], cells[2]))
    if not beats:
        sys.exit("No beats found. Add lines like:  0:04 | the words | what is on screen")
    return beats


def run(args):
    done = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], capture_output=True, text=True)
    return done.returncode == 0, done.stderr.strip()


def main():
    parser = argparse.ArgumentParser(description="Numbered stills of a video's key moments, on one page.")
    parser.add_argument("video")
    parser.add_argument("beats")
    parser.add_argument("--out", default="beat-sheet")
    parser.add_argument("--columns", type=int, default=4)
    parser.add_argument("--width", type=int, default=360, help="width of each still, in pixels")
    a = parser.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg was not found. Install it first (macOS: brew install ffmpeg, Windows: winget install ffmpeg).")
    beats = read_beats(a.beats)

    with tempfile.TemporaryDirectory() as tmp:
        labeled = True
        for n, (t, _, _) in enumerate(beats, 1):
            still = f"{tmp}/{n:03d}.jpg"
            scale = f"scale={a.width}:-2"
            text = f"{n}  {clock(t)}".replace(":", "\\:")
            label = f"drawtext=text='{text}':x=12:y=12:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=10"
            ok = labeled and run(["-ss", f"{t:.3f}", "-i", a.video, "-frames:v", "1", "-vf", f"{scale},{label}", still])[0]
            if not ok:
                # This ffmpeg has no text support: keep the stills, in order, without the burned-in number.
                labeled = False
                ok, err = run(["-ss", f"{t:.3f}", "-i", a.video, "-frames:v", "1", "-vf", scale, still])
                if not ok:
                    sys.exit(f"Could not read a frame at {clock(t)}: {err}")
        columns = min(a.columns, len(beats))
        rows = math.ceil(len(beats) / columns)
        ok, err = run(["-framerate", "1", "-i", f"{tmp}/%03d.jpg", "-vf", f"tile={columns}x{rows}:padding=8:margin=8:color=white", "-frames:v", "1", "-q:v", "3", f"{a.out}.jpg"])
        if not ok:
            sys.exit(f"Could not build the grid: {err}")

    table = ["| Beat | Time | Words | On screen |", "| --- | --- | --- | --- |"]
    table += [f"| {n} | {clock(t)} | {words} | {screen} |" for n, (t, words, screen) in enumerate(beats, 1)]
    pathlib.Path(f"{a.out}.md").write_text("\n".join(table) + "\n", encoding="utf-8")
    note = "" if labeled else " Stills are in order, left to right, but not numbered: this ffmpeg has no text support."
    print(f"Beat sheet: {a.out}.jpg and {a.out}.md, {len(beats)} beats.{note}")


if __name__ == "__main__":
    main()
