# Engines and determinism

All three paths work the same way underneath: a real browser opens the composition, the renderer asks for the state at time `t = frame / fps`, captures the frame, and FFmpeg encodes. The only thing that can break that is code that depends on something other than `t`.

## The determinism contract (every engine)

- Every visible property is computed from the requested time. Frame 600 can render without frames 0-599.
- Forbidden while rendering: CSS transitions and keyframes (including Tailwind `transition-*` and `animate-*`), `setTimeout`, `setInterval`, `requestAnimationFrame` as a clock, `Date.now()`, unseeded `Math.random()` (use a seeded generator such as mulberry32, one stable seed per element so moving one object never shakes the others), infinite repeats, physics integrated frame by frame, network fetches during render, shaders or WebGL running on their own clock.
- Anything with its own clock (a motion library, a spinner, a video element, a Lottie file, a shader) gets a frame-driven twin: drive it from `t`, or rebuild it.
- Measure layout once, before building the animation, never inside an update callback.
- Fonts and images are loaded and awaited before the first frame. A fallback font or a missing asset in a frame is a failure, not a draft.
- Pin every dependency version. A changed version can change pixels.

## Choosing the engine

**OpenMotion Studio** manages editable HTML motion projects, their timeline, templates and exports. Its creative specs and reference-analysis methods also work with the existing engines. See [OpenMotion workflows](openmotion.md).

- **Remotion** (React): typed props and Zod schemas, `calculateMetadata`, data-driven series, many formats from one component, a mature render API and Lambda. Licence: free for individuals and small teams (up to three people at the time of writing); larger teams need a paid licence. Check https://www.remotion.dev/license before commercial use. Rules in `remotion.md`.
- **HyperFrames** (HTML + GSAP, Apache 2.0): the brand already lives in HTML/CSS (for example the static pipeline of `social-content-studio`), website capture, transparent overlays, no React or `node_modules`, a built-in checker. It breaks quietly when its contract is broken. Rules in `hyperframes.md`.
- **Plain `seek(t)` renderer** (one HTML file, canvas, SVG or DOM): UI-morph films, kinetic type, abstract and generative pieces, anything where you want full control with no framework.
- **three.js**: 3D inside any of the above.
- **explainer-video** (Three.js and Canvas on a seekable stage, MIT): narrated explainers built around a physical object or a scale comparison, in 16:9 and 9:16 from one file. See [the section below](#explainer-video).
- **Theatre.js** is optional for web or 3D scenes that need visual keyframe and curve editing. Tune the motion in Studio, export the project state as JSON and load it in Core with `getProject(id, { state })`. Set `sheet.sequence.position = t` for each frame, with `t` in seconds. Render the same frame again after seeking to other frames and check that the pixels match. [Theatre.js](https://github.com/theatre-js/theatre) last received a public update in 2024. Core is Apache-2.0 and Studio is AGPL-3.0.
- **Static design that must animate**: a Figma frame or screenshot rebuilt as an exact HTML replica that acts out what it shows, captured deterministically with Playwright's fake clock and encoded with FFmpeg. The `design-to-motion` skill follows this method (MIT, Markdown only). For a website, animate only the visual sections and keep text as real HTML; for a showcase, export MP4 or GIF. It does not suit product interaction motion such as hover, menus or toasts.
- **cinetic** (an agent skill for short launch films, landing loops and logo stings with Remotion or HyperFrames, MIT): a large technique list plus a linter and audits. Its own numbers put a film at roughly 95 minutes and 600k tokens, about three times the same job without it, so use it as a technique list for one short film, not as a default. Its docs target macOS and Linux; on Windows use WSL.
- **Companion skills** that pair with any engine when installed: LottieFiles `motion-design-skill` (timing, easing, choreography; MIT), GreenSock `gsap-skills` (official GSAP usage; MIT), `hyperframes-motion-reel-skill` (reels cut to the music at 60 fps; MIT), and `iart-ai/motion-skills` (MIT, 56 skills in 19 installable packs for Remotion and Manim covering kinetic typography, data-viz, explainers, TikTok/Reels and WebGL). For discovering extra video skills, `zhuyansen/awesome-claude-video-skills` indexes repos with `SAFE`/`CAUTION` security grades (always check the grade and read the code before installing; the determinism contract above still wins). Its own test is a useful brake: in October 2026 Claude Code with no extra skill passed the same four basic checks on a 15 s promo as 16 video skills. Add one only for a look, a workflow or footage handling this package lacks, and compare both renders of the same brief.
- **Blender**: hero-quality 3D, pre-rendered as a clip.
- **Manim**: math and algorithm explainers.
- **EffectCraft** (`storytold/effectcraft`, Apache-2.0 / MIT, pure Rust, macOS/Windows/Linux/browser): open-source motion-graphics and VFX compositor (layers, keyframes, 308 effects, expressions, 3D cameras/lights, render queue) when a project needs heavy compositing beyond browser engines.
- **fframes** (`dmtrKovalenko/fframes`, MIT, Rust): programmatic video framework that renders one SVG tree per frame natively in Rust, much faster than headless-browser engines for vector motion graphics, titles and high-volume renders.
- **RAEA** (`shinyobjectz/raea`, FSL-1.1-ALv2, Rust + Bevy, macOS/Linux/Windows): Render Anything Engine that compiles React and TypeScript into GPU-rendered videos, motion graphics, interactive 3D scenes and playable games, with a manual timeline and frame/3D-pinned review notes that write back to code. Experimental as of 2026-12-06 (the upstream README flags rough edges on Windows and Linux); check FSL-1.1-ALv2 terms before commercial or competing-product use.
- **Bloodshot** (`anomalyco/bloodshot`, MIT, 0.1.0): film studio in code with 3D, simulation, motion, editing and sound, repeatable frame by frame. Ready-made builds cover macOS on Apple silicon and Linux x64; on Windows it must be compiled, so choose another engine there.
- **Real-ESRGAN** (`xinntao/Real-ESRGAN`, BSD-3-Clause): optional local upscaler for restoring low-resolution frames or assets before final compositing.
- **OpenDesign** (`nexu-io/open-design`, Apache-2.0, local-first): optional collaborative AI design workspace for iterating motion, prototypes and feedback on one shared design system.
- **Notable open patterns (check licences before reusing code):** *Huashu Motion* (MIT) adds a browser point-at-the-frame feedback loop (click one element/frame to change only that part) plus composed music for launch films; *OneTake* and *Anything2Explainer* (both **PolyForm Noncommercial**; do not use upstream code commercially without a licence) contribute two transferable patterns: a single continuous camera take where each beat grows out of the previous one with boundary-continuity checks, and a dark-canvas narrated explainer with a chapter progress bar and local TTS (e.g. Kokoro) in Remotion.

## explainer-video

[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) (reviewed at `be559f9`) saves building a stage, a frame renderer, sound effects and a mix. It does not save directing: its styles are finished demo films, not templates with parameters, so a new film needs its own scene code. Borrow the runtime; do not reskin a demo or copy the look of a channel it imitates.

1. Clone it outside the project (about 420 MB, or 19 MB with a sparse checkout of `core styles skills`) and run `npm ci --ignore-scripts`. It uses an installed Chrome, FFmpeg, and Python with NumPy, SciPy and Pillow. Point `EXPLAINER_PYTHON` at that Python. Tested on Windows.
2. Write the film as one HTML page on `ExplainerStage`, with timing read from a cue file. Before calling `renderToStage`, set `st.w = st.width = W` and `st.h = st.height = H`: the stage does not define them at that commit, so 9:16 scenes would render on a 1920x1080 canvas. Draw titles after the 3D pass, or it covers them.
3. **Voice: do not use the default for commercial work.** `build-film.mjs` narrates with `edge-tts`, which calls an online Microsoft Edge voice service without a published permission for commercial use, and has no Spanish preset. Use the user's own voice, a local model with a commercial licence (Kokoro, Chatterbox) or a paid API. Mix it with `mix_master.py --voice voice.wav --voice-offset 0 --events-json events.json --duration <s> --out mix.wav`, then `render-video.mjs film.html --aspect 9:16 --audio mix.wav --out raw.mp4`. The `openspeaker` narrator is a paid service.
4. Convert the render. It comes out as full-range `yuvj420p` with BT.601 color:

```bash
ffmpeg -i raw.mp4 -vf "scale=in_range=full:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709" -c:v libx264 -crf 18 -c:a copy -movflags +faststart final.mp4
```

5. Run `video_qa.py` and look at the frames. The repository's `readcheck.mjs` only samples a few instants of registered text: it passes titles hidden behind 3D and cropped objects, and can flag two lines that do not touch.

For YouTube, a series that repeats one template under a synthetic voice can fall under the [inauthentic content policy](https://support.google.com/youtube/answer/1311392) and lose monetization. Give each film its own idea, script and visual device, and tell the user about this risk before planning a series.

## A plain seek(t) renderer

1. The page exposes `window.seek(t)` that draws the full state at time `t` and resolves when drawn, and `window.ready` that resolves after fonts and assets load.
2. A Node script with Playwright opens the page at the exact output size (`deviceScaleFactor: 1`), awaits `ready`, then for each frame calls `seek(frame / fps)` and captures a PNG (canvas `toDataURL` or a page screenshot).
3. Stream frames to FFmpeg instead of writing thousands of PNGs, unless you need them for debugging:

```bash
ffmpeg -f image2pipe -framerate 60 -i - -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart out.mp4
```

4. Motion blur: render at 4x the output rate (240 fps for 60) and average groups of four:

```bash
ffmpeg -framerate 240 -i frames/%06d.png -vf "tmix=frames=4:weights='1 1 1 1',select='not(mod(n+1\,4))',setpts=N/(60*TB)" -r 60 -c:v libx264 -pix_fmt yuv420p -crf 18 out.mp4
```

Rendering at 240 fps takes about 10 minutes per 50 s on a laptop; run it in the background. For a cheaper social cut, render 60 fps directly with per-element blur on fast moves.

5. Some animators render detail at 120 fps and convert to 30 fps for smoother fast motion; the 4x sub-frame method is the controlled version of the same idea.

### Browser gotchas

- `backdrop-filter` combined with displacement filters misbehaves: clone the scene into a layer instead.
- A color flood needs overscale (the shape larger than the frame) and about 0.3 s, or its edges show.
- `visibility: visible` on a child leaks through a hidden parent.
- A simple static file server may not support range requests, so `<video>` cannot seek: load video as a blob URL or use the engine's media component.
- Dashed CSS borders crawl when a box resizes: draw dashes as SVG strokes at a fixed pitch.
- `will-change` on a camera-scaled layer blurs text.
- Heavy CSS (large blurs, `backdrop-filter`, many shadows) is the main render cost. Supply images near delivery size.

## HEVC footage in browser engines

Chrome often cannot preview H.265 outside Apple platforms, so a clip can show black or frozen while editing. Probe local footage with `ffprobe -v error -select_streams v:0 -show_entries stream=codec_name -of csv=p=0 clip.mp4`; for `hevc`, make an H.264 proxy for preview (`ffmpeg -i in.mp4 -c:v libx264 -crf 18 -pix_fmt yuv420p proxy.mp4`) and keep the original for the final render if the engine decodes it.

## Color range trap

Many browser-to-FFmpeg pipelines produce limited-range BT.601 frames without tags. Treating them as full range lifts `#0a0a0a` to about `#171717`. Convert once and tag the output:

```bash
-vf "scale=in_range=tv:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709" -x264-params colorprim=bt709:transfer=bt709:colormatrix=bt709
```

Tag through `-x264-params` (or the encoder's equivalent): on FFmpeg 7.1 and later, output `-colorspace` flags can insert an automatic scale filter that corrupts untagged input.

Then decode frame 0 and check the background is within ±2 of the brand value. Fix the filter, never the brand tokens. Use hex for colors that animate; some interpolators cannot parse `color-mix()`.

## three.js

- Optional up-to-date reference pack: `CloudAI-X/threejs-skills` (MIT, 13 skills covering modern Three.js scenes, lighting, shaders, glTF loading and performance) to avoid outdated Three.js APIs.
- If an imported GLB is too large or slow to load, keep the original and make an optimized copy. Compare file sizes and inspect the copy in the exact video renderer. Check materials, textures, transparency and one full animation loop before replacing the asset. [glTF Transform](https://github.com/donmccurdy/glTF-Transform) is an optional MIT-licensed tool for this step.
- Drive every rotation, position and camera from `t`. In React Three Fiber inside Remotion, `useFrame` is forbidden.
- Name the camera move (one eased move per shot, never reversing), one key light (and a rim light if needed), the materials (PBR, or toon with a 3-4 band ramp plus an edge outline), post effects (depth of field, bloom kept subtle).
- Many repeated objects: `InstancedMesh`.
- WebGL in headless Chrome may need ANGLE (`--gl=angle` in Remotion).

## Blender

- Worth it for product and object hero shots, logo extrusion, device mockups, abstract looping backgrounds, explainers needing real lighting and camera moves. Not worth it for text and chart reels, talking heads, or variants with changing copy.
- For a recurring brand mascot, build and rig the character once in Blender with Python. Reuse the model, rig, materials and lit base scene across episodes. Script each shot's poses, timing and camera separately, then finish the edit and sound in post.
- For character shots, use the draft approval below as a dedicated shot review. Play a low-resolution preview to check pose readability, timing, hand and foot contacts, and framing. Approve it before rendering at final settings. The Octet case study reports about 90 minutes to build, review, revise and render a five-second shot, with about 15 minutes of GPU rendering on an RTX 3070. Time a representative shot on your own hardware. [Blender Procedural Animation Skill](https://github.com/remi-kailli/blender-procedural-animation-skill#results-the-octet-film) documents the example. Its [licence](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/main/LICENSE) applies MIT to the code, skills and docs and reserves the brand and media assets.
- Safest integration: pre-render the Blender shot (PNG sequence, or ProRes 4444 for alpha) and place it as a layer in Remotion or HyperFrames, so copy and CTA stay parametrized. The alternative is exporting glTF and animating it in three.js from `t`.
- Reproducible headless recipe (optional): start from a shot script fixing orientation, camera, scene, lighting and timing; capture HTML screens separately and apply them as textures; approve a draft via contact sheets before final render; output frame sequences so renders can resume; composite titles and audio in a separate post pass so copy or sound changes never force a 3D re-render. A characterless variant works well for physical spaces or product objects. Validate with a short local 5–10 s test using synthetic assets first, check native Windows compatibility (many community kits assume macOS/Linux/WSL), and confirm an explicit licence before reusing external kit code or assets.
- Blender MCP (`mcp-for-blender`) lets an agent build and edit scenes and look at the viewport, which is its best feature. Risks: it runs arbitrary Python with no sandbox and its local socket has no authentication. Save work first, enable its safe mode, keep telemetry off if the user prefers, and treat generated 3D models as dense meshes that need cleanup. Asset sources: Poly Haven is CC0; Sketchfab and others vary, so check each licence. Model generators upload content and cost money: ask first. `CLI-Anything` (HKUDS) wraps software that exposes code, an API or scripting (Blender, GIMP, Audacity, Inkscape) as an agent-usable CLI; try it on a throwaway project, only with a concrete need and after checking its licence. It does not make closed software scriptable.

### Cloud GPU and render-farm rendering

Render approved shots remotely when the local GPU is too slow or the machine needs to stay free.

- **Free community farm.** [SheepIt](https://www.sheepit-renderfarm.com/faq) uses points earned by contributing render time. Community workers process the scene. Keep confidential and NDA assets off the service.
- **On-demand GPU.** Use [RunPod](https://www.runpod.io/pricing) or [Vast.ai](https://vast.ai/pricing) for a GPU instance, or [Modal](https://modal.com/pricing) for a containerized job. Check live availability, VRAM and the per-second or hourly rate for cards such as the RTX 4090, L40S and A100. Pin Blender and add-ons in your own environment. Use an approved provider and private storage under your own account for confidential work, and check host access and client terms before uploading.
- **Managed Blender farm.** [GarageFarm](https://garagefarm.net/documentation/blender), [Concierge Render](https://docs.conciergerender.com/concierge-quick-start/getting-started) and [Fox Renderfarm](https://www.foxrenderfarm.com/blender-render-farm.html) handle the workers and accept jobs through a web or desktop workflow. Confirm support for your Blender build, renderer and add-ons before submitting.

**Prepare a portable scene.** In Blender, use File > External Data > Pack Resources and save the file. Bundle anything Blender cannot pack, such as external video files and simulation caches, under relative paths. Pin the same Blender patch version and add-ons used for the approved preview. Reopen the bundle from a clean folder and test a frame before uploading.

**Render and resume.** Use a numbered PNG or OpenEXR sequence. Encode MP4 after all frames are back. For a self-managed Cycles worker, set the frame range and select a supported GPU backend in the [Blender CLI](https://docs.blender.org/manual/en/4.5/advanced/command_line/arguments.html).

```sh
blender -b scene.blend -E CYCLES -o //frames/frame_#### -F PNG -x 1 -s 1 -e 150 -a -- --cycles-device OPTIX
```

Use `CUDA` if the rented NVIDIA GPU or driver does not support OptiX. Sync completed frames to persistent storage during rendering, especially on spot or preemptible workers. After an interruption, check the sequence for missing or unreadable files and rerun only those frames or ranges.

**Control spend.** Ask the user before provisioning any paid GPU or submitting a paid farm job, including the benchmark. Keep keys in the configured secret store, out of the repo and chat. Time 3 to 5 representative frames at final settings, including the heaviest shot. Estimate GPU cost as average seconds per frame times frame count times the per-second rate. Add setup time, storage and transfer fees. Set a hard spend cap and a maximum runtime that fits it before launching the full range. If the provider lacks a hard cap, enforce the cutoff with an independent watchdog. Test the cutoff and cleanup on an isolated job. Automatically terminate the pod or stop the job as soon as the frame sync is verified. A running rental bills while idle, and retained storage can still incur charges.

## Lottie

Play a Lottie file frame-accurately from `t` (Remotion has `@remotion/lottie`; HyperFrames has an adapter). Never autoplay it.

## Generated imagery and video

Image or video models (directly, through ComfyUI, or through an aggregator API) are not deterministic: treat their outputs as fixed assets, generated once, approved, stored and credited. Show the cost before any paid run. Never use generated images to show a product capability that does not exist.
