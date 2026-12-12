# From script to rendered shots

Use this for a scripted sequence with mixed engines, VFX or timed narration. Read only the section for the shot. Keep the simplest existing engine when it already passes the shot test. The [source list](https://x.com/Venomz0_/status/2131485539110973569) links independent projects with separate terms. Verify the exact version, commercial use, model and asset rights before adoption. Keep packages in the project lockfile, native tools and models in their own environments. Never install the list as a bundle.

## Lock the clock

Record one row per shot with ID, approved line, visible proof, in/out frames (end exclusive), engine, assets, crop variants, audio cue and acceptance frame. Set fps and start all stems at timeline zero including silence. Record a scratch read before costly work. Replace it with the approved take before baking motion.

From the skill folder run:

    python scripts/cue_sheet.py --fps 30 --whisperx aligned.json --music music.wav --out cues.json

Either input works alone. Use aligned [WhisperX](https://github.com/m-bain/whisperX) JSON from the final speech edit. For music, check `python scripts/setup_deps.py --check --with librosa` first. [librosa](https://github.com/librosa/librosa) estimates beat times from the isolated stem. A missing downbeat, silence or half tempo needs manual marks. Listen at the beginning, middle and end. Keep word timing independent of musical accents. Inspect `unaligned` in source order by index, overlaps and last frame before grouping words into readable phrases. Never discard a missing word. Regenerate to a new path after edits.

Example at 30 fps: the word "open" starts at frame 30, a click lands at 31 and a panel settles at 43. Trigger the pointer on speech, the highlight on the click and hold the result through the next phrase. A 4:5 feed version may need the panel below the pointer instead of beside it. Review both at actual size with captions.

## Try the clock in three layouts

Copy `examples/cue-scene.jsx` and `cues.json` into a scratch Remotion project with matching CLI and runtime, React, React DOM and Three.js. Put the final mix in `public/mix.wav`. Set the title and duration in the example (default 8 seconds). From the project root use the local CLI:

    npx --no-install remotion still cue-scene.jsx Story story.png --frame=32
    npx --no-install remotion still cue-scene.jsx Wide wide.png --frame=32
    npx --no-install remotion render cue-scene.jsx Feed feed.mp4 --image-format=png --color-space=bt709

Render at full resolution for QA. Fractional preview scales can round dimensions down to an even pixel count. Check color tags and loudness on the encoded file. The example projects 3D points onto SVG. Accents follow beats and active words show alignment for inspection. Replace the diagnostic words with approved phrase captions before delivery. Review the longest line and verify every unaligned token. Tested with Remotion 4.0.549, React 19.3.1 and Three.js 0.187.0.

## Pick one composition host

- [Remotion](https://github.com/remotion-dev/remotion) for React. Use the [official skills](https://github.com/remotion-dev/skills) for the specific feature and installed version, then follow `remotion.md`. Pass the cue sheet as props. Inside a Sequence subtract its start from global cues exactly once. Render frames around each boundary before rendering the movie.
- [Anime.js](https://github.com/juliangarnier/anime) for staggered timelines. Disable autoplay, seek the paused timeline in milliseconds with `timeline.seek(1000 * frame / fps)` and suppress side effects. For [Motion](https://github.com/motiondivision/motion) layout changes, measure both states after fonts load, store the rectangles and interpolate translation and scale from frame progress. Remove live layout springs from capture.
- [Manim Community](https://github.com/ManimCommunity/manim) for a diagram or equation. Match fps, give each transformation its shot duration in seconds, pre-render a plate and compare labels and final values with the source. Use [Lottie Web](https://github.com/airbnb/lottie-web) for supplied vector art. Wait for assets, turn off looping and autoplay, drive `goToAndStop(localSeconds * sourceFps, true)` within the clip's frame range. Check masks and glyphs against the original.

## Bake a 3D shot

1. Block camera, lens and scale in [Three.js](https://github.com/mrdoob/three.js) or Blender. The community [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) is optional. Use an approved local connection on a copy, inspect generated operations before execution, save the scene and export a tested GLB or image sequence. Without the bridge use the Blender route in `engines.md`. Check up axis, units and material assignments after import.
2. During look development expose focal length, key intensity and effect strength with [Tweakpane](https://github.com/cocopon/tweakpane). Freeze numeric values in a shot preset, remove the pane and apply the preset on every render worker.
3. For collisions use [Jolt Physics](https://github.com/jrouwe/JoltPhysics) in an offline simulation. Fix initial transforms, units and substeps, cache position and quaternion per body per frame and test first contact and rest. Bake deforming meshes separately. For [three.quarks](https://github.com/Alchemist0823/three.quarks) cache particle states or pre-render an alpha pass from a repeatable simulation with preroll. Scrubbing must never advance a live simulation.
4. For reflective hero shots try [Three GPU Pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer). Confirm GPU support, rebuild scene data after geometry changes, reset accumulation for each camera pose and converge to a fixed sample budget. Check flicker on consecutive frames. Fall back to raster lighting or an offline plate if the budget fails.
5. With [postprocessing](https://github.com/pmndrs/postprocessing), apply depth of field and bloom to the scene before overlays. Use a compatible depth pass, handle output color conversion once and compare highlights with the effects bypassed. Render A, B, A in fresh and warm sessions. Compare decoded frames, with a documented tolerance for GPU noise.

## Finish

For generated plates or speech request a reviewed asset from generative-media-studio. For screen capture or trimming use footage-edit-studio. Keep a clean picture master, voice, music and caption sidecar. Encode each approved layout separately with [FFmpeg](https://github.com/FFmpeg/FFmpeg). For an opaque SDR master with audio, for example:

    ffmpeg -n -i locked.mov -map 0:v:0 -map 0:a:0 -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -movflags +faststart review.mp4

Probe the result, run `scripts/video_qa.py` per `review-and-delivery.md`, listen to the decoded mix and inspect phone overlays, first/last frames and subtitle sync. Keep captions selectable where supported. Confirm only one visible caption layer.
