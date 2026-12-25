---
name: architect
description: Use before non-trivial code or on the Sketch path to design types, boundaries, and two competing shapes before editing.
---

<!-- Adapted from pstack, Copyright (c) 2026 Lauren Tan (MIT). -->

# Architect

Design the types, signatures, and module boundaries before you write code.

## Steps

1. Trace every file, module, data store, API boundary, and caller that the change touches from real source.
2. Sketch two genuinely different shapes with their types, signatures, module boundaries, and state owners.
3. Pick the shape where state has one owner, each task has one path, and callers know least.
4. If workarounds repeat, redesign the root boundary instead of patching callers.
5. Present the sketch on one screen. Put your recommendation first labeled `(Recommended)`. Include a comparison table of both shapes and a Mermaid diagram when it clarifies flow or boundaries.
6. On the Sketch path, save this on its task with `senpai task sketch <id> <file> --work <work id>`. Show it with `senpai open`, then wait for user approval before editing code.
7. Keep the approved shape while you implement. If code exposes a design flaw, update the sketch and get user approval before changing direction.

## Done

Check all three conditions before you edit production code:

- Touched systems are traced from real source.
- Two shapes are compared with one clear recommendation.
- The user approved the sketch.
