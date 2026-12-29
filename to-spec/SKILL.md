---
name: to-spec
description: Turn the current conversation into a written spec — problem, solution, user stories, implementation and testing decisions, out of scope — by synthesizing what has already been discussed, with no new interview. Use when a plan or design discussion needs to become a durable spec an agent or engineer can build from.
license: MIT
compatibility: Any agent with access to the conversation and the codebase. Publishing target (issue tracker or spec file) is the project's choice.
allowed-tools: Read Write
metadata:
  version: "1.0"
  skill-author: Adapted by Remy from Matt Pocock's "to-spec" skill
  last-reviewed: "2026-12-28"
  source: https://github.com/mattpocock/skills (MIT)
---

# To Spec

Take the current conversation context and codebase understanding and
produce a spec. Do NOT interview the user; just synthesize what you
already know. (If the conversation hasn't settled the design yet, that's
what the `grill-before-building` skill is for — run that first.)

## Process

1. Explore the repo to understand the current state of the codebase, if
   you haven't already. Use the project's domain glossary vocabulary
   throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature.
   Existing seams should be preferred to new ones. Use the highest seam
   possible. If new seams are needed, propose them at the highest point
   you can. The fewer seams across the codebase, the better — the ideal
   number is one.

   Check with the user that these seams match their expectations.

3. Write the spec using the template below, then publish it where the
   project keeps specs: its issue tracker if one is in use (apply the
   project's "ready for work" label if it has one), otherwise a spec file
   in the repo (e.g. under `docs/specs/`).

## Spec template

```md
## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the
format of:

1. As an <actor>, I want a <feature>, so that <benefit>

Example: "As a mobile bank customer, I want to see balance on my
accounts, so that I can make better informed decisions about my
spending."

This list should be extremely extensive and cover all aspects of the
feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up
being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more
precisely than prose can (state machine, reducer, schema, type shape),
inline it within the relevant decision and note briefly that it came from
a prototype. Trim to the decision-rich parts — not a working demo, just
the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior,
  not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.
```

## Attribution

Adapted from Matt Pocock's `to-spec` skill
(https://github.com/mattpocock/skills), MIT License. The publishing step
was generalized from his tracker-specific setup; the template and method
are his.
