---
name: create-verification-skill
description: Use only when the user asks to create a project-local verification skill or scripted harness to drive an app like a user.
---

<!-- Adapted from pstack, Copyright (c) 2026 Lauren Tan (MIT). -->

# Create a verification skill

Create a project-local skill that drives the real app like a user and captures proof.

Write for the next agent that reads the skill cold mid-task.

## 1. Interview the repo, not the user

Answer these five points from the codebase, and ask the user only what you cannot observe:

- **Surface**: web UI, CLI, TUI, desktop app, API, mobile app, or library.
- **Run**: local start command from package scripts, Makefile, or docs, plus ports, environment variables, seed data, and auth.
- **Drive**: existing specs or PTY helpers first, else browser CDP, tmux or PTY, or HTTP calls.
- **Observe**: screenshots, terminal logs, response bodies, logs, exit codes, and database state.
- **Isolate**: whether two instances can run side by side with separate ports, data directories, and profiles.

If the checkout fails to build or start as-is, fix that first or report the exact failure.

If an unrelated missing asset blocks startup, create it as temporary verification scaffolding and delete it during cleanup.

## 2. Generate the skill

Check whether the repo already uses `.agents/skills/` or `.claude/skills/`. Default to `.agents/skills/verify-<app>/SKILL.md`. When Claude Code also works in the repo, add a relative symlink at `.claude/skills/verify-<app>`.

Include YAML frontmatter with `name: verify-<app>` and a concrete `description` naming the app, surface, and trigger.

Write these six concrete sections with no placeholders:

- **Start**: exact start command, usable ready condition from an empty data directory with migrations and seed data, and teardown. For a CLI or TUI, build once and start each drive in an isolated PTY or tmux session.
- **Doctor**: one read-only check for running process, right build version, port ownership, and valid auth.
- **Drive**: exact commands and selectors from this repo. Use stable handles such as ARIA labels, data attributes, prompt strings, or routes.
- **Evidence**: real user paths, action plus resulting state, and side effects. Mock only at production boundaries. Observe what dry-run modes actually skip instead of trusting their name.
- **Cleanup**: tear down only processes and scratch state that your run started. Never kill by process name, and keep proof artifacts intact.
- **Helpers**: executable scripts in the skill folder with exact usage examples in the skill body.

## 3. Seed the feature map

Create `features/README.md` plus three to five feature files from routes, commands, menus, or docs.

When you write the feature map files, read [references/feature-map-example.md](references/feature-map-example.md) for the exact index and feature-file contract.

Each feature file uses four H2 headings in order: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, and `Gotchas`.

If seed data lacks a precondition, fail the journey and log the reason in `Gotchas`. Never weaken a journey to make it pass.

## 4. Prove the generated skill

Run the generated instructions end to end once: start, doctor, drive one mapped feature, capture proof, and clean up.

Check that proof artifacts still exist after cleanup. Run cleanup after failed attempts too so broken runs leave no stray processes.

List any setup step a stand-in environment did that the real target will not.

## 5. Maintenance note

Tell the user to update the feature map whenever routes, commands, or user flows change.

## Done

Check all four conditions before you stop:

- `verify-<app>/SKILL.md` and `features/` exist with no placeholders.
- One end-to-end run passed from start through cleanup.
- Cleanup left no stray processes or scratch state.
- Proof artifacts still exist at the named path after cleanup.
