---
name: prototype
description: Use on the Prototype path when one design, UI, timing, or behavior question can only be answered by a throwaway trial.
---

<!-- Adapted from pstack, Copyright (c) 2026 Lauren Tan (MIT). -->

# Prototype

Build a throwaway trial to answer one open question before writing production code.

You own the design decision, not shippable code. Speed beats polish here, so skip tests and production abstractions.

## Steps

1. Name the single decision to settle, such as layout, interaction, density, behavior, timing, or feasibility. If there is no open question, skip prototyping. A change that a person sees on a screen still needs a mockup, so load `mantra-design`.
2. Gather prior-art references and summarize directions for the user only when visual or interaction direction is open.
3. Build the prototype in an isolated scratch directory outside production source, such as `/tmp/`. Never stage or commit prototype files.
4. For visual questions, use plain HTML, CSS, and JavaScript or the lightest stack. For behavior or timing questions, write the smallest script that exercises the question.
5. When comparing two or three variants, put them behind one labeled switcher with buttons or keypresses.
6. Observe the prototype on the real surface. For UI, screenshot each variant, drive the interaction, and show the images beside the chat, or give their paths. In Rex, use `rex run -b "$REX_BLOCK" --split=right --interactive --focus=false -- leaf open <image>`. For behavior or timing, run the script and capture real output or timing.
7. Report the variants, observed evidence, tradeoffs, your recommendation labeled `(Recommended)`, and the scratch path. State plainly that the prototype is throwaway.

## Done

Check all three conditions before you stop:

- Observed evidence answers the single open question.
- Your reply states one recommendation and the scratch path.
- `git status` shows no prototype files in production source.
