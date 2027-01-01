# Reference — sources, figures, and the verification vocabulary

Companion to [SKILL.md](SKILL.md). Everything here was read directly
from the two sources on 2027-01-01; figures are the sources' own,
dated by their pages (game build 1.0.2.1, library updated 2026-12-04).

## Saved references (the owner's links — keep these)

- SixNG extractor: https://github.com/REDCANDLEKILLER1/SixNG
- LeonidaPedia characters in 3D: https://leonidapedia.wiki/models/characters
- LeonidaPedia model library index: https://leonidapedia.wiki/models/
- LeonidaPedia downloads catalog: https://leonidapedia.wiki/downloads/
  (machine-readable form: `downloads/index.json` — id, kind, group,
  title, url, format, bytes, sha256, rows/files, date, build)

## SixNG — what was studied

- `README.md` in full (2,303 lines): exact-geometry export contract,
  the Status table (per-system state with dated fix notes), setup,
  disk-space table, CLI conventions (one JSON document on stdout,
  NDJSON progress on stderr, `{"ok":false,...}` + exit 1 on error),
  GUI pages, output layout, downstream-consumers tables (game engines,
  BeamNG.drive, Assetto Corsa / Custom Shaders Patch), repo layout
  (one core library crate + CLI crate + GUI crate), Metal 4 notes.
- `THIRD_PARTY_NOTICES.md`: GPL-3.0 for SixNG itself; AMD addrlib
  (MIT) ported for Gfx10 mip placement/swizzle; bcpack-rs and
  rage9-re (MIT/Apache-2.0); Microsoft silicon-rans tables (MIT)
  inside bcpack-rs; metal-rust (Apache-2.0); gta6-namehash dictionary
  (MIT, importable, no data bundled).
- Repo shape: `crates/sixng-core`, `crates/sixng-cli`,
  `crates/sixng-gui`, `docs/images/` (screenshots only — the docs are
  the README), `scripts/` (Blender helpers: facerig, hair curves,
  rigify, raw materials, armature simplify; a Metal-Rust pin checker
  wired into CI).

Key figures (SixNG README): install ≈ 224 GB; `levels.rpf` index =
523,532 entries / 1.12 M zlib streams / 98.3 % byte coverage / ~3 min;
236,604 entries named; work/index ≈ 3.3 GB with scan segments kept for
in-place upgrades; bulk texture stores = 357 K textures; placements =
2,249,490 entities in 30,785 map files, 95 % resolved to named models;
grooms = 20,010 strand grooms, 5.57 M strands; text = 4.21 M strings;
audio ≈ 1,300 hours in 7,160 banks.

## LeonidaPedia — what was studied

- Homepage, the model library index (`/models/`), the category pages
  for characters and vehicles (same template across categories), one
  character page, the downloads page and the developer page
  ("Use the data": JSON catalog, SQLite schema, read-only API + MCP).
- Library totals: **139,508 models, 107 GB of GLB, ~1,979 M
  triangles.** Categories: vehicles 4,526 · vehicle parts 12,350 ·
  weapons 973 · characters 2,391 · people 875 · animals 2,167 ·
  clothing 3,273 · heads 2,590 · props 21,958 · interiors 29,331 ·
  map pieces 59,074.
- Export recipe stated on every category page: GLB with
  meshopt-compressed geometry and WebP textures, one render per model,
  sizes in metres as stored, Y-up; vehicles assembled per stock
  configuration, people/animals per outfit-list entry.
- Documented gaps (their words, paraphrased in the skill): strand
  hair missing; uncolored clothing grey/white; skin under clothing
  untinted; interiors/map pieces unplaced; terrain and far-LOD
  buildings not exported; a few degenerate or head-only files.
- Downloads: 716 files, 72.92 GB, each catalogued with SHA-256;
  versioned URLs; the whole game also as one 52-table SQLite database
  joined through an entities/edges link graph.

## Verification vocabulary (borrowed from SixNG's practice)

- **Byte coverage** — share of an archive's bytes the index accounts
  for. The index's headline health number.
- **dB agreement** — decode quality scored as agreement between a
  decoded mip and the next mip downsampled (PSNR-style). Working
  ranges seen: ~27–50 dB for fitted BCPack codecs, 60–68 dB for clean
  uncompressed layouts, "exact" for float chains that match to the
  bit. A layout hypothesis that scores in the low teens is wrong, and
  the number says so before your eyes do.
- **Seam test** — for an unknown tiling/bit order: neighbours across a
  block boundary should differ no more than neighbours inside a block.
  Wrong orders measured 2.5–3× rougher at the seams.
- **Control run** — for hash-name recovery: run the same search on
  shuffled words; keep only schemes that beat chance by a wide
  margin.
- **Checksum bench** — time the pipeline stages and checksum every
  result; identical checksums across a code change = identical
  output.
