---
name: tdd
description: Test-driven development — the red → green loop done so the tests are worth keeping. Covers what a good test is, seams (where tests go), the anti-patterns that make tests worthless, and the rules of the loop. Use when building features or fixing bugs test-first, when "red-green-refactor" comes up, or when writing integration tests.
license: MIT
compatibility: Any language or test framework. The examples are TypeScript; the rules are not.
allowed-tools: Read Write Bash
metadata:
  version: "1.0"
  skill-author: Adapted by Remy from Matt Pocock's "tdd" skill
  last-reviewed: "2026-12-28"
  source: https://github.com/mattpocock/skills (MIT)
---

# Test-Driven Development

TDD is the red → green loop. This skill is the reference that makes that
loop produce tests worth keeping: what a good test is, where tests go,
the anti-patterns, and the rules of the loop. Every section applies on
every cycle: consult them before and during the loop, not after.

When exploring the codebase, read `GLOSSARY.md` (if it exists) so test
names and interface vocabulary match the project's domain language, and
respect ADRs in the area you're touching.

## What a good test is

Tests verify behavior through public interfaces, not implementation
details. Code can change entirely; tests shouldn't. A good test reads
like a specification: "user can checkout with valid cart" tells you
exactly what capability exists, and it survives refactors because it
doesn't care about internal structure.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for
mocking guidelines.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you
observe behavior without reaching inside. Tests live at seams, never
against internals.

**Test only at pre-agreed seams.** Before writing any test, write down
the seams under test and confirm them with the user. No test is written
at an unconfirmed seam. You can't test everything, so agreeing the seams
up front is how testing effort lands on the critical paths and complex
logic instead of every edge case.

Ask: "What's the public interface, and which seams should we test?" Give
each proposed seam a one-line note on what it catches and what it misses.

When the shape of that interface is itself in question — how deep the
module is, where the seam belongs, what the interface should expose —
settle the vocabulary and the module shape first (the `domain-modeling`
skill in this repo covers the shared terms) before writing tests against
a shape that's about to move.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private
  methods, or verifies through a side channel (querying the database
  instead of using the interface). The tell: the test breaks when you
  refactor but behavior hasn't changed.
- **Tautological**: the assertion recomputes the expected value the way
  the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by
  hand the same way, a constant asserted equal to itself), so it passes
  by construction and can never disagree with the code. Expected values
  must come from an independent source of truth: a known-good literal, a
  worked example, the spec.
- **Mock drift**: a boundary mock returns, raises or writes something the
  real dependency never would, so the test passes against behaviour that
  doesn't exist. Take the mock's behaviour from an independent source of
  truth too: a recorded response, the dependency's docs or types, a
  contract test.
- **Horizontal slicing**: writing all tests first, then all
  implementation. Bulk tests verify *imagined* behavior: you test the
  *shape* of things rather than user-facing behavior, the tests go
  insensitive to real changes, and you commit to test structure before
  understanding the implementation. Work in **vertical slices** instead:
  one test → one implementation → repeat, each test a **tracer bullet**
  that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough
  code to pass it. Don't anticipate future tests or add speculative
  features.
- **One slice at a time.** One seam, one test, one minimal implementation
  per cycle.
- **Refactoring is not part of the loop.** It belongs to the review stage
  (see the `code-review` skill in this repo), not the red → green
  implementation cycle.

## Attribution

Adapted from Matt Pocock's `tdd` skill
(https://github.com/mattpocock/skills), MIT License, including his
companion references [tests.md](tests.md) and [mocking.md](mocking.md),
reproduced in this folder.
