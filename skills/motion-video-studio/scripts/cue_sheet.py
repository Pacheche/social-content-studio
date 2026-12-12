"""Build frame cues from aligned WhisperX JSON and/or a locked music stem."""
import argparse
import json
import math
from pathlib import Path


def cues(fps, transcript=None, beats=()):
    if not math.isfinite(fps) or fps <= 0:
        raise ValueError("Use a positive finite frame rate")

    def frame(seconds):
        if type(seconds) not in (int, float) or not math.isfinite(seconds) or seconds < 0:
            raise ValueError(f"Invalid time in seconds: {seconds!r}")
        return math.floor(seconds * fps + 0.5)

    result = {"fps": fps, "beats": sorted(set(map(frame, beats))), "words": [], "unaligned": []}
    if transcript is None:
        return result
    words = transcript.get("word_segments") or [
        w for seg in transcript.get("segments", []) for w in seg.get("words", [])]
    if not words:
        raise ValueError("No aligned word data. Supply WhisperX JSON with word times.")
    for index, w in enumerate(words):
        text = w["word"].strip()
        if not text:
            continue
        start, end = w.get("start"), w.get("end")
        if start is None or end is None:
            result["unaligned"].append({"index": index, "text": text})
            continue
        first, stop = frame(start), frame(end)
        if end < start:
            raise ValueError(f"Reversed word interval at index {index}")
        result["words"].append({"index": index, "text": text, "start": first, "end": max(first + 1, stop)})
    return result


def music_beats(path):
    import librosa
    samples, rate = librosa.load(path, sr=None, mono=True)
    _, times = librosa.beat.beat_track(y=samples, sr=rate, units="time")
    return times.tolist()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fps", required=True, type=float)
    parser.add_argument("--whisperx", type=Path)
    parser.add_argument("--music", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if not (args.music or args.whisperx):
        parser.error("Supply --music, --whisperx or both")
    try:
        data = json.loads(args.whisperx.read_text(encoding="utf-8-sig")) if args.whisperx else None
        if args.whisperx and not isinstance(data, dict):
            raise ValueError("Expected a WhisperX JSON object")
        sheet = cues(args.fps, data, music_beats(args.music) if args.music else [])
        with args.out.open("x", encoding="utf-8") as output:
            json.dump(sheet, output, indent=2, ensure_ascii=False)
    except (OSError, ImportError, ValueError, TypeError, KeyError, AttributeError) as error:
        parser.error(str(error))
    print(f"{len(sheet['beats'])} beats, {len(sheet['words'])} words, {len(sheet['unaligned'])} need manual timing")
    if args.music and not sheet["beats"]:
        print("No beats detected. Mark accents by ear.")
