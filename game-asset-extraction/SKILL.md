---
name: game-asset-extraction
description: "Extract assets from a modern game's own archives and publish them as a usable library: carve a resumable index when the archive has no usable table of contents, recover hashed names, reverse-engineer undocumented texture codecs by fitting against known data and verifying in decibels, export exact geometry to glTF with provenance sidecars, and publish a browsable model library (GLB + meshopt, per-model metadata, checksum catalog). Use when opening a game install's archives (RPF-family or similar), decoding BCn/BCPack-style textures, or turning extracted models into a web library. Distilled from SixNG (GTA VI / RPF9 extractor) and the LeonidaPedia model library — techniques in our own words, no source code or text copied."
license: MIT
compatibility: Any agent with file access and a shell. Examples reference a Rust extractor (SixNG) and a static wiki (LeonidaPedia); the methods are tool-agnostic.
allowed-tools: Read, Bash
metadata:
  version: "1.0"
  skill-author: Written by Remy for Michael Nappier, distilled from SixNG and LeonidaPedia (see Attribution)
  last-reviewed: "2027-01-01"
  source: SixNG — https://github.com/REDCANDLEKILLER1/SixNG (GPL-3.0; techniques only, nothing copied) · LeonidaPedia — https://leonidapedia.wiki/models/characters (site studied 2027-01-01)
---

# Game Asset Extraction — from archive to published library

How a current-generation game (GTA VI, released 2026) gets taken apart
with modern tooling, and how the results get published so other people
can actually use them. Two living references, both saved at the owner's
request — study them before starting similar work:

- **SixNG** — https://github.com/REDCANDLEKILLER1/SixNG — an extractor
  for your own GTA VI install (Xbox Series build, RPF9 archives): one
  Rust core library, a CLI and a desktop GUI.
- **LeonidaPedia** — https://leonidapedia.wiki/models/characters — a
  wiki whose 3D library holds all **139,508 models** from the game
  files (107 GB of GLB, ~1,979 M triangles), each one viewable,
  measurable and downloadable.

The pipeline has four stages. Each stage has a verification habit that
is the real lesson — extraction work fails silently, so every stage
below carries its own proof.

**Boundary, standing rule:** extract from an install you own, for
personal modding and study. Game data never goes into a git repo —
indexes, extracted output and scratch files live in a git-ignored work
folder. Publish *tools, methods and metadata*; the game's assets belong
to the game.

## Stage 1 — Index the archive by carving, and make the index resumable

Modern archives may have no readable table of contents for the parts
you need. SixNG's answer is a **carving index**: scan the archive's
compression streams (zlib in RPF9), group them into resources using the
resources' own page maps, and record what fraction of the archive you
accounted for — on `levels.rpf`: 523,532 entries, 1.12 M streams,
**98.3 % byte coverage**. Byte coverage is the health metric: if it
drops, you are missing data and don't know where.

Design rules worth copying:

- **Stable entry IDs.** `<archive>@<hex offset>` — stable for a given
  install, so scripts, sidecars and bug reports can all point at the
  same entry forever.
- **Keep the raw scan.** The scan is stored as segments (~256 MiB each).
  When the index format improves, **upgrade in place**: regroup entries
  from the saved scan, rescan only the segments whose rules changed,
  keep the names of unchanged entries. SixNG's v6→v8 upgrade rescans 7
  of 284 segments, takes ~3 min, and produces a result **byte-identical
  to a fresh full index** — that identity check is how you know the
  upgrade path is honest. Report per archive whether its index was
  reused, upgraded, resumed, rescanned or new.
- **Resumable everything.** Indexing and extraction checkpoint as they
  go; re-running continues instead of restarting. A full index of a
  ~224 GB install is minutes, not hours — but only because nothing is
  ever done twice.
- **Dry-run first.** Every bulk command supports a dry run that prints
  the selection count and decompressed byte total before writing a
  byte. Extraction output dwarfs the install (one archive fully
  decompressed ≈ 175 GB); plan disk from the dry run, not from hope.
- **A speed bench that doubles as a regression test.** The bench times
  indexing, search, texture decode and model export and prints a
  **checksum of every result** — same checksums before and after a code
  change means same output. Performance work and correctness work share
  one harness.

### Recovering names

Files inside are identified by hashes (joaat, 64-bit name hashes), not
names. Recovery is layered, cheapest first:

1. Names embedded in the data itself (string tables, `<name>.#<tag>`
   strings inside resources).
2. Hash search: hash candidate names built from known vocabularies
   (the previous game's names, shader/parameter naming patterns, the
   game's own text tables) and keep matches — but validate statistically:
   with short hash spaces, chance matches are common, so a candidate
   naming scheme is only trusted if it beats a shuffled-words control
   run. SixNG dropped ~17 K audio names this way when the control
   showed a third of them were luck.
3. Community name dictionaries as a last resort (SixNG can import the
   gta6-namehash dictionary), clearly marked as the weakest source.

Unnamed stays unnamed: outputs carry the hash, and sidecars say which
layer a name came from (`stored` vs `search`).

## Stage 2 — Decode textures, including codecs with no specification

The standard formats are the easy half: BC1–BC7 with the console's
GPU tiling removed (AMD Gfx10 swizzle: tile mode 0 = `SW_64KB_D`,
modes 1–3 = `SW_4KB_S`, addrlib mip tails — ported from AMD's addrlib,
MIT). The instructive half is **BCPack**, the Xbox Series hardware
texture codec: one codec per BC format, **no public specification**,
holding the full-size image of ~12 % of the game's textures. The
method that cracked it, in order:

1. **Fit against ground truth you already have.** Most BCPack textures
   also store smaller mips in plain chunks. Decode a chunk with a
   candidate preset table, then score it against the *neighbouring
   mip downsampled* — a correct decode of mip 0 must agree with mip 1
   averaged. SixNG reports these scores in **dB** everywhere (typical
   good fits: 27–50 dB depending on format; an exact layout match on a
   float texture is "mips 1–5 are exact 2×2 averages").
2. **Fit the leftovers by continuity.** Blocks whose reference chain
   starts inside the unknown region can't be scored against a
   neighbour; fit them by making block edges continuous with their
   decoded neighbours instead — and know this fit is weaker (one BC7
   pass fitted by edges alone left a constant per-channel offset, blue
   shifted up to 129 levels; scoring against decoded indices fixed it).
3. **Count coverage honestly.** A chunk-table check over the whole
   store gives the real number: 357 K textures, mip-0 coverage climbing
   86.8 % → 99.4 % → 99.94 % → 99.97 % as BC1, BC7, BC4/BC5 and BC6H
   fell, reported **per category** (maps 99.2 %, vehicles 98.9 %, UI
   91.1 % …) so the weak spots are named, not averaged away.
4. **Degrade gracefully, and flag it.** A chunk that won't decode falls
   back to the largest smaller mip stored plainly (`mip_used` recorded
   in the sidecar) or to a flat fallback colour **flagged**
   `texture_fallback` in `model.json`. Store-wide decode marks every
   texture `complete`, `partial` or `bcpack_only`. Nothing silently
   ships as a blank or a guess.
5. **Verify visually, on real content.** Every layout claim in the
   README is paired with "checked on UI images, atlases, billboards,
   vehicle detail maps" — numeric agreement plus eyes on the result.

The same fit-and-verify loop solves the smaller mysteries: unknown
tiling patterns for 3D textures were found by **trying every bit
order** and keeping the one whose brick seams are as smooth as the
interior (wrong orders are 2.5–3× rougher at the seams); a wrong mip
count in store descriptors (undercounting on ~44.9 K textures) showed
up as a scrambled band across the top of the image — the picture
itself was the bug report.

### Data hiding inside models

Two patterns worth knowing before you call a texture "missing":

- **Tint palettes.** Almost every map model's `tintpalettetex` slot
  points at a one-row RGBA8 palette *embedded in the model itself*
  (13–2,051 colours, rows of colour variants). The vertex colour's
  blue channel is the palette index, so the GLB carries the tint as
  `COLOR_0` = the palette entry, and viewers multiply it in: white
  pool tiles come out pool-blue. Per-instance row choice travels in
  the placement data (`tint_row`).
- **De-duplication tables.** The install stores identical textures
  once; a table (magic `EDUP`: dropped hash → kept hash) resolves the
  rest. ~7.8 K model-referenced hashes existed in no store until the
  dedupe tables were read. When a reference resolves nowhere, look for
  the indirection table before concluding the asset is absent.

## Stage 3 — Export geometry exactly, with provenance

Two export modes, two contracts:

- **Exact-geometry mode** (for comparison and measurement): one named
  entry, one physical drawable slot, nothing else. It does **not**
  substitute another slot, enumerate siblings, assemble a vehicle, or
  include embedded drawables. It keeps triangle order and winding —
  including degenerate triangles — and decodes stored normals without
  rebuilding them. Unknown axis modes, broken indices or unsupported
  packing are an **error before the GLB is created**, never a partial
  file. Materials, skinning and animation are omitted *by design* and
  the mode says so.
- **Full export**: one GLB per LOD, Y-up, metres, every UV set
  (UV0–UV3), tangents where the mesh has them, skeleton as glTF joints
  with correct pivots, skin weights through the model's bone palette.
  Axis conversion is stated once and repeated in every sidecar:
  source is RAGE Z-up right-handed; `glb(x, y, z) = rage(x, z, −y)`.

**Every export carries a sidecar.** Beside each `model.glb` sits a
`model.json` (name, source streams, vertex/triangle counts, coordinate
system, per-mesh materials and UV sets, skeleton, embedded textures)
and a `materials.json` (shader, textures by slot with guessed roles,
parameter values by name where known). A top-level `manifest.jsonl`
gets one line per exported item. Entry IDs in filenames
(`<name>_<offset>`) keep every output traceable to its source bytes.
When a decoder bug is found, the README's habit is the one to copy:
name the date, name the affected exports, say **"re-export those"** —
stale outputs are a known state, not a secret.

## Stage 4 — Publish the library (the LeonidaPedia pattern)

Extraction is only half the work; 139,508 models nobody can browse
might as well not exist. The publishing pattern:

- **One format for the web: GLB** (binary glTF) with **meshopt**
  geometry compression and compressed textures. Every model gets
  **one rendered picture** at export time — the thumbnail grid is the
  interface; nobody downloads 5 GB to find one chair.
- **Per-model metadata, in the game's own units:** bounding box in
  metres (Y-up), triangle count, file name, category. Category pages
  lead with the numbers (models, how many are linked to a wiki page,
  total download size, largest, most triangles) and let you search by
  file name and sort by size.
- **Assemble what the game assembles:** vehicles in each stock
  configuration the game lists, characters in each entry of their
  outfit list — the library shows the thing, not the parts bin, and
  keeps the parts as their own entries too.
- **A downloads catalog with checksums:** every file listed in one
  JSON catalog (`id`, `kind`, `group`, `title`, `url`, `format`,
  `bytes`, `sha256`, row/file counts, build). URLs carry a version, so
  a link always serves the bytes the catalog describes; a rebuild gets
  a new URL. The whole dataset is also offered as **one SQLite
  database** (entity/edge link graph) plus a read-only API — three
  doors into the same data: browse, download, query.
- **Publish the gaps with the goods.** Every category page carries a
  "How these models were made, and what is missing" section: strand
  hair is not in the export (the game draws it as strands), clothing
  with no stored colour shows grey or white, skin under clothing is
  untinted, interiors and map pieces are shown one at a time rather
  than placed, terrain and far-distance building versions were not
  exported, and a few files are degenerate. Stating the holes on the
  page is what makes the rest trustworthy.

## Standing cautions

- **WebP textures black-screen Apple webviews.** LeonidaPedia ships
  WebP textures inside its GLBs — fine for their site, dangerous for
  ours: in the Legend of Silka castle build (2026-11-26), a single
  WebP plate silently froze the draw loop on iPhone/iPad while Android
  played fine. **Standing rule: no WebP in anything a tester opens on
  Apple hardware** — convert textures to PNG/JPEG when a model from an
  extracted library is headed for an iPhone-facing web build, and keep
  a try/catch around the draw loop so one bad image can never freeze
  the scene.
- **DDS keeps the original BC data** (untiled, not re-encoded) — prefer
  it when the texture itself is the deliverable; PNG (mip 0) is the
  sharing/preview format.
- **Normal maps are DirectX convention** (green down) out of this
  pipeline: invert G for glTF/Blender/OpenGL consumers.
- **Dates on fixes matter.** Both references date every decoder fix
  and name which earlier exports it invalidates. Do the same, or your
  library quietly fills with pre-fix output.

## Done test

An extraction or publishing job done with this skill is done when:

- The index reports its **byte coverage**, and any drop from the last
  run is explained.
- Every decoded texture family has a **numeric verification** (mip vs.
  mip in dB, or an exactness check) *and* a visual check on real
  content — not just "it ran."
- Coverage is stated **per category**, with the weak categories named;
  undecodable items are flagged in the sidecar (`texture_fallback`,
  `partial`, `mip_used`), never silently blank.
- Exports carry **sidecar metadata** (source entry ID, counts, axes,
  materials) and the run wrote a **manifest**.
- Anything published has a **checksum catalog entry** and a written
  **gaps list** on the page.
- No game data was committed to git; output lives in the work folder.

## Attribution

Techniques distilled in our own words from two sources studied
2027-01-01; no code, assets, or passages were copied from either.

- **SixNG** by its contributors — https://github.com/REDCANDLEKILLER1/SixNG
  (the owner's fork; upstream SixNG is GPL-3.0 — see its `LICENSE` and
  `THIRD_PARTY_NOTICES.md`, which also credit AMD addrlib (MIT) for
  the Gfx10 swizzle rules, bcpack-rs and rage9-re (MIT/Apache-2.0) and
  the gta6-namehash dictionary (MIT)). The indexing, codec-fitting,
  exact-export and sidecar material above is a summary of its README's
  method, rewritten as transferable practice.
- **LeonidaPedia** — https://leonidapedia.wiki/models/characters and
  the model library at https://leonidapedia.wiki/models/ (plus its
  downloads catalog and developer pages). The publishing pattern,
  library figures and documented export gaps are theirs; the library
  itself was built from GTA VI Xbox build 1.0.2.1 game files.
- The WebP/Apple caution is the owner's own production lesson (Legend
  of Silka castle build, 2026-11-26), also stated in this repo's
  standing rules.
