# Playbook by video type

Distilled from about 700 published prompts for code-made videos and their results, plus the product-film and HyperFrames workflows. The pattern behind the strong ones is the same everywhere: format fixed first, one formal idea, a beat grid, a closed content deck, a palette in hex, a banned list, deterministic rendering, and a look at the frames before the final render. The weak ones are adjectives ("make it the best of the best") with no duration, no format and no facts.

## Pick the tool

| Video type | Default tool | Why | Watch out |
|---|---|---|---|
| Product launch, ad or promo with real assets | Remotion, or HyperFrames when the brand already lives in HTML/CSS | Real screenshots, brand tokens, typed props, format variants | Licence for Remotion; forbid invented stats |
| UI-morph film, app promo | One HTML file driven by `seek(t)` (DOM + SVG + canvas), closed-form springs, headless Chrome + FFmpeg | Pure-function frames, easy beat grid, sub-frame motion blur | Browser quirks (see `engines.md`) |
| Kinetic typography, lyric video | Canvas or SVG with GSAP stagger; Remotion when captions dominate | Glyph-level control | Closed copy deck, a role per word |
| Explainer, 2D concept | SVG + GSAP timeline, or canvas | Crisp diagrams, scrubbable | Simulate the real process instead of drawing a picture of it |
| Explainer, physical object | three.js with an exploded view and labels; explainer-video when it is narrated and needs both 16:9 and 9:16 | Part-by-part reveal | Drive everything from time; no `useFrame` clocks. Voice and template limits of explainer-video in `engines.md` |
| Abstract or music-driven motion | Canvas 2D, SVG + GSAP or GLSL; beat analysis with librosa | Particles, morphs, shader fields | Every sound maps to a visible movement |
| 3D scene, logo or product hero | three.js; Blender pre-render for hero quality | PBR, camera choreography | One eased camera move per shot; heavy renders |
| Data story | Canvas or SVG; Remotion for series with props | Direct control | Real data only; numbers end on true values |
| Math or algorithm explainer | Manim (Python) | Equations and geometric proofs | Rarely needed for social |
| Animation already made in After Effects | Lottie, played frame-accurately inside the engine | Reuses designer files | Seek it from time, never autoplay |
| Overlay for another editor | Remotion or HyperFrames with alpha (ProRes 4444 or WebM VP9) | Transparent layer | Check the last frame and edges on the real background |
| Captions on a talking head | `footage-edit-studio`, with this skill only for the animated caption layer | | |

Pick one engine per piece and write the reason in the spec. Do not install two engines for one film.

Other useful pieces, only when the film needs them: Motion Canvas (code-first animation with its own editor), anime.js or Motion (timeline and UI choreography inside a page), three-gpu-pathtracer (photoreal lighting for stills or slow shots), postprocessing (bloom, depth of field, grading in three.js; use with restraint), three.quarks (particle VFX), Jolt Physics (rigid and soft bodies, baked to keyframes before rendering), Tweakpane (live controls while designing, removed before render), ComfyUI (node-based image or video generation; breaks determinism, so treat outputs as fixed assets), Natron (node compositing of rendered layers).

## Types

### Product launch, ad, promo

- Input: the product's site, real screenshots or recordings, logo files, brand tokens, approved claims, 2-4 features.
- Structure: hook, tension, reveal, proof (one verb per scene), payoff on the drop, claim, end card with CTA (see `story-and-spec.md`).
- Show the workspace, isolate the action at 1.6-2x (text at least 28 px after the push), return the result to its place. No camera move over a frozen screenshot pretending to be an action.
- 15-35 s for social; 9:16, 1:1 and 16:9 versions recomposed, not cropped.
- Launch film: say what it is within 3 s ("[Product] is a [category] for [audience]" or "[Product] turns [input] into [output]"), then 3-5 capability beats with one concrete verb each, then the product name with one direct action (URL, repo or install command).
- Release update film: product name and version by 3 s, one beat per change shown as a real UI moment, then an end card.

### Paired comparison (without / with)

- Show both versions at once with the same geometry, content, color and input. Change one variable and label it. If the improved side also gets better copy or lighting, the comparison proves nothing.
- One example per beat: name it, act it on both sides, repeat the gesture once, move on. Allow 5-6 s per example with narration. Keep a counter ("03 / 11") when the number was promised.
- Close with a fast recap of the same examples and one line stating what stayed identical, then hold the index long enough to save.

### Counted checklist

- Give every item its own demonstration of the consequence, not an icon: the cart going negative says more than "validate quantities". Narrated items run 2-3 s; items that need reading get longer.
- Let finished items collect into a compact index so a late viewer can catch up. A running meter (a bill that falls, a score that drains) can carry the thread; label invented figures as an example on screen.
- A full list shown at once with no voice only works as a screenshot. Hold it for the reading time or make it a carousel.
- Group a long list by theme. Past about 12 items, consider a series.
- For tools or repositories, keep number, category, name, demo and command in the same slots on every item, with one progress segment per item. Show the project's own output and label its source; mark anything rebuilt as a recreation. State price and license as the project publishes them. End on all names with the command or where to find it, held long enough to capture.

### Specimen sheet (many small variants in one frame)

- One silent grid of 6 to 36 labelled variants of the same thing (loaders, counters, tab bars), on one background, one accent and one cell size. It works because people save it, so the end frame must be useful as a still.
- Give each cell its own short loop, but light up one cell or row at a time in reading order. Thirty cells moving at full strength give the eye nowhere to land.
- Every variant acts on the same sample content so only the treatment differs. Check that the smallest label reads on a phone; past about 16 cells in 9:16, split into parts.
- 12 to 25 s, with every loop closing on the final frame.

### Cost or system explainer

- Give each option one object and one color for the whole piece. Expressions or small characters can carry the reaction, while the mechanism stays accurate.
- Turn the invisible variable into something that moves: a meter for downloads, a bar for quota, lights for a server that sleeps. Tie its speed to the figures in the script.
- Compare the same usage, period and unit. Keep both bars on one scale and print the assumption ("1 TB a month, no cache"). Date the price and keep its source.
- Include the case where the other option wins, then end with a rule for choosing.
- Mark recreated interfaces, sample invoices and invented businesses as examples for as long as they are visible.

### Native conversation ad (iMessage, Notes, chat UI)

- 8-14 bubbles, 0.6-1.2 s between sends. Typing animates at 12-15 characters per second with about 30% random jitter, from a seeded generator.
- The typing indicator is silent; sounds only on send and on receive, from CC0 or licensed recordings.
- In FFmpeg, mix with `amix=inputs=2:normalize=0` followed by `alimiter` so overlapping sounds do not pump the level.

### UI-morph film

- One concept line: "one shape keeps morphing into every UI state".
- 8-12 UI states, one accent, one canvas color, a camera that zooms so each state fills the frame (the cursor scales with it).
- Beat grid at about 120 BPM with something happening on every beat; content enters after its container starts morphing and leaves before the next morph, so text never overlaps.
- The accent element travels between states instead of fading.
- Banned by default: crossfades, blur-ins, particles, glows, 3D flips, bouncy easing, holds over 1 s.
- 14-30 s; loops when last frame equals first.

### Explainer

- A curiosity hook, one counter-intuitive point, a real analogy, real numbers with honest uncertainty, the audience level stated.
- Simulate the real process ("the random walk is an actual random walk") rather than drawing it.
- One strong formal idea per scene; three ideas at most for a social cut; captions taken from the source text.
- When a finding comes from a document, show the relevant excerpt beside it. Highlight the supporting line as the finding appears and hold both long enough to read at delivery size. Inspired by [video-shotcraft (Apache-2.0)](https://github.com/Vincentwei1021/video-shotcraft/blob/4f563b92a0faa6d401ed67249c369609cc304c60/LICENSE).
- Ground first: a person and a question, then the device enters inside that world.
- 20-60 s for social, longer for YouTube with voice-over.

### Animated what-if short

- Stage original flat characters in a simple 3D set. Use depth for reveals and give the camera a clear subject in each shot.
- In three.js and Remotion, put each original 2D character on an upright plane facing the camera. Light it with the scene and add a contact shadow at its feet. Keep the drawn outline on the plane, and outline the set geometry in a separate pass before depth of field. Adapted from [claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts/blob/e3b817b6afc6cd413466d43f11ba31209e034bbf/README.md#license) (MIT for code and docs, reference frames for study only).
- Open on an unexpected action. Establish why the characters doubt it, jump forward as the consequences grow, then show the result in close-up. Write the last line so the opening plays naturally after it. Verify historical claims and label imagined premises.
- For a brisk narrated cut, try 200-210 words per minute and groups of one to three caption words around 70% of the way down the frame. Check on a phone with platform controls visible. Slow the read when the audience needs time to follow the idea.
- [Stickman Story Studio demo](https://theoardley.orderly-oak.workers.dev/r/stickman-whatif-studio/) is a format reference.

### Kinetic typography

- Exact text in exact order, understandable without audio.
- Named type roles (a voice for speech, a heavy face for load-bearing words, a mono for gauges) and hex colors.
- One metaphor for the whole film; a role per word (this word repels, that one flattens).
- 3-7 English words (4-12 CJK characters) per scene.

### 3D scene, logo, product hero

- Name the camera (one eased move per shot, never reversing), one key light, the materials, the post effects, and the timeline in seconds.
- Prefer procedural geometry or licensed models; generated models need cleanup.
- 20 s or less for a logo or ad.
- **Exploded-view reveal.** In one continuous take, show the whole product, move in on one or two functional details and show one action the product performs. Pull back to the opening wide frame, separate the subassemblies and bring them back together for the closing shot. Before the final render, check that parts never intersect during separation and that the entire wide composition fits each delivery aspect ratio. Inspired by [Ann Nguyen's anatomy-reveal-skill](https://github.com/annnguyentt/anatomy-reveal-skill) (MIT).

### Data story

- One number at a time. Build a chart in reading order: frame, axis, reference, data, annotation on the mark itself. Highlight one series, grey the rest, no legend.
- Counters run 1.2-1.6 s then hold, with tabular figures, and end on the sourced value.
- Interpolate only sourced data; motion is not permission to invent a series.

### Music-driven or abstract (including beat / hype edits)

- State what is audible when, and map every sound to a visible movement.
- Beats, drops and silences come from analysis of the real track (`beats.json`), never typed in.
- **Beat edit / hype edit (no narration):** fast music-driven social cut locked to bass hits, drops and brief silences, pairing giant word slams, camera pulse/whip and crisp cutaways with zero voice-over. Great for teasers, product hype or trend-driven Reels/TikTok/X posts.

### Process, recipe, how-to

- Step by step with the measurements shown on screen; one step per beat or per scene.

### Repurposing

- Article to a 25 s explainer at 1080x1350, video to a 15 s vertical ad, one film to landscape and portrait: recompose per format with the same story and timings.

## Prompting another model or a sub-agent

When you hand a film to another agent, write the brief in blocks: `<inputs>` (assets, facts, what to ask for, defaults if skipped), `<direction>` (concept line, look, camera, banned list), `<structure>` (beat grid and scenes), `<build>` (determinism rules, render path), `<gotchas>` (known pitfalls), `<start>` (show the beat map and four stills before the full build).
