---
name: michaels-art-style
description: Michael Nappier's emblem art style — huge chrome metallic 3D letters with neon-green glowing edges, a glowing ring emblem, green highlighter swoosh, black background, green smoke, a little blue, glossy reflective floor. Use whenever art is requested "in my style" for Michael Nappier / REDCANDLEKILLER / XRPMan projects, or when producing logos, emblems, banners, or newsletter art for him.
license: MIT
compatibility: Any image-generation tool. Best results when the model can take a reference image — pass assets/xrpl-highlight-logo.jpg as the style reference.
allowed-tools: Read Write
metadata:
  version: "1.0"
  skill-author: Michael Nappier / Remy
  last-reviewed: "2026-12-13"
---

# Michael's Art Style

The house style of Michael Nappier (xrpman / RedCandleKiller). Taught by
Michael on 2026-12-13. The canonical reference is
`assets/xrpl-highlight-logo.jpg` — his XRPL Highlight logo. A second example,
a wide edition banner, is `assets/imutv-banner-example.jpg`.

## The recipe (how the owner gets this art)

When the image tool already knows his work (e.g. his GPT, which has seen his
style), the owner's entire prompt is five words:

> **"Make this in my style. Add a little blue."**

That is the whole recipe. If your tool has his reference art in context, use
that short form and attach the reference image.

## The full spec (for a tool that has never seen the style)

Describe all of these elements — every one is load-bearing:

- **Lettering:** huge chrome metallic 3D block letters, brushed-silver faces,
  sharp angular cuts, with **bright neon-green (#00FF00) glowing edges**.
- **Emblem:** a glowing green neon ring/circle above or behind the wordmark,
  often carrying a simple chrome symbol inside it (an X, a play button).
- **Swoosh:** a thick bright-green **highlighter brush stroke** sweeping
  underneath the letters, with rough brush edges.
- **Background:** solid black, with **green smoke** drifting in from one side
  and **a little blue** — blue smoke and blue light accents — on the other.
  The blue is an accent, never a co-star: roughly 80/20 green to blue.
- **Floor:** a glossy dark reflective floor under the emblem, with green and
  blue neon light strips reflecting on it.
- **Composition:** centered emblem composition, dramatic esports/poster
  energy, polished and high-contrast. No extra text beyond the wordmark.

### Prompt template (no-reference case)

```
A bold emblem poster for "<WORDMARK>", <one line: what it is>. Huge chrome
metallic 3D letters spelling "<WORDMARK>" in the center with bright neon
green (#00FF00) glowing edges. Above the letters, a glowing green neon ring
containing <symbol>. Thick green highlighter brush swoosh underneath the
letters. Black background with green smoke drifting on the left and a little
blue smoke and blue light accents on the right. Glossy dark reflective floor
below with green and blue neon light strips reflecting on it. Esports emblem
composition, dramatic, polished, no other text.
```

## Formats

- **Square (1:1)** — the emblem/logo form; profile images, mastheads.
- **Wide (16:9)** — the banner form: same style, but a *scene* (a stage, a
  screen, a setting) rather than a bare emblem. Use for newsletter edition
  headers and post art. See `assets/imutv-banner-example.jpg`.

## Standing rules

- **Inspect before you describe.** Look at the generated image closely —
  check the wordmark spelling letter by letter, check hands/faces/edges —
  before presenting it. A failed attempt is discarded or reported plainly,
  never dressed up as a success.
- **Text must be exact.** If the wordmark is misspelled or a letter is
  malformed, regenerate; do not ship it.
- **The owner's own logo files outrank generations.** When the owner supplies
  his own mark, file it as the official asset and generate *around* it
  (edition art, banners) — never "improve" or replace his mark unasked.
- **No WebP for delivery** to phones — convert stills to PNG.
- **All art is GIFs now** (owner's rule, 2026-12-13): finished art for the
  newsletter and for X is delivered as an animated GIF — see the
  `gif-making` skill in this repo. Stills are masters/sources only.
