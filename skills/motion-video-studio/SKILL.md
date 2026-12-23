---
name: motion-video-studio
description: Use when the user wants a video made from code for social media or a website (reels, launch films, ads, explainers, UI animations, kinetic typography, data stories, logo reveals, captions or 3D shots), a reference-led reconstruction, an editable video template or work in OpenMotion. Covers Motion.md, story, spec, motion craft, sound, variants, rendering and frame-by-frame review with Remotion, HyperFrames, OpenMotion, HTML/canvas or three.js. For cutting existing footage use footage-edit-studio. For static posts use social-content-studio.
metadata:
  version: "2.26.0"
  author: Pacheche
  source: https://github.com/Pacheche/social-content-studio
---

# Motion Video Studio

A code-made video is a programmable animation: every frame is computed from time, so copy, color, timing and format can change without regenerating anything. That is the advantage. Use it, and do not waste it on a film that looks like every other generated video.

Good motion is not effects. It is one idea, a clear order of things to understand, timing that leaves time to read, sound that lands on what moves, and a review of the real frames. You build all of it yourself: write the code, render, look, fix. Ask the user only for what the material cannot tell you.

## Setup

On first use, run `python <skill>/scripts/setup_deps.py` (`python3` on macOS and Linux). It installs what this skill needs and is missing (FFmpeg and Node.js 22 or newer (Remotion and HyperFrames run through npx)) with the system package manager (winget, Chocolatey or Scoop; Homebrew; apt, dnf, pacman or zypper) and pip, then reports what is present. Optional tools install only when a task needs them, with `--with <name>`: Playwright, OpenCV, Blender (~400 MB), gifski. Ask before a download over 1 GB. Run it again with `--check` when a tool fails. If Python itself is missing, install it first (`winget install Python.Python.3.12`, `brew install python`, or the distribution's `python3` package). The script's report is the evidence of what is installed; a tool named in this skill is not.

## How to use this skill

Paths are relative to this skill's folder. Load references on demand.

| Step | Read |
|---|---|
| Story, spec, banned defaults, beat grid, studying a reference video | `references/story-and-spec.md` |
| Scripted shorts, chaptered films, animatics, music videos or a focused timecoded draft review | `references/cinecode.md` |
| OpenMotion, Motion.md, recreating a reference, adapting templates or delivering a reusable project | `references/openmotion.md` |
| What works for each video type, and which tool | `references/playbook-by-type.md` |
| Easing, durations, choreography, text, transitions, cursor, captions, vertical | `references/motion-craft.md` |
| A named visual style as numbers (swiss, keynote, whiteboard, captions), motion brief shape | `references/style-grammars.md` |
| Mixed-engine shots, 3D, physics, effects or music and word cues | `references/shot-tools.md` |
| Determinism and the engine you picked | `references/engines.md`, plus `references/remotion.md` or `references/hyperframes.md` |
| Parametrized series of variants from an approved component catalog (json-render + Remotion) | `references/parametrized-series.md`, `references/remotion.md` |
| Music, sound effects, voice, loudness | `references/sound.md` |
| Checks, review, render settings, platform specs, variants | `references/review-and-delivery.md` |

Writing copy, captions or a post to go with the video: if `social-content-studio` is installed, use its strategy and voice references. Cutting existing footage or long videos into clips: use `footage-edit-studio`. Generated images, clips, voice-over or music to use as layers: `generative-media-studio`. An animated GIF or sticker from a render: the GIF and sticker recipes in `social-content-studio`'s formats reference.

For a product launch from code, a URL or a recording, use [product launch](references/product-launch.md) for the storyboard, optional music analysis and share copy.

## Workflow

Choose [HyperFrames](https://github.com/heygen-com/hyperframes) for timed HTML, [Manim](https://github.com/ManimCommunity/manim) for mathematical diagrams or [Three.js](https://github.com/mrdoob/three.js) for camera depth. Sample the same frame twice to check deterministic motion. Keep [Blender MCP](https://github.com/ahujasid/mcp-for-blender) opt-in only.

For construction reveals, paper collage, stick figures or illustrated explainers, use [reel direction and assembly](references/reel-direction.md) for shot design, engine selection and frame-accurate silent cuts.

1. **Guided brief (never guess on a thin prompt).** Get what the video must make someone understand or do, where it plays (Reels/Shorts/TikTok, feed muted, landing loop, launch with sound), length, formats, the real assets (product, screenshots, logo, fonts, brand tokens, music) and approved claims. Read the project first. Whenever key details are missing or the prompt is vague ("make a video showing X"), stop and ask **at most 4 plain-language questions with numbered choices and one (Recommended) option** so even non-technical users get a personalized, engaging film:
   - Propose **3 to 4 distinct approaches** across format and methodology (e.g., kinetic UI demo in Remotion/HyperFrames, narrated reel synced to voice timestamps, mascot/carrier launch film, headless 3D/Blender hero, or reusable template) and recommend one.
   - **Proactively suggest audio for every Reel or social video (free options first):** ask if they want (1) free royalty-free music + subtle SFX on visual hits (Openverse/Mixkit/own track, **Recommended** when no voice is planned), (2) voice-over (their own voice note or free local TTS like Kokoro/Chatterbox/VoiceStudio) + ducked free music (**Recommended** for explainers and stories), (3) timed for native Instagram/TikTok audio, or (4) intentionally silent. Never ship a silent Reel without explicit confirmation.
   - Share a short second-by-second hook + beat outline in plain words before coding so the user can steer it early. Skip waiting only if the user explicitly said "just decide and build it".
2. **Story.** One thing, one viewer doing one task, one real fact that travels from hook to payoff. For anything over about 15 seconds, write three storylines that are three different films (different device and form), recommend one, and let the user pick unless they said to decide alone.
3. **Spec.** Fill the spec header and turn every adjective into a number: duration to 0.01 s, size, fps, formats, loop, works muted, palette in hex, type roles, the beat grid, the shots and a `BANNED` list. Text on screen and numbers come only from a closed content deck and a facts file. If an asset or fact is missing, stop and ask; when running unattended, report it instead of faking it.
4. **Stills gate.** Before building the whole film, show the beat map and three or four stills: the first frame, one feature scene and the strongest moment. People answer pictures faster than questions. Skip the wait only when the user said "just do it"; then still render the stills and check them yourself.
5. **Build.** Pick the engine with `references/playbook-by-type.md` and follow `references/engines.md`. Use the operation-specific path in `references/openmotion.md` when the brief calls for it. Every frame is a pure function of time. Timing lives in data (cues on the beat grid), never in literal frame numbers scattered through scenes.
6. **Sound.** Unless the film must be silent, give it a bed and effects on visible causes, derived from the cue list, mixed and measured (`references/sound.md`). Silent-first still applies: the film must read with the sound off.
7. **Check and review.** Run `scripts/video_qa.py` on the render, then look at the frames: contact sheet, seam strips around every cut, phone-size frames, full-size crops of text. Write findings as P0/P1/P2 with the exact change. Fix P0 and the worthwhile P1, re-render only what changed.
8. **Deliver.** Render the finals, verify them again, keep every version (`v1`, `v2`), and write `REVIEW.md`: the creative calls, what was measured, what was looked at, what was not checked, the weakest shot and the warnings kept on purpose.

## Rules that do not bend

- **Never ship a PowerPoint slideshow disguised as a video.** Centered titles fading in and out on flat backgrounds with no visual hook, no pacing and no sound fail on social feeds. Open Frame 0 with an immediate visual hook or tension, change the visual beat every 2 to 4 seconds, transition through an object already on screen instead of flat slide cuts, and land on a real payoff.
- **Every frame is a function of time.** No CSS transitions or keyframes, no timers, no `Date.now()`, no unseeded random, no state carried between frames, no library running its own clock. If a library has its own clock, drive it from time or rebuild the effect.
- **Real product, real data.** Show what the product really does, with its real screens, logo and facts. Never redraw a logo, never invent a number, a customer or a quote. A missing screen becomes a labeled gap or a question, not a fake.
- **One idea per film, one lead per moment.** If two things compete, one waits or goes.
- **Time to read.** A line holds at least 0.5 s plus 0.3 s per word. Motion is short; holds are generous.
- **The brand wins over the defaults here.** Values in these references are starting points from a small set of films. A brand that is playful may bounce; one that is quiet may not. Write the choice and the reason in the spec.
- **Measure, never guess.** Positions from the DOM, beats from the audio, colors from decoded frames, loudness from a meter. Never say a sound fits or a frame is clean without having measured or looked.
- **Do not claim done without looking at the render.** A statement like "the animation looks great" means nothing until the frames were inspected.
- **Ask before anything outward.** Publishing, uploading, paid generation, cloud render, accounts and API keys need the user's yes for that action. Keys come from the environment, never from the chat.
- **Check licences.** Engine licences (Remotion's is free only for small teams), music, sound effects, fonts and footage. Log every source in `CREDITS.md`.

## The template test

Cover the logo. If this could be a competitor's launch video with the name swapped, it is not done: the story, the real screens and the one formal idea must belong to this product.
