# Story and spec

Most generated videos fail before the first frame: the brief was adjectives, nobody decided what the viewer should understand, and the model filled the gaps with its defaults. This file turns a brief into a film someone can check.

## The core

Write these four lines before anything else:

- **One thing.** The single idea the film leaves behind.
- **One viewer, one task.** Who is watching and what they are trying to do when they meet the product.
- **One real fact.** A real number, screen, result or quote that travels from the hook to the payoff.
- **One formal idea.** The visual rule the whole film obeys: "one shape keeps morphing into every UI state", "the sentence's baseline is a trajectory", "everything happens inside one window".

If you cannot write the one thing, ask. If there is no real fact, the film is an announcement; say so and keep it short.

## Three storylines, then one

For a film over about 15 seconds, write three storylines that are three different films, not three versions of the same cuts. Vary the device and the form. Put a bold one among them, recommend one first, save them in `STORYLINES.md` and let the user pick.

**Devices** (what carries the meaning): a moment in someone's day; a character does the work; the feature itself is the hook; the result comes first; one object travels across apps; life before and after; the type carries the argument; a number lands; a question with its input; the object is the explanation.

**Forms** (how it is shot): one continuous take; an object-to-object chain; an endless zoom; a flight through one world; cuts on the beat; match cuts; a split screen that becomes one; one frame that rebuilds itself.

If all three storylines are plain cuts between slides, the forms were not tried.

## Study a reference

When the user names a film or reel they want to match, study it before writing the storylines. Download a public video with `python -m yt_dlp -o ref.mp4 <url>` (optional dependency `yt-dlp`), then pull one frame every half second and the cut times:

```bash
ffmpeg -i ref.mp4 -vf fps=2,scale=480:-1,tile=6x5 ref-sheet-%02d.png
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
```

Write down what you can measure: shots per 10 s, the median shot length, how long text holds, the type sizes and how text enters, the camera moves and where the cuts land against the music. Turn that into numbers for the spec. Take the technique, never the content: do not reuse its footage, music, copy or characters, and do not re-upload it.

## Structures by length

For scripted shorts, chaptered films or a song that sets the structure, use [film planning and review](cinecode.md) to choose the level of preproduction and test the sequence in an animatic.

Plan in bars, not seconds, when there is music; for a silent film pick 120 BPM anyway (beat 0.5 s, bar 2 s). Film length is a whole number of bars; scene boundaries land on bars.

**6-15 s (feed ad, hook clip):** hook with the payoff visible, one proof, CTA. Something moves in the first frame.

**20-35 s (launch, product reel):** shares of the runtime that work as a start:

| Part | Share | Notes |
|---|---|---|
| Hook | ~8% | Frame 0 is the thumbnail: a face, a result or a bold line, never black or a logo |
| Tension | ~12% | The old way failing, on screen |
| Reveal | ~8% | Product or title at about 20-30% of the runtime |
| Proof | ~36% | 3-6 verbs, one per scene, real UI moving |
| Payoff | ~20% | Lands once, at 60-80% of the runtime, on the music's drop |
| Claim | ~8% | One line |
| End card | ~8% | Holds 2-3 s; the logo lands here, performed, not faded in |

**30-60 s with a song (bar budgets):** opening 1-2 bars, punchline 1-1.5, feature scene 2-4, proof 1.5-2.5, ending 2. Cut a slow music intro.

**60 s, narrated:** a starting shape for a single idea. Compare the retention curve with the account's other videos before reusing it.

| Seconds | Job |
|---|---|
| 0-3 | An image or line that breaks the expected, then the concrete promise |
| 3-8 | First proof, and a question left open |
| 8-15 | Only the context the viewer needs |
| 15-43 | The substance in examples, each one raising the stakes of the last |
| 43-53 | The promise from second 3 is kept, on screen |
| 53-60 | A close that leads back into the opening |

**Loop (landing page):** the last frame equals the first. Verify it by decoding both.

## Hook

- Frame 0 already shows what the film is about. A change or a question in the first beat.
- Assume sound is off: the hook must read from the picture and the words on screen.
- The first two seconds are the densest; the payoff comes before the viewer would swipe.
- Retention in short-form scripts: skip filler intros and land the first concrete fact or visual proof early (within roughly 10-14 s), explain the core mechanism before giving an example, and close with a specific share/reply CTA (send to someone, comment a keyword, or take one concrete step) instead of a generic sign-off.
- No evidence from controlled studies backs an exact hook length; treat "first 1-3 s" as practice, not law.

## Voice-over films

- Before any recording, estimate speech at about 2.5 words per second: roughly 0.1 s plus 0.04 s per letter for each word, plus 0.17 s per comma and 0.38 s per sentence end. Replace the estimate with the measured audio as soon as it exists.
- Word budgets as a start: 30-45 s takes 5-6 blocks and 80-110 words; 60-90 s takes 7-9 blocks and 160-220 words; 2-3 min takes 12-18 blocks and 300-450 words. A block lasts 3-10 s, ideally 5-7.
- The picture shows what the voice says at that moment, because nobody reads one thing while hearing another. Outside captions, keep about 4 words or fewer on screen, and never large text that repeats the voice or the captions: it is the same information a third time. For each spoken section ask how to make the idea visual instead of writing it big.
- Talking-head reel: animation on top and the speaker below as the default layout, full screen only for sections that earn it.
- **High-energy narrated reels (two-pass reference + millisecond sync):** when dissecting a fast reference reel, run a macro pass first (scenes, palette, transitions) and then a frame-by-frame pass to measure exact entry timings (e.g., how many frames a word or number takes to land). Generate voice-over with word-level millisecond timestamps (ElevenLabs or local Whisper alignment) so numbers, charts and visual hits fire on the exact spoken word. For fast-paced reels, optionally enforce tighter QA pacing bounds in the spec (such as shorter max visual hold, around 0.6 s, and denser audio-event cadence), tuned to the piece's energy rather than applied blindly to calm explainers.
- Tie each key visual accent to a word in the final voice-over. If the word repeats, record the line and which occurrence to use. Listen to any doubtful match, check the affected cues again after a recut, and leave enough time to read the reveal before the shot transitions out. Original guidance inspired by [video-talkcraft (PolyForm-Noncommercial-1.0.0)](https://github.com/Vincentwei1021/video-talkcraft/blob/da3b4d28ec6d4ee430001a0927785e21dd415252/LICENSE). Commercial use of the toolkit requires the author's permission.
- **Score-first direction and motion QA (code-made films):** keep one single `timing.json` or score as the clock driving every movement, cut and sound hit (with audio hits landing ~1 frame after their visual trigger when needed for perception). Set and measure a minimum pixel width for the main subject on each main shot (e.g., at least 170 px wide at 1080p) so it stays readable on phones. Design out layer collisions architecturally (place background motion on a plane behind the subject), keep every word fully in frame or fully out, and for loops render frames `0` to `N-1` so frame `N-1` flows into frame `0` in pose, velocity, camera and light. Always run `freezedetect` on a 30 fps draft (stills alone can pass a frozen video) and prefer a fresh-context reviewer who did not build the film.

## Spec header

Every film gets this block, filled, in `SPEC.md`:

```text
GOAL      what the viewer understands or does
OUTPUT    duration (to 0.01 s), W x H, fps, formats (9:16 / 1:1 / 16:9), loop yes/no,
          works muted yes/no, files (MP4, poster, source)
TIME      BPM, bars, beat sheet (cue ids at bar:beat)
LOOK      palette in hex (3 colors + 1 accent), type roles (family, weight, size at delivery),
          margins, one formal idea
OBJECTS   real assets used, with paths; facts file
MOTION    curves by role, durations, springs, what never moves
SHOTS     one line per shot: what is understood, lead element, transition in
          for shots that depend on motion, name the visible action and the asset or renderer
          that can produce it
SOUND     music source and licence, effects plan, voice, loudness target
BANNED    the defaults this film must not use (grows after each render)
QA        what will be checked and how, with three checks this film could fail
```

A check that cannot fail is a wish. "Feels premium" passes everything; "the product is recognisable in frame 0 at 360 px wide" or "the price can be read with the sound off" can come back as no. Write the three before building, and judge the render against them.

Before styling, block the film: plain grey shapes, with the final camera and the final timing. Pull six evenly spaced frames. If two neighbours look the same, that stretch is wasted time, so change the shot or cut it. Approve the blocking first; materials and type do not rescue it.

Test the hardest action in the animatic. If an essential action is still unproven, flag the shot and get approval for any proposed brief change before rendering the full cut. Original guidance inspired by [OpenMontage (AGPL-3.0)](https://github.com/OpenMontageInc/OpenMontage/blob/ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745/LICENSE).

## Adjectives become numbers

| Word | Becomes |
|---|---|
| Premium | material with numbers: a satin surface with 2% grain, a 0.55 opacity contact shadow, one key light |
| Modern | one push of 30 frames on one ease, a display face at 9% of frame height, -2% tracking |
| Clean | 12 columns, 96 px margins, the accent on one word per shot |
| Dynamic | cuts on the beat, a layout change every 4 beats, one hero move per shot |
| Playful | springs with damping ratio 0.45-0.6, poses exaggerated 10-30% |
| Cinematic | 35 mm framing, key light upper left, rim light behind, 6% vignette |

If a word in the brief has no number yet, it is still a default.

## Closed content deck

- Exact on-screen text, in order, in one file. No extra slogans.
- A facts file is the only source of numbers, names and claims. "40 min to 2 min" never becomes "20x faster".
- Demo data matches the product's landing page, so the film and the site agree.
- Brand and partner names appear with their real logos. Fetch them from an official-logo catalogue such as svgl, simple-icons or gilbarbara/logos, strip fixed width and height so they scale, and log the source and licence; never redraw or approximate a mark. Check trademark terms for the use.
- When the live product and its documentation disagree, the live UI wins; log the differences in the project folder.
- Before rendering any captured or mocked UI, scrub it: real names, avatars, emails, workspace slugs, staging URLs, tokens, and the browser's timezone and language if they reveal the developer's machine. Use branded dummy data instead.
- "In the style of X" means the grammar of a style, never its assets; the result must be original.

## Banned defaults for video

These are what generated films fall back to. The list starts here and grows: after the first render, name every default you see, add it to the film's `BANNED` line and fix it.

- A dark navy void with small elements floating mid-frame.
- Glow, bloom, neon, lens flares, orbs, floating particles, purple-blue or mesh gradients, glass cards.
- The "tasteful" costume: cream paper, a serif display with an italic word, `01/02` labels, mono caps labels, pill chips.
- Everything centered, everything fading in together, everything fading and sliding up the same way.
- Text that moves while it is being read, or keeps drifting after it lands.
- Corner labels, frame borders, HUD decoration, fake terminal numbers.
- Three cards in a row, KPI grids, a title over a dimmed screenshot.
- The logo docked in a corner for the whole film.
- Idle loops: breathing, floating, pulsing. Click rings on every click.
- Every scene entering the same way; the same `power2.out 0.5 s` on everything.
- A whoosh on every cut, a boom on every logo, synthesized beeps standing for "tech".

Each one is fine when the brand or the idea asks for it. Then write why in the spec.

## Gates

- **Ask before you build** when the story, the look or a claim is still open. Changing the story after the build means redoing the build.
- **Autonomous mode** ("just do it", "decide yourself"): make the calls, record them, and list them at the end with the options you did not take.
- A question, a hold or a loose idea from the user gets an answer or a proposal, not an edit.
