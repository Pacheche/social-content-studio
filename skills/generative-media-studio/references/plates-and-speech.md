# Generate assets for a locked sequence

Use the rights, budget and ledger gates before submitting work. Test one short line or one still before a batch. Keep sensitive assets local unless the owner approves transfer.

## Plates with [ComfyUI](https://github.com/Comfy-Org/ComfyUI)

Request a shot ID, approved keyframe, framing guides, duration and clean space for type. Inspect workflow JSON, custom node code, model sources, licenses and outbound services before loading. Prefer built-in nodes. Build the smallest graph for the shot: checkpoint, positive and negative conditioning where supported, latent at target aspect, sampler, VAE decode, save image. For an approved reference use an encoded image and tune denoise on a copy.

Save editable workflow and API graph separately, record model hashes, node versions, seed, sampler, steps and dimensions. Queue one test, match its job ID to its output and check edges, temporal continuity and crop safety. Reuse the approved plate across layouts where possible. Deliver clean media and add exact text in composition. If nodes or rights are unavailable, substitute cleared art.

## First realistic clip with Wan 2.2

For type, charts and interface motion use `motion-video-studio` instead: it needs no GPU. Use this for people, places and objects.

1. **Inventory, generate nothing.** Report GPU and VRAM, free disk, whether ComfyUI is running, installed video models and custom nodes. Upstream lists TI2V-5B (text or image to video, 1280×704 at 24 fps) at 24 GB of VRAM with offloading, and the larger A14B models at 80 GB. Quantized builds may fit less; treat their speed and quality as unknown until measured.
2. **List what is missing** with source, size, licence and destination folder, and wait for a yes before downloading.
3. **State the shot** before queueing: subject, one action, camera, light, 5 seconds or less. Wait for approval.
4. **Run one short shot** at the lowest useful size. Record minutes per second of video and peak VRAM, then multiply by the full shot list, counting about three tries per approved shot. If that does not fit the deadline, go hosted or change the format.
5. **Review** continuity at the first, middle and last frames, hands, faces and any lettering. Add real text in the edit. Label realistic synthetic people.

"No credits" is not free: say what the hardware, electricity and waiting cost.

An agent can drive ComfyUI through the official [comfy-mcp](https://github.com/Comfy-Org/comfy-mcp) (beta; AGPL-3.0 or commercial), when the user wants it installed. It targets the local server by default, but its `partner_generate` tool and partner nodes run hosted models that spend credits: keep them behind the paid-call approval.

## Narration with [CosyVoice](https://github.com/QwenAudio/CosyVoice)

Choose a checkpoint with documented support for the target language and mode. Verify weights and voice rights separately. Prefer a licensed preset. A reference voice needs explicit consent covering this use and an authorized sample with accurate transcript. Keep reference audio out of shared project exports.

Use the matching upstream inference example in an isolated environment. Audition one sentence with names, numbers and pauses. Have a fluent listener check pronunciation, accent and meaning. Split at phrase boundaries, preserve the chosen settings, export WAV at the model sample rate and join on the edit clock. Keep original copy separate from pronunciation hints. If the language or voice fails review, use an approved human take. Deliver the locked narration, transcript, rights record and required disclosures for alignment before motion is baked.
