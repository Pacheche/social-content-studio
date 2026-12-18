# Ordered excerpts

From the [13-tool video roundup](https://x.com/xiaxiaoyubing/status/2133418269176738147). Use the original master and leave it untouched.

- For a rough trim without re-encoding, use [LosslessCut](https://github.com/mifi/lossless-cut) or [FFmpeg](https://github.com/FFmpeg/FFmpeg) stream copy. Inspect the first decoded frame and listen at both boundaries. Keyframe alignment can expose unwanted material.
- For interactive timeline decisions use [OpenCut](https://github.com/OpenCut-app/OpenCut) with approved media. Record final in/out seconds against the original.
- For repeatable cuts inside a GOP, use [MoviePy](https://github.com/Zulko/moviepy) 2.x. From the skill directory run `python scripts/ordered_cuts.py input.mp4 output.mp4 8:10.5 1:3`. The example places the later excerpt first. Use ordinary constant-rate SDR video with even dimensions. Output is re-encoded H.264 with AAC when audio exists. Extra tracks, chapters, metadata and subtitles are not preserved.

Compare the output to the sum of the selected durations. Check speech, sync and unwanted frames at every splice, run video QA and regenerate captions against the new timeline.
