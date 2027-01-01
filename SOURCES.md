# Sources & Attribution

Every skill in this repo says where it came from in its own front matter
(`metadata.source`) and in an Attribution section. This file is the
repo-level ledger: every external source, its license, and what was
adapted versus written fresh.

## Original to this repo

Written by Michael Nappier and his agent Remy, from production work.
MIT (see [LICENSE](LICENSE)).

| Skill | Notes |
|---|---|
| `michaels-art-style` | Michael's house emblem style, taught by him 2026-12-13. Artwork assets are his brand marks — style reference only, not logos for reuse. |
| `gif-making` | Includes a reference script (`scripts/aurora_gif.py`) written for this work. |
| `xrpman-animation-engine` | The engine's code and assets live in a separate private repo; this skill teaches the method. |
| `memory-lint-and-filing` | Written fresh for this repo. Implements two operations from a credited pattern — see below. |

## Adapted — Matt Pocock's skills (MIT)

Source: https://github.com/mattpocock/skills — © Matt Pocock, MIT
License. Skills were copied as text files and adapted: wording adjusted
for a general agent audience, references to his personal setup tooling
removed, and cross-references rewired to skills in this repo. No code,
hooks, or tooling from that repo is included — the original contains
none.

| Here | Original | What changed |
|---|---|---|
| `grill-before-building` | `grilling` + `grill-with-docs` | Two skills merged into one; glossary/ADR capture pointed at `domain-modeling`. |
| `to-spec` | `to-spec` | Publishing step generalized (issue tracker *or* spec file); template unchanged in substance. |
| `tdd` | `tdd` (+ `tests.md`, `mocking.md`) | Companion references reproduced in-folder; one cross-reference to a non-included skill rewired. |
| `code-review` | `code-review` | Setup-specific instruction replaced with a generic tracker step. Smell baseline is Martin Fowler's, from *Refactoring* ch. 3, as curated in the original. |
| `domain-modeling` | `domain-modeling` (+ `GLOSSARY-FORMAT.md`, `ADR-FORMAT.md`) | Companion references reproduced in-folder. |

## Pattern credit — Andrej Karpathy's LLM Wiki (idea file)

Source: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
— an "idea file" (prose pattern, no code, no license stated; ideas and
patterns are not copyrightable expression, and the skill here is an
original write-up).

`memory-lint-and-filing` implements the pattern's **lint** operation and
its **file-good-answers-back** habit in our own words, for our own
memory-store shape. His text is not reproduced. Third-party repos named
"llm-wiki" are other people's implementations and were **not** used.

## Summarized — pstack principles, by Lauren Tan (poteto)

Source: https://github.com/cursor/plugins, `pstack/` — pstack is MIT
per its own docs. `pstack-principles` is a reference page of one- to
two-sentence paraphrases of pstack's 24 `principle-*` skills, written
for this repo; the originals are linked, not copied. Third-party
standalone "pstack" ports were **not** used as sources.

## Studied — techniques distilled, nothing copied

Reviewed 2027-01-01 at the owner's direction ("as modern as it gets —
this game was released this year"). Only methods were taken, rewritten
in our own words; no code, assets, or passages from either source
appear in this repo.

| Skill | Sources | Notes |
|---|---|---|
| `game-asset-extraction` | SixNG — https://github.com/REDCANDLEKILLER1/SixNG (GPL-3.0; README and THIRD_PARTY_NOTICES.md read in full) · LeonidaPedia — https://leonidapedia.wiki/models/characters and https://leonidapedia.wiki/models/ (library, downloads and developer pages read) | SixNG is a GTA VI (RPF9) asset extractor; its README documents the carving index, BCPack fitting method and export contracts this skill generalizes. LeonidaPedia's model library (139,508 GLBs from game build 1.0.2.1) is the publishing exemplar. GPL-3.0 covers SixNG's code, which is **not** reproduced here — the skill is an original methods write-up, MIT like the rest of this repo's original text. The WebP/Apple caution in the skill is the owner's own production lesson (2026-11-26). |

## Deliberately excluded

From the same review (Dec 28, 2026) that produced the adaptations above,
the following were audited and **chunked** — do not add them here:

- **gstack** (garrytan/gstack) — executable setup, always-on hooks,
  silent auto-update checks, telemetry on by default. Concepts only;
  nothing copied.
- **All third-party ports and namesakes** of pstack and of the LLM Wiki
  pattern. Only the authoritative sources above were read.

Full audit: the reasoning lives with the repo owner's working notes; the
short version is "mine the text, skip the machinery."

## MIT License (for adapted Pocock material)

```
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
