---
name: gif-making
description: How to make animated GIFs from still art — by animating a still with a video model and converting, or by the aurora method (procedural animated background composited behind a perfectly static emblem/wordmark). Use whenever a GIF is requested, and for all newsletter and X art for Michael Nappier (standing rule, 2026-12-13: all art is GIFs now, no static pictures).
license: MIT
compatibility: Requires Python 3 with Pillow and NumPy for the aurora method, and ffmpeg for conversion/compression. A video-generation tool is needed only for Method A.
allowed-tools: Read Write Bash
metadata:
  version: "1.0"
  skill-author: Michael Nappier / Remy
  last-reviewed: "2026-12-13"
---

# GIF Making

There is no single "make GIF" tool. A good GIF is a chain of ordinary tools
used in tandem — image, code, encoder, compressor. Two proven methods:

## Method A — animate the still, then convert (full-motion scenes)

Best for scenes: stages, landscapes, anything where the whole frame may move.

1. Generate or take the still art (see the `michaels-art-style` skill).
2. Animate it with a video model (image-to-video), describing **only the
   motion** — what pulses, sweeps, drifts, sways. Keep the composition and
   any lettering out of the motion description; even so, expect a video model
   to drift lettering slightly. If lettering must stay perfect, use Method B.
3. Convert MP4 → GIF with a two-pass palette (below). A 10-second clip at
   full width will come out far too big — always run the compression pass.

## Method B — the aurora method (letters and logos stay STATIC)

Best for logos and emblems. The foreground (wordmark, ring, logo) stays
**pixel-for-pixel the original in every frame**; only the background moves,
like aurora lights — energy waves flowing behind the mark.

Reference implementation: `scripts/aurora_gif.py` (Python + Pillow + NumPy).
Working example: `assets/aurora-example.gif` — the XRPL Highlight logo,
letters frozen, aurora background.

How it works:

1. **Mask the foreground.** Paint a mask that is 0 over the emblem (ring +
   letter band + swoosh) and 1 over the background; feather it with a wide
   Gaussian blur (~26 px at 900 px) so there are no seams. The floor may take
   a whisper of motion (mask ~0.2) so reflections feel alive.
2. **Build the aurora field per frame.** Layered Gaussian ribbons following
   sine paths — greens dominant, blues secondary, red channel kept near zero
   (any real red in the blue field turns it purple). Animate by travelling
   the phase. **Use integer cycle counts over the loop** in every sine, so
   the last frame flows into the first seamlessly.
3. **Composite with a screen blend** in the masked region only:
   `out = orig` where mask is 0; `out = 1-(1-orig)(1-aurora)` where mask is 1.
   Screen blending keeps the result luminous over dark backdrops.
4. **Verify before delivering** (standing rule: inspect before you describe).
   Extract frames 0, ¼, ½, ¾ into a contact sheet and look: the emblem must
   be identical in all four; only the background colors may have moved.

## Compression (both methods) — size discipline

- **X (Twitter) GIF limit: 15 MB.** Aim under it, with margin.
- Two-pass palette with ffmpeg:
  1. `ffmpeg -i in.mp4 -vf "fps=10,scale=880:-1:flags=lanczos,palettegen=max_colors=192:stats_mode=diff" -frames:v 1 pal.png`
  2. `ffmpeg -i in.mp4 -i pal.png -lavfi "fps=10,scale=880:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle" out.gif`
- Working settings that shipped: logo GIF 720×720 @10 fps ≈ 7 MB; wide
  banner 800×451 @8 fps ≈ 12 MB. Full-frame motion (smoke, crowds) costs
  far more bytes than background-only motion — drop fps before width.
- Keep the full-quality master GIF in the project folder; deliver the
  compressed "web" GIF.

## Standing rules

- **All art is GIFs now** (owner's rule, 2026-12-13): newsletter and X art
  ships as GIFs. Stills are masters only.
- **When the owner says letters/logos static, they are static** — verify it
  on the contact sheet, frame against frame. Do not ship a GIF whose
  wordmark wobbles, morphs, or respells itself.
- **Loops must be seamless** — no jump at the wrap. Integer-cycle phases
  (Method B) or a loop-friendly motion prompt (Method A).
- **Inspect before you describe.** Extract frames and look at them. Report
  failures as failures.
- ChatGPT can also generate GIFs directly (owner's note, 2026-12-13) — a
  valid route when available, subject to the same verification.
