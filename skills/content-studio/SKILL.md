---
name: content-studio
description: "Use for any content creation request when it is not obvious which skill applies, or when one idea must become several formats: posts, carousels, stories, thumbnails, memes, GIFs, LinkedIn documents, slides, threads, long posts, newsletters, reels, launch videos, explainers, animations, edited footage, clips, podcasts, screen recordings, live streams, AI images, AI video, voice, music. Routes each part to social-content-studio, motion-video-studio, footage-edit-studio or generative-media-studio, and plans a campaign across formats from one story."
metadata:
  version: "2.25.0"
  author: Pacheche
  source: https://github.com/Pacheche/social-content-studio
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

## Guided intake: never guess on a thin prompt

Do not run off and generate a generic piece when information is missing. Even if the user writes a short or casual prompt ("make a reel about X", "I need a post for Y"), pause first and guide them like a creative director so anyone can get a personalized, engaging result:

1. **Ask at most 4 short, plain-language questions** for whatever is missing (goal, audience, real facts/assets, platform/format, tone). Give **2 to 4 concrete, numbered choices per question** and mark one **(Recommended)** so the user can reply with "1, 2" or "go with your recommendations".
2. **Offer 3 to 4 distinct formats and methodologies** when the request is open (for example: a kinetic/UI demo in code, a narrated fast reel synced to voice timestamps, a real screen recording or talking-head edit with captions and zooms, or an evidence-led carousel/story sequence), explaining what makes each one engaging.
3. **Always suggest audio for Reels and videos (free options first):** explicitly ask whether they want (a) free royalty-free background music plus subtle sound effects on key moves (Openverse, Mixkit or their own track), (b) voice-over (their own quick voice note or free local TTS like Kokoro/Chatterbox/VoiceStudio) ducked over free music, (c) a silent export timed for a native Instagram/TikTok track, or (d) intentionally silent. Explain briefly that Reels with audio and a clear hook hold attention far better than silent slide-style videos.
4. **Skip waiting only** if the user already supplied all key details or explicitly said "decide everything and build it now".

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

For a scripted 3D or audio-led sequence, start with `motion-video-studio/references/shot-tools.md`. Route generated plates and speech to `generative-media-studio` and recordings to `footage-edit-studio`. Keep one locked edit clock across handoffs.

For a launch video from a repository, URL or demo, route to `motion-video-studio/references/product-launch.md`. Confirm one visible result and the source for each claim.

## One idea, many formats

For ordered excerpts with original audio, route to footage-edit-studio. For procedural scenes use motion-video-studio. Send model and soundtrack feasibility checks to generative-media-studio.

For construction reveals, generate locked stages with generative-media-studio, then assemble in motion-video-studio. Send paper collage and articulated stick figures directly to motion-video-studio. Route recorded speech cleanup to footage-edit-studio first.

For multiple destinations use `social-content-studio/references/channel-variants.md` when installed. Define the opening, proof, action and preview check separately for each placement.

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
