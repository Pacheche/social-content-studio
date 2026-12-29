# Vertical reel direction

Use one route per deliverable. Start with approved media, a factual claim and a clear final action. A reference does not grant asset rights or imply an installed dependency.

## Construction

Adapted from [construcao-viral](https://github.com/thenecohub/construcao-viral/tree/d6454c414503af6b2621079699e83085ded2e73a). Derive five stills backward from the finish. Overlay two fixed landmarks and reject drift in perspective or weather. Animate site → foundation → shell → finishes → reveal as four separate clips. Check tools, workers and material movement at each join. Use five short narration cues, one per state. Save the finished view as a separate cover. Disclose synthetic progress. The 15-second preset gives each transition roughly equal time. Reject implausible speed changes.

## Paper collage

Adapted from [reel-collage-3d](https://github.com/thenecohub/reel-collage-3d/tree/f832b6c2989efad2d8894a5a543eadcf3eaa0106). Lock speech by ear before visual timing. Split long phrases across images without clipping speech. Source each number. Build a still paper field, a halftone subject with a cut edge and a foreground accent. Keep captions fixed. Move near layers more than distant ones around one focal point, then settle. Try a blue accent and skip animated grain. Inspect edges and text on a phone. Render each beat separately.

## Stick figures and explainers

Write a visible problem, an attempt and a changed outcome. Map each spoken verb to a pose and each noun to a prop. Lock limb lengths, ground contacts and screen direction. Block anticipation, contact and recovery before interpolation. Test silhouettes at thumbnail size. Use a diagram when a figure cannot show the evidence. Keep labels clear of joints and preserve a reading hold. Render approved scenes with the chosen engine.

## Local assembly

From motion-video-studio run `python scripts/reel_cut.py plan.json silent.mp4` with FFmpeg and ffprobe on PATH. Example plan with video paths relative to the JSON file:

```json
{"mode":"collage","shots":[{"file":"hook.mp4","end":1.2},{"file":"proof.mp4","end":3.6}]}
```

Use cumulative seconds for collage (maximum 75 frames per shot) and stickman. For construction supply exactly four file objects without end times. Use trimmed, square-pixel clips with measurable video durations. The script retimes entire clips, pads to portrait and discards all audio. Never feed it dialogue or lip sync. Review the silent cut against the narration, then mux the untouched master, add captions and run video QA. Confirm joins, voice tail and safe areas before delivery.

## Optional references by decision

[Ethan](https://x.com/Ethanm876/status/2133591113776967974) and [Pablo](https://x.com/PabloSanjuanYF_/status/2133625464186917306), checked 2026-12-17. Prefer an existing local engine. Check licenses, cost and data handling before adopting another.

| Repository | Source | When to consult |
|---|---|---|
| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | Ethan + Pablo | Direct a narrated sequence and check character continuity across scenes |
| [i-amraj/free_stick_man_video_skill](https://github.com/i-amraj/free_stick_man_video_skill) | Ethan | Build code-only 2D poses when generated assets are unnecessary |
| [atharv01h/Stickman-Studio](https://github.com/atharv01h/Stickman-Studio) | Ethan | Explore a studio workflow for iterating a short scene |
| [krishnagoswami52/stickman-skill](https://github.com/krishnagoswami52/stickman-skill) | Ethan | Compare camera blocking and sound cues against the narration |
| [white-shadow-hash/Stickmen](https://github.com/white-shadow-hash/Stickmen) | Ethan | Separate natural-language planning from Python scene execution |
| [tahiep2012/Stickman-Video](https://github.com/tahiep2012/Stickman-Video) | Ethan | Compare scene breakdowns for a second storyboard pass |
| [XQMecho/huocairen-skill](https://github.com/XQMecho/huocairen-skill) | Ethan | Review multilingual direction before adapting timing to a translation |
| [blixvip/stick](https://github.com/blixvip/stick) | Ethan | Pose keyframes manually and draw corrections over the figure |
| [filippocalippo/StykAnimate-App](https://github.com/filippocalippo/StykAnimate-App) | Ethan | Import authorized Pivot or Stick Nodes projects for revisions |
| [MvRicciutelli/SAM-Stickman-Animation-Maker](https://github.com/MvRicciutelli/SAM-Stickman-Animation-Maker) | Ethan | Correct rig poses frame by frame when interpolation slips |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | Ethan | Synchronize procedural diagrams with narration cues |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | Ethan + Pablo | Build reusable React scenes driven by frame and props |
| [greensock/GSAP](https://github.com/greensock/GSAP) | Ethan | Sequence overlapping DOM transforms with a seekable timeline |
| [juliangarnier/anime](https://github.com/juliangarnier/anime) | Ethan | Stagger SVG strokes and labels in a lightweight web scene |
| [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Ethan + Pablo | Explain a mathematical transformation with precise geometry |
| [pencil2d/pencil](https://github.com/pencil2d/pencil) | Ethan | Draw hand-animated accents on separate frames |
| [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz) | Ethan | Manage a longer drawn sequence with exposure sheets |
| [synfig/synfig](https://github.com/synfig/synfig) | Ethan | Interpolate vector cutouts between authored poses |
| [MvRicciutelli/frameweaver](https://github.com/MvRicciutelli/frameweaver) | Ethan | Unavailable (GitHub 404). Use SAM for manual frame work pending a verified URL |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | Ethan | Probe duration, assemble silent cuts and inspect encoded streams |
| [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | Pablo | Translate an abstract claim into a visual example and payoff. Setup and limits in [engines](engines.md#explainer-video) |
| [BubbleBrainBB/BB-Video](https://github.com/BubbleBrainBB/BB-Video) | Pablo | Plan voice, music and layout together before rendering |
| [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | Pablo | Prototype a single HTML opener with kinetic type |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | Pablo | Choose a chart animation that preserves scale and units |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Pablo | Render an HTML composition after checking deterministic timing |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | Pablo | Excluded locally. Skip Blender and its MCP. Use layered parallax for depth |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | Pablo | Check edit instructions against local FFmpeg output and timing |
| [eat-pray-ai/yutu](https://github.com/eat-pray-ai/yutu) | Pablo | Prepare YouTube metadata for human review. Never upload automatically |
