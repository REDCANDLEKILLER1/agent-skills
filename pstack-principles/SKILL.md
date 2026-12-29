---
name: pstack-principles
description: "A reference page of 24 short engineering principles from Lauren Tan's (poteto) pstack — one-line rules for how much to build, where state and validation live, what counts as proof, and how parallel work stays sane. Consult when a decision matches a principle's trigger; steer work by naming the principle. Reference only: summaries in our words, not the original skills."
license: MIT
compatibility: Any agent. This is a reading/reference skill — it installs nothing and runs nothing.
allowed-tools: Read
metadata:
  version: "1.0"
  skill-author: Summarized by Remy from pstack by Lauren Tan (poteto), via cursor/plugins
  last-reviewed: "2026-12-28"
  source: https://github.com/cursor/plugins (pstack, MIT per its docs)
---

# pstack Principles — Reference

pstack, by Lauren "poteto" Tan (React core / React Compiler), ships 24
tiny skills whose entire payload is a named rule. The trick worth
stealing is the *steering*: because the agent has read the rule behind
the name, a human can redirect work with one phrase — "apply *prove it
works*" — instead of a paragraph of instructions. And a principle
citation only counts if the agent can name the decision it changed.

Below, each principle is summarized in our own words. For the full text,
read the originals in `cursor/plugins` under `pstack/skills/principle-*`
— the only authoritative source. (Third-party repos named "pstack" are
unofficial ports; don't install them.)

## How much to build, and when to rethink

- **Laziness Protocol** — Default to deleting code and making the
  smallest change that solves the actual problem; decide a thing once,
  in one place, rather than repeating the choice across the codebase.
- **Foundational Thinking** — Settle the core data shapes before writing
  logic, and ask what concurrent actors share before sharing anything;
  scaffold (tests, CI, shared types) goes first.
- **Redesign from First Principles** — When a new requirement arrives,
  design as if it had been there from day one instead of bolting it onto
  the old shape; propagate the change everywhere it touches.
- **Attack the Premise** — When two fixes sharing one assumption have
  both failed, stop fixing: write the shared premise down and test *it*
  before attempting a third fix.
- **Subtract Before You Add** — Remove dead code, redundant guards, and
  stubs before building; design for observed use, not imagined cases.
- **Minimize Reader Load** — Judge code by what a reader must hold in
  their head: collapse pass-through layers, shrink the scope of mutable
  state, derive values instead of syncing copies.
- **Outcome-Oriented Execution** — In a planned rewrite, converge on the
  target design and verify at declared checkpoints instead of keeping
  every intermediate state polished with throwaway compatibility code.
- **Experience First** — When implementation convenience fights the
  user's experience, the experience wins; fewer polished features beat
  more rough ones.
- **Exhaust the Design Space** — With no precedent to copy, build two or
  three competing prototypes and compare them side by side before
  committing.
- **Build the Lever** — For anything non-trivial, build the rerunnable
  tool (script, codemod, check) that does or proves the work, rather
  than doing it by hand; the tool is the artifact a reviewer can rerun.

## Where state, validation, and compatibility live

- **Model the Domain** — Put repeated rules into one structure (state
  machine, typed model, registry) instead of scattering conditionals;
  skip the abstraction when the shape is small and stable.
- **Boundary Discipline** — Validate and parse where data enters the
  system; inside, trust the types and keep business logic in pure
  functions behind a thin shell.
- **Type System Discipline** — Make illegal states unrepresentable:
  brand primitives that mean different things, parse external data at
  the boundary, derive types from the schema that owns the shape.
- **Make Operations Idempotent** — Design state-changing steps to
  converge to the same end state no matter where a previous run stopped;
  derive each step from current state, and write-then-rename.
- **Migrate Callers, Then Delete Legacy APIs** — Move every caller to
  the new API and delete the old one in the same wave; no compatibility
  layers when there are no external users to protect.
- **Separate Before Serializing Shared State** — When writers collide,
  first give each its own file/key/branch and merge at read time; reach
  for locks only when one shared writer is truly an invariant.

## What counts as proof

- **Prove It Works** — Verify against the real artifact — run the flow,
  read the actual value — never a proxy like "it compiles" or a
  self-report; script the check when you can.
- **Fix Root Causes** — Reproduce first, then trace to the first place
  the system went wrong; a guard is only a fix when the state it handles
  is legitimate, otherwise it hides the bug.
- **Sequence Verifiable Units** — Break multi-step work into small units
  that each end in a check; don't start the next unit until the current
  one is green, and order delivery so the sequence proves itself.
- **Test Behavior, Not Implementation** — Assert what callers can
  observe; a good test fails when behavior breaks and survives internal
  refactors. (Pairs with the `tdd` skill in this repo.)
- **Explain the Number** — Before trusting or reporting a measurement,
  name what limits it and rule out that it measured something else; keep
  the run count, spread, and limiter with the number.

## Keeping parallel work sane

- **Guard the Context Window** — Route bulk reading to sub-agents and
  keep findings, not raw payloads, in the main thread.
- **Never Block on the Human** — Proceed on reversible work and present
  the result for course-correction; reserve questions for irreversible
  actions (deletes, force-pushes, external sends).

## Meta

- **Encode Lessons in Structure** — If you've given the same instruction
  twice, turn it into a lint, check, or script instead of more prose;
  if the fix can be structural, the instruction was the symptom.

## Attribution

Principles by Lauren Tan (poteto), from pstack in
https://github.com/cursor/plugins (MIT per pstack's own docs). These are
one-paragraph paraphrases written for this repo — consult the originals
for the full rules.
