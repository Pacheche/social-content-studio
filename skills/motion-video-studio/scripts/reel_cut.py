"""Assemble four silent construction transitions or narration-timed visual beats."""
import argparse
import json
import math
from pathlib import Path
import subprocess


def timeline(mode, shots):
    if not shots or (mode == "construction" and len(shots) != 4):
        raise ValueError("Supply four construction clips or a nonempty beat list")
    start = 0
    for i, shot in enumerate(shots, 1):
        end = round(450 * i / 4) if mode == "construction" else round(30 * shot["end"])
        if end <= start or (mode == "collage" and end - start > 75):
            raise ValueError(f"Invalid beat length at shot {i}")
        yield start, end
        start = end


def render(plan, output):
    data = json.loads(plan.read_text(encoding="utf-8-sig"))
    mode, shots = data["mode"], data["shots"]
    if mode not in ("construction", "collage", "stickman"):
        raise ValueError("Unknown mode")
    cuts = list(timeline(mode, shots))
    args = ["ffmpeg", "-nostdin", "-v", "error", "-n"]
    filters = []
    for i, (shot, (start, end)) in enumerate(zip(shots, cuts)):
        path = (plan.parent / shot["file"]).resolve(strict=True)
        raw = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams",
            "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", str(path)])
        duration = float(raw)
        if not math.isfinite(duration) or duration <= 0:
            raise ValueError(f"Missing video duration for {path}")
        args.extend(["-i", str(path)])
        frames = end - start
        filters.append(f"[{i}:v:0]setpts=(PTS-STARTPTS)*{frames / (30 * duration)},"
                       "fps=30,scale=1080:1920:force_original_aspect_ratio=decrease,"
                       "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p,"
                       f"tpad=stop_mode=clone:stop={frames},trim=end_frame={frames},"
                       f"setpts=N/(30*TB)[s{i}]")
    filters.append("".join(f"[s{i}]" for i in range(len(shots))) +
                   f"concat=n={len(shots)}:v=1:a=0[out]")
    subprocess.run(args + ["-filter_complex", ";".join(filters), "-map", "[out]",
                   "-an", "-c:v", "libx264", "-preset", "veryfast", str(output.resolve())],
                   check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    opts = parser.parse_args()
    render(opts.plan, opts.output)
