# Skill Index

The full catalog. One folder per skill; each folder's `SKILL.md` is the
skill. Provenance for everything is in [SOURCES.md](SOURCES.md).

## Plan before you build

| Skill | What it teaches | Origin |
|---|---|---|
| [grill-before-building](grill-before-building/SKILL.md) | Interview the user round by round — design tree, frontier, recommended answers — until nothing is silently assumed, *then* build. | Adapted from Matt Pocock (MIT) |
| [to-spec](to-spec/SKILL.md) | Turn a settled conversation into a durable spec: problem, solution, user stories, implementation/testing decisions, out of scope. No new interview. | Adapted from Matt Pocock (MIT) |
| [domain-modeling](domain-modeling/SKILL.md) | Sharpen the project's language as you design: challenge terms, keep a GLOSSARY.md, record only the decisions that earn an ADR. Includes glossary and ADR formats. | Adapted from Matt Pocock (MIT) |

## Build and verify

| Skill | What it teaches | Origin |
|---|---|---|
| [tdd](tdd/SKILL.md) | The red → green loop with tests worth keeping: seams, good vs. bad tests, mocking discipline, the anti-patterns (implementation-coupled, tautological, mock drift, horizontal slicing). Includes example and mocking references. | Adapted from Matt Pocock (MIT) |
| [code-review](code-review/SKILL.md) | Review a diff since a fixed point on two separate axes — Standards (repo rules + Fowler's smell baseline) and Spec (did it build what was asked) — in parallel, reported side by side. | Adapted from Matt Pocock (MIT) |

## Reverse engineering and asset pipelines

| Skill | What it teaches | Origin |
|---|---|---|
| [game-asset-extraction](game-asset-extraction/SKILL.md) | Take a modern game's own archives apart and publish the results: carving index with byte-coverage accounting and in-place upgrades, hash-name recovery with control runs, fitting an undocumented texture codec (BCPack) against known mips and verifying in dB, exact-geometry glTF export with provenance sidecars, and the LeonidaPedia publishing pattern (GLB + meshopt, per-model metadata, checksum catalog, gaps stated on the page). Includes a reference file with sources and figures. | Distilled from SixNG (GPL-3.0) and LeonidaPedia — techniques in our words, nothing copied |

## Knowledge that compounds

| Skill | What it teaches | Origin |
|---|---|---|
| [memory-lint-and-filing](memory-lint-and-filing/SKILL.md) | Maintain an agent-kept memory/wiki store: a periodic lint pass (contradictions, stale claims, orphans, index drift) and filing good answers back as pages. | Original; pattern credited to Andrej Karpathy's LLM Wiki idea file |
| [pstack-principles](pstack-principles/SKILL.md) | Reference: 24 named engineering principles (how much to build, where state lives, what counts as proof, parallel-work hygiene), summarized in our words for steering by name. | Summarized from pstack by Lauren Tan (poteto), via cursor/plugins (MIT) |

## Creative production (the owner's house skills)

| Skill | What it teaches | Origin |
|---|---|---|
| [michaels-art-style](michaels-art-style/SKILL.md) | Michael's emblem art style — chrome letters, neon-green glow, black and smoke, a little blue — and the exact recipe for producing art in it. | Original |
| [gif-making](gif-making/SKILL.md) | Animated GIFs two ways: still-to-video-to-GIF, and the aurora method that animates a background while letters and logos stay perfectly static. Includes a runnable reference script. | Original |
| [xrpman-animation-engine](xrpman-animation-engine/SKILL.md) | The XRPMan Procedural 2.5D Animation & Video Engine: dual-foot IK, sprite sheets, layer composition, particle/shader FX, cinematic camera, seamless loops, audio sync, and a 9-test roadmap. The engine itself (code + assets) lives in its own private repo. | Original |

## How the pieces fit

A typical build flows through the catalog in order:
**grill-before-building** settles the design → **to-spec** freezes it →
**domain-modeling** keeps the language honest throughout → **tdd** builds
it in verified slices → **code-review** checks it against the standards
and the spec. **memory-lint-and-filing** keeps the project's memory
trustworthy across all of it, and **pstack-principles** is the pocket
reference for the judgment calls in between.
