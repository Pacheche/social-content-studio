# Delivery

## Platform specs

Limits change often and third-party sources disagree; check the platform's current help page when a maximum matters. These settings play everywhere:

| Platform | Size | Frame rate | Video | Audio | Interface covers (top / bottom / left / right) |
|---|---|---|---|---|---|
| TikTok | 1080x1920 | 30 (24-60 fine) | H.264 High, yuv420p, CRF 20 | AAC 256-320 kb/s, 48 kHz | about 10% / 22% / 5% / 14% |
| Instagram Reels | 1080x1920 | 30 | same | same | about 8% / 20% / 5% / 12% |
| YouTube Shorts | 1080x1920 (up to 3 min) | 30-60 | same | same | about 6% / 18% / 5% / 12% |
| YouTube | 1920x1080 or 3840x2160 | source, up to 60 | H.264 High, CRF 18, slow preset | AAC 192-320 kb/s | 5% all edges |
| LinkedIn | 1080x1080 or 1080x1350 | 30 | CRF 20 | AAC 128 kb/s | 5% all edges |
| X | 1280x720 or 1920x1080 | 30 | CRF 22 | AAC 128 kb/s | 5% all edges |

- These safe-area figures come from tools and community measurements, not from the platforms (they only publish ad safe zones). A conservative box common to the three vertical apps is about x 162-918, y 288-1248 on 1080x1920. Draw the interface boxes over a test frame and look.
- Cap bitrate for platforms that recompress (`-maxrate 10M -bufsize 20M`), keep files under about 250 MB, `+faststart` always.
- When the destination has a hard file limit (a chat app, an email, an ad slot), export a separate copy for it instead of lowering the master. Put the limit in the QA spec as `max_mb`. Video bitrate in kb/s = `MB x 8000 / seconds - audio kb/s`, less 5% for the container, encoded in two passes. If the result looks bad at phone size, reduce the frame size or the length, not only the bitrate.

```bash
# 25 MB, 60 s, 128 kb/s audio: (25 * 8000 / 60 - 128) * 0.95 = 3045
ffmpeg -y -i master.mp4 -c:v libx264 -b:v 3045k -pix_fmt yuv420p -pass 1 -an -f null -
ffmpeg -i master.mp4 -c:v libx264 -b:v 3045k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart small.mp4
```

- Phone footage carries the coordinates of where it was filmed, and FFmpeg copies them into the export. The QA script reports the tags. Clear only those fields on the public copy, keep the original, and leave the other metadata and AI labels alone. Name every tag the script lists, with `-metadata:s:v tag=` for one stored in the video stream, and run it again on the result:

```bash
ffmpeg -i final.mp4 -map 0:v -map 0:a? -c copy -metadata location= -metadata location-eng= -metadata com.apple.quicktime.location.ISO6709= -movflags +faststart+use_metadata_tags public.mp4
```
- Recommended length for reach is usually 15-60 s; keep to the platform's current maximum.

## Final QA

Run `python3 <skill folder>/scripts/video_qa.py final.mp4 --spec spec.json --sheets qa/` (on Windows `py`; needs FFmpeg). It checks size, frame rate, duration against the spec, pixel format, color tags, an empty first frame, black and frozen stretches, loudness, true peak, long silences, short audio dropouts, single-frame flashes, a file size limit (`max_mb`) and location metadata, and writes a contact sheet, a phone-size sheet and seam strips around detected cuts. Exit 0 means every check passed. It does not judge the edit.

Then check what the script cannot:

- The original files are unchanged (same size and modification time as at the start). Record `SIZE:MTIME_NS` before editing; `--expect-identity SIZE:MTIME_NS` checks the file passed to the QA CLI, so verify each source separately from the export.
- Audio and video durations match (drift at most about 0.5 s); sync holds at the start and at the end.
- Every cut, listened to or re-transcribed: no clipped word, no click, no meaning changed.
- Both sides of every cut in the exported file, not only in the source.
- Captions against a fresh transcript of the final file, no word missing, no drift over 0.5 s, none over a face, all inside the safe area.
- No single-frame flash (a brightness jump of about 5% or more against both neighbors) and no flat first frame.
- The duration matches the edit list plus transitions.
- A test frame with the platform interface drawn over it.

Write the QA log with timestamps, evidence, findings and fixes. If something could not be checked (no speakers, no player), say so and leave it open.

Before delivery, extract every numerical claim from captions, lower thirds and cards, including currencies, percentages and abbreviated metrics. Compare with the verbatim transcript and approved brief; any mismatch blocks delivery. Check the end-card reading hold from `cutting.md`.

## Hand-off and versions

- Deliver the final files, the edit list, the captions as `.srt` (and `.vtt` for the web), the music and credits, and the QA log.
- Keep every version (`v1`, `v2`) and say in two lines what changed.
- For a human editor: export FCP7 XML, EDL or OpenTimelineIO. In DaVinci Resolve, iterate on timelines through FCP7 XML; `.drt` duplicates the media pool and `.otio` can import offline. Note that some Resolve APIs count end frames inclusively and others exclusively.
- [auto-editor](https://github.com/WyattBlue/auto-editor) writes that timeline from a finished edit list. Save the cuts as `plan.v1`, in frames of the source and covering it end to end, where speed `1` keeps and `99999` removes: `{"version":"1","source":"in.mp4","chunks":[[0,45,1],[45,70,99999],[70,300,1]]}`. Then run `auto-editor plan.v1 --export premiere -o cut.xml` (also `resolve`, `final-cut-pro`, `shotcut`, `kdenlive`, `edl`). It covers one source in its original order. Open the file in the editor before handing it over.
- DaVinci Resolve can be driven by an MCP server that exposes its whole scripting API; treat it like any tool that writes to a project: back the project up first and confirm before destructive changes.
- "Ready for review" is not "approved to publish". Publishing or scheduling needs the user's explicit yes.
