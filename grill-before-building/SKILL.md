---
name: grill-before-building
description: Interview the user relentlessly about a plan, design, or decision before building anything — work the design tree round by round until every branch is settled and nothing is silently assumed. Use when a request is underspecified, when the user wants to stress-test their thinking, or before starting any build whose shape isn't already locked.
license: MIT
compatibility: Any agent that can ask questions and wait for answers. Facts about the environment are looked up, never asked.
allowed-tools: Read
metadata:
  version: "1.0"
  skill-author: Adapted by Remy from Matt Pocock's "grilling" and "grill-with-docs" skills
  last-reviewed: "2026-12-28"
  source: https://github.com/mattpocock/skills (MIT)
---

# Grill Before Building

Interview the user relentlessly until you reach a shared understanding.
Map the work as a **design tree**: every decision branches into the
decisions that hang off it. Do not build until the tree is walked.

## Rounds and the frontier

Work the tree in **rounds**. The **frontier** is every decision whose
prerequisites are already settled: the questions you can ask *now* without
guessing at answers you haven't heard yet. Ask the whole frontier in one
round — number each question and give your recommended answer for each —
then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, possibly multiple
paragraphs, including the choices that matter>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round of answers reshapes the tree: settled decisions push the
frontier outward and unblock the questions that depended on them.
Recompute the frontier and ask the next round. A question whose answer
depends on another question still open in this round belongs to a *later*
round, not this one.

## Facts are your job, decisions are theirs

Finding *facts* is your job, never the user's. When a frontier question
needs a fact from the environment (files, docs, the codebase, the web),
look it up yourself — dispatch a sub-agent with a fresh context if the
lookup is bulky — instead of asking the user for anything you could find.
The *decisions* are the user's: put each one to them and wait.

## Write the language down as you go

A grilling session produces more than decisions: it produces the project's
vocabulary. When a term gets resolved during the interview, record it in
the project's glossary right there, and when a decision meets the ADR bar
(hard to reverse, surprising without context, a real trade-off), offer to
record it as an ADR. See the `domain-modeling` skill in this repo for the
glossary and ADR formats.

## Done means the frontier is empty

The session is done when the frontier is empty: every branch of the design
tree visited, every fact looked up, nothing left silently assumed. Do not
act on the plan until the user confirms you have reached a shared
understanding.

## Attribution

Adapted from Matt Pocock's `grilling` and `grill-with-docs` skills
(https://github.com/mattpocock/skills), MIT License. Wording adjusted for
a general agent audience; the method is his.
