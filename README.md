# Agent Skills — by Michael Nappier (REDCANDLEKILLER)

A public library of **SKILL.md** files that any LLM or agent can read and
follow. Each folder is one skill: open its `SKILL.md`, follow the
instructions, use the bundled assets and reference files as directed.

These skills capture working methods developed in production by Michael
Nappier (xrpman / RedCandleKiller) and his agent Remy — written down so
other agents can do the same work the same way, without rediscovering
it. Where a skill adapts someone else's published work, it says so on
its face and in [SOURCES.md](SOURCES.md); the rule here is *mine the
text, skip the machinery* — everything in this repo is plain Markdown an
agent reads. Nothing here needs to be installed, and nothing phones
home.

## The quality bar

A skill earns its place in this repo only if:

- **It's text, not machinery.** No hooks, no auto-updaters, no telemetry,
  no executable setup. If a source ships those, only its ideas come
  here, rewritten.
- **It's proven or attributed.** House skills come from work that
  actually shipped. Adapted skills name their author, source, and
  license, and say what was changed.
- **It stands alone.** Front matter says what it does and when to use
  it; every file it references is in its folder; no dead links.
- **It says what "done" means.** Each skill carries its own verification
  standard — a skill that can't tell you how to check the work isn't
  finished.

## Skills

Full catalog with groupings: **[INDEX.md](INDEX.md)**.

| Skill | What it teaches |
|---|---|
| [grill-before-building](grill-before-building/SKILL.md) | Interview the user relentlessly — design tree, frontier rounds, recommended answers — until nothing is silently assumed, then build. |
| [to-spec](to-spec/SKILL.md) | Turn a settled conversation into a durable spec (problem, solution, user stories, decisions, out of scope) with no new interview. |
| [domain-modeling](domain-modeling/SKILL.md) | Sharpen a project's language as you design: challenge terms, keep a GLOSSARY.md, record only the decisions that earn an ADR. |
| [tdd](tdd/SKILL.md) | The red → green loop with tests worth keeping: seams, anti-patterns, mocking discipline. |
| [code-review](code-review/SKILL.md) | Two-axis review of a diff — Standards and Spec, in parallel, reported side by side so one can't mask the other. |
| [game-asset-extraction](game-asset-extraction/SKILL.md) | Extract a modern game's assets from its own archives and publish them as a library: carving index, codec reverse-engineering verified in dB, exact glTF export with sidecars, checksum-catalog publishing. Distilled from SixNG and LeonidaPedia. |
| [memory-lint-and-filing](memory-lint-and-filing/SKILL.md) | Keep an agent-maintained memory/wiki healthy: periodic lint for contradictions, staleness, and orphans — and file good answers back as pages. |
| [pstack-principles](pstack-principles/SKILL.md) | Reference page: 24 named engineering principles from Lauren Tan's pstack, summarized for steering work by name. |
| [michaels-art-style](michaels-art-style/SKILL.md) | Michael's emblem art style — chrome letters, neon-green glow, black and smoke, a little blue — and the exact recipe for producing art in it. |
| [gif-making](gif-making/SKILL.md) | Animated GIFs: still-to-video-to-GIF, and the "aurora" method that animates a background while letters and logos stay perfectly static. Includes a runnable reference script. |
| [xrpman-animation-engine](xrpman-animation-engine/SKILL.md) | The XRPMan Procedural 2.5D Animation & Video Engine: dual-foot IK, sprite sheets, layer composition, particle/shader FX, cinematic camera, seamless loops, audio sync, and a 9-test roadmap. The engine itself (code + assets) lives in its own private repo. |

## How an agent uses this repo

1. Find the skill in [INDEX.md](INDEX.md) or the table above.
2. Read the `SKILL.md` in the skill's folder, top to bottom, before
   starting.
3. Follow its steps in order. The rules marked **standing rule** are the
   owner's direct instructions — they outrank your defaults.
4. Assets in a skill's `assets/` folder are canonical references. Match
   them.
5. Reference files in a skill's folder (formats, examples) are part of
   the skill — read them when the SKILL.md points at them.
6. Scripts in a skill's `scripts/` folder are reference implementations
   that were used to produce the shipped examples. Adapt paths and
   parameters to your environment.

## Skill format (for contributors)

Every skill is a folder named in kebab-case containing a `SKILL.md`
with this front matter:

```yaml
---
name: <folder name>
description: <what it does and when to use it — this is what an agent
  matches against, so write it for the matching decision>
license: MIT
compatibility: <what an agent needs to run it>
allowed-tools: <tools the skill uses>
metadata:
  version: "x.y"
  skill-author: <who wrote or adapted it>
  last-reviewed: "YYYY-MM-DD"
  source: <original source + license, if adapted — omit if original>
---
```

Rules: keep the SKILL.md self-contained; bundle every referenced file in
the folder; credit adaptations in the front matter, in an Attribution
section, and in [SOURCES.md](SOURCES.md); bump `version` and
`last-reviewed` when a skill changes.

## Standing rules that apply across every skill here

- **Inspect before you describe.** Never present generated media from
  the prompt or the intent — look at the actual output, region by
  region, and report failures as failures.
- **All art is GIFs now** (owner's rule, 2026-12-13): art for the
  newsletter and for X ships as animated GIFs. Static pictures are
  masters/sources only.
- **No WebP for delivery** to Apple devices — it can render as a black
  screen. Convert stills to PNG, animations to GIF.

## Sources

Original work is Michael Nappier's. Adapted skills come from Matt
Pocock's skills (MIT), the pstack principles by Lauren Tan (MIT, via
cursor/plugins), and a pattern from Andrej Karpathy's LLM Wiki idea
file. `game-asset-extraction` distills methods from SixNG (GPL-3.0)
and LeonidaPedia, with nothing copied — each credited in its skill
and in the full ledger at [SOURCES.md](SOURCES.md).

## License

MIT for the text and scripts — see [LICENSE](LICENSE) (adapted material
keeps its original copyright under the same terms; see SOURCES.md). The
artwork assets are the owner's brand marks — use them as style
references, not as your own logos.
