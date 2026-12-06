---
name: content-studio
description: "Use for any content creation request when it is not obvious which skill applies, or when one idea must become several formats: posts, carousels, stories, thumbnails, memes, GIFs, LinkedIn documents, slides, threads, long posts, newsletters, reels, launch videos, explainers, animations, edited footage, clips, podcasts, screen recordings, live streams, AI images, AI video, voice, music. Routes each part to social-content-studio, motion-video-studio, footage-edit-studio or generative-media-studio, and plans a campaign across formats from one story."
metadata:
  version: "2.12.0"
---

# Content Studio

One package for every kind of content. This skill decides which skill does what, in which order, and keeps one story, one brand and one set of facts across all the pieces.

## What this package can do (at a glance)

If a user asks what this package does or how to use it, explain these five capabilities in plain language:
- **Plan a multi-format campaign (`content-studio`):** turn one idea and one facts file into a coordinated set of posts, carousels, videos, clips, threads and thumbnails.
- **Static & text content (`social-content-studio`):** posts, carousels (including evidence-led arcs), stories, thumbnails, memes, GIFs, LinkedIn PDF carousels, slides, threads, newsletters, B2B LinkedIn strategy, competitive teardowns and PNG export QA.
- **Code-made video & motion (`motion-video-studio`):** launch films, reels, ads, explainers, UI demos, mascot/carrier choreography, kinetic type, data stories, 3D shots, OpenMotion templates, CineCode film planning, parametrized JSON-to-Remotion series, Blender headless 3D, EffectCraft, fframes, RAEA (experimental) and automated video/motion QA.
- **Real footage editing (`footage-edit-studio`):** rough cuts from word-level transcripts, silence/filler removal, jump-cut smoothing, b-roll, captions, music ducking, loudness, 9:16 reframing, long-to-short clips, podcasts, screen recordings (including OpenScreen) and streams.
- **AI-generated media (`generative-media-studio`):** AI images, edits, upscaling (including Real-ESRGAN), video clips, avatars, voice-over, cloning (including local VoiceStudio), music, sound effects, stem separation, dubbing and spend/licence ledger tracking.

## When the request is open or vague

If the user gives a broad prompt ("make a video about X", "I want a reel or story for this", "help me promote Y") without specifying format or method, do **not** jump straight into one arbitrary tool. Propose **3 to 4 concrete options** with genuinely different formats, methodologies and production styles, explain what each achieves and what assets it needs, and mark one as **(Recommended)**:
- Example for a vague video request: (1) code-made kinetic/UI demo (Remotion or HyperFrames, fast iteration from real screens), (2) narrated high-energy reel synced to word-level voice timestamps, (3) real screen recording or talking-head footage edited with captions and zooms (OpenScreen / `footage-edit-studio`), or (4) multi-screen story sequence or evidence-led carousel if static proof fits better.
- Skip waiting only if the user explicitly said "just decide and build it".

## Setup

This skill needs no tools. Each skill it routes to runs its own `scripts/setup_deps.py` on first use. To prepare the whole package at once, run `python <skill>/scripts/setup_deps.py --all` (`python3` on macOS and Linux); ask before it downloads optional tools over 1 GB.

## Route the request

| The user wants | Skill | Reference to open first |
|---|---|---|
| A post, carousel, story, status, quote card, infographic, flyer | `social-content-studio` | `references/static-production.md` |
| A YouTube thumbnail, a cover for a reel, short or podcast | `social-content-studio` | `references/formats.md` |
| A meme, reaction image, sticker, GIF | `social-content-studio` (static), `motion-video-studio` (animated GIF from code) | `references/formats.md` |
| A LinkedIn document carousel (PDF), slides, a deck | `social-content-studio` | `references/formats.md` |
| A thread, a long post, a LinkedIn article, a newsletter, a blog post, captions and comments | `social-content-studio` | `references/text-formats.md`, `references/voice-and-hooks.md` |
| Founder-led LinkedIn strategy, a B2B lead magnet or qualified-conversation diagnosis for a content campaign | `social-content-studio` | `references/b2b-content.md` |
| A scripted short film, a chaptered film or a music video built around a supplied track | `motion-video-studio` | `references/cinecode.md`, `references/story-and-spec.md` |
| A reel, ad, launch film, explainer, UI animation, kinetic type, data story, logo reveal, animated captions or lower thirds, made from code | `motion-video-studio` | `references/story-and-spec.md` |
| An editable video/template, a branded film from a reference, or work on an OpenMotion project | `motion-video-studio` | `references/openmotion.md` |
| A repeatable series of branded variants generated from structured JSON over an approved component catalog | `motion-video-studio` | `references/parametrized-series.md`, `references/remotion.md` |
| Editing real footage: rough cut, silences, captions, music, reframing, clips from a long video | `footage-edit-studio` | `references/cutting.md` |
| A podcast (audio or video), an audiogram | `footage-edit-studio` | `references/podcasts-and-recordings.md` |
| A screen recording, product demo, live stream, clips from a VOD | `footage-edit-studio` | `references/podcasts-and-recordings.md` |
| An AI-generated image, video clip, avatar, voice-over, cloned voice, music, sound effect, dubbing | `generative-media-studio` | the medium's reference |
| Text that reads as AI, a design that looks generated | `unslop-anything`, if installed | |

When a piece needs two skills, the one that owns the final deliverable leads, and the others supply assets: a launch film is `motion-video-studio` with a voice-over and generated b-roll from `generative-media-studio`; a carousel with a generated product scene is `social-content-studio` with one image from `generative-media-studio`.

## One idea, many formats

For a campaign or a launch, plan the set before producing any piece:

1. **One story.** Goal, reader, one idea, the real facts and the action wanted, settled once (`social-content-studio`, Gate A). Every piece takes its claims from the same facts file.
2. **One brand profile.** Colors, fonts, logo files, voice, banned defaults, in one file next to the project, used by every skill.
3. **A format plan.** Which pieces, for which platform, in which order, and what each one does: for example a 25 s launch film (hook on the result), its 9:16 and 1:1 versions, a 7-slide carousel that explains the how, a thread with the story behind it, five clips from the founder's recorded demo, a thumbnail, a newsletter section. Each piece is adapted to its platform, not stretched or cropped from another. Give each stage an input, an output, an owner and a quality gate, keep a human gate for claims about results, and start the next cycle from observed results (`social-content-studio`, `references/measurement.md`), not generic trends. Do not build a chain of agents because a source lists one.
4. **Shared assets first.** Generate or prepare what several pieces reuse (product shots, the voice-over, the music bed, the key frame) once, log them, and approve them before building the pieces.
5. **Produce, then review each piece with its own skill's checks.**
6. **Deliver the set:** files per platform, copy and captions per piece, credits, AI labels where they apply, and a publishing order. Publishing and scheduling need the user's explicit yes.

## Rules for the whole package

- Real assets and real facts beat generated ones; nothing is invented.
- The brand profile and the user's corrections win over any default in the skills.
- Every skill reviews the exported file, not the code or the prompt.
- Ask before anything outward or paid: publishing, uploads to cloud services, paid generation, accounts.
