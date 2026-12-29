---
name: memory-lint-and-filing
description: Keep an LLM-maintained memory/wiki store healthy over time — a periodic lint pass that hunts contradictions, stale claims, and orphan pages, plus the habit of filing good answers back as pages so knowledge compounds instead of evaporating. Use when you maintain a persistent Markdown memory, wiki, or notes store for a user or project, or when setting up a maintenance routine for one.
license: MIT
compatibility: Any agent with read/write access to a Markdown memory store that has (or can grow) an index file and an append-only log.
allowed-tools: Read Write
metadata:
  version: "1.0"
  skill-author: Remy (original; pattern credited to Andrej Karpathy's LLM Wiki idea file)
  last-reviewed: "2026-12-28"
  source: Pattern from https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f — written fresh here, not copied.
---

# Memory Lint & Filing

A memory store an agent maintains — summary pages, entity and concept
pages, an index, a log — is a **persistent, compounding artifact**. Left
alone it rots: facts age, two pages start disagreeing, pages get written
and never linked. Two maintenance operations keep it trustworthy. They
are the difference between a wiki and a pile of notes.

The pattern this skill implements — raw sources the agent reads but
never edits, a wiki the agent owns, and a schema/conventions file that
tells the agent how the store works — comes from Andrej Karpathy's
"LLM Wiki" idea file (linked in the front matter). The operations below
are written for any store shaped like that, whatever tool views it.

## Operation 1 — the lint pass

Run on a schedule (weekly is a good default) and whenever a session
notices the store contradicting itself. Work through the whole store,
index first:

1. **Contradictions.** Find pages that state incompatible facts about
   the same thing — a date, a status, a decision, a name. Report each
   pair with both quotes. Do not silently pick a winner: the newer,
   better-sourced claim usually wins, but a contradiction about a
   person's *decision* is settled by the person, not by you.
2. **Stale claims.** Flag claims whose own text says they were time-boxed
   ("as of March", "currently planned") and whose time has passed, and
   claims superseded by a later page. Mark them superseded *in place*
   with a pointer to what replaced them — never quietly rewrite history;
   the trail of what was believed when is part of the store's value.
3. **Orphan pages.** Pages no index entry and no other page links to.
   Either link them from where they belong or, if they were a dead end,
   say so in the report and let the owner decide. An unfindable page is
   the same as a lost one.
4. **Index drift.** Entries pointing at pages that moved or vanished;
   pages that exist but never made the index. Fix the index — it is the
   map every future session navigates by.
5. **Missing cross-references.** Pages that clearly discuss an entity or
   concept that has its own page, without linking it. Add the link.

**Report format:** one short section per category, each finding as
*finding → evidence → what you did or what you need decided*. Fix the
mechanical things (index drift, missing links, superseded markers)
yourself; bring contradictions about decisions and orphan deletions to
the owner. Log the pass in the store's log file: date, pages scanned,
findings per category, fixes applied.

## Operation 2 — file the answer

When a question takes real work to answer — digging through sources,
reconciling records, checking the live state of something — the answer
is an asset. Chat scrolls away; a page stays.

**File it when** the answer is reusable (likely to be asked again, or to
be built on), non-obvious (it cost investigation, not recall), and
sourced (you can say where each load-bearing fact came from).

**How:** write it as a page (or a clearly-headed section of the page it
belongs to), dated, with sources named; link it from the index; add a
one-line entry to the log. Grade the claims as you file — *verified*,
*self-claimed*, *not found* — so a future reader knows how much weight
each line can carry.

**Don't file** small talk, one-off lookups, or anything the owner hasn't
chosen to keep. Filing is curation, not transcription.

## Standing rules

- **Raw sources are read-only.** If the store distinguishes source
  material from agent-written pages, never edit the sources to make the
  wiki agree with itself. Fix the wiki.
- **Never delete a superseded claim without a marker.** Replace-and-point
  beats erase; the next agent needs to know the claim *changed*, or it
  will re-derive the old one from stale references.
- **A lint report with zero findings is a valid result** — say so
  plainly rather than inventing work.
