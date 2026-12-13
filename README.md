# Agent Skills — by Michael Nappier (REDCANDLEKILLER)

A public library of **SKILL.md** files that any LLM or agent can read and follow.
Each folder is one skill: open its `SKILL.md`, follow the instructions, use the
bundled assets and scripts as directed.

These skills capture working methods developed in production by Michael Nappier
(xrpman / RedCandleKiller) and his agent Remy — written down so other agents can
do the same work the same way, without rediscovering it.

## Skills

| Skill | What it teaches |
|---|---|
| [michaels-art-style](michaels-art-style/SKILL.md) | Michael's emblem art style — chrome letters, neon-green glow, black and smoke, a little blue — and the exact recipe for producing art in it. |
| [gif-making](gif-making/SKILL.md) | How to make animated GIFs: still-to-video-to-GIF, and the "aurora" method that animates a background while keeping letters and logos perfectly static. Includes a runnable reference script. |
| [xrpman-animation-engine](xrpman-animation-engine/SKILL.md) | The XRPMan Procedural 2.5D Animation & Video Engine: dual-foot IK, sprite sheets, layer composition, particle/shader FX, cinematic camera, seamless loops, audio sync, and a 9-test roadmap. The engine itself (code + assets) lives in its own private repo. |

## How an agent uses this repo

1. Read the `SKILL.md` in the skill's folder, top to bottom, before starting.
2. Follow its steps in order. The rules marked **standing rule** are the owner's
   direct instructions — they outrank your defaults.
3. Assets in a skill's `assets/` folder are canonical references. Match them.
4. Scripts in a skill's `scripts/` folder are reference implementations that
   were used to produce the shipped examples. Adapt paths and parameters to
   your environment.

## Standing rules that apply across every skill here

- **Inspect before you describe.** Never present generated media from the
  prompt or the intent — look at the actual output, region by region, and
  report failures as failures.
- **All art is GIFs now** (owner's rule, 2026-12-13): art for the newsletter
  and for X ships as animated GIFs. Static pictures are masters/sources only.
- **No WebP for delivery** to Apple devices — it can render as a black screen.
  Convert stills to PNG, animations to GIF.

## License

MIT for the text and scripts. The artwork assets are the owner's brand marks —
use them as style references, not as your own logos.
