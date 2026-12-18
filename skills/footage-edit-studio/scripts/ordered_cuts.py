"""Render ordered start:end excerpts from one source in seconds."""
import argparse
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory


def ranges(items, duration):
    for item in items:
        start, end = map(float, item.split(":"))
        if not 0 <= start < end <= duration:
            raise ValueError(f"Invalid interval {item} for {duration}s source")
        yield start, end


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("intervals", nargs="+")
    args = parser.parse_args()
    if args.output.exists() or args.output.suffix.lower() != ".mp4":
        parser.error("Choose a new .mp4 file")
    from moviepy import VideoFileClip, concatenate_videoclips

    with VideoFileClip(str(args.source.resolve())) as source:
        clips = [source.subclipped(a, b) for a, b in ranges(args.intervals, source.duration)]
        with TemporaryDirectory(dir=args.output.parent) as folder:
            path = Path(folder) / "edit.mp4"
            with concatenate_videoclips(clips) as edit:
                edit.write_videofile(str(path), codec="libx264", audio_codec="aac",
                                     temp_audiofile=str(path.with_suffix(".m4a")), logger=None)
            with path.open("rb") as src, args.output.open("xb") as dst:
                shutil.copyfileobj(src, dst)


if __name__ == "__main__":
    main()
