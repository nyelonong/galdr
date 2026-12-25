<!-- Adapted from pstack, Copyright (c) 2026 Lauren Tan (MIT). -->

# Feature map example

Use this layout for `features/README.md` and each feature file inside `verify-<app>/`.

## Example `features/README.md`

```markdown
# Notes verification map

Read this index before driving the app, then follow the matching feature file.

## Baseline preconditions

- Start Notes at `http://127.0.0.1:4173` with `NOTES_DATA_DIR=/tmp/notes-verify-$RUN_ID`.
- Seed notes titled `Quarterly plan` and `Grocery list`.
- Run `control-notes doctor` and check the URL, data directory, and build revision.
- Never drive an instance that this run did not start.

## Driving conventions

- Start every recipe from baseline state unless preconditions state otherwise.
- Prefer ARIA roles and accessible names over CSS selectors.
- Run browser actions through `control-notes browser`.
- Run terminal actions through `control-notes cli -- <command>`.
- Restore seeded data after mutations, and keep proof artifacts during cleanup.

## Proof and skip reporting

- Capture the user action and resulting state, not just the final screen.
- Save an ARIA snapshot and screenshot for UI, and command, output, and exit code for CLI.
- Check stored mutations from a second read-only view.
- Record the feature ID and entry point with every artifact.
- Report unreachable paths with the attempted command and missing precondition.

## Feature entry contract

Each feature file starts with an H1 title and one summary paragraph.
It then uses these four H2 sections in order:

1. `Sub-features`: short IDs with one line per behavior.
2. `How to get to it (user POV)`: every user entry point.
3. `Driving it with <harness>`: preconditions plus exact commands and observable results.
4. `Gotchas`: traps that can break or invalidate a run.

## Features

- [Create a note](./create-note.md) covers browser and CLI creation, cancel flow, and persistence.
```

## Example `features/create-note.md`

```markdown
# Create a note

Create note lets a user save a titled note from the browser or CLI, cancel a draft, and check it from a second view.

## Sub-features

- `create-open` opens a blank editor from each browser entry point.
- `create-save` saves a title and body.
- `create-cancel` discards an unfinished browser draft.
- `create-cli` creates the same note shape from the terminal.

## How to get to it (user POV)

- Choose the `New note` button in the browser toolbar.
- Press `n` in the browser while focus is outside an editable field.
- Run `notes create --title <title> --body <body>` in a terminal.

## Driving it with control-notes

Preconditions:

- Notes is healthy at `http://127.0.0.1:4173`.
- No note is titled `Release checklist`.
- `control-notes doctor` reports the expected URL and disposable data directory.

- **Open editor.** Run `control-notes browser click --role button --name "New note"`. A form named `Note editor` opens with focus in `Title`.
- **Save note.** Fill `Title` with `Release checklist`, fill `Body` with `Tag and publish`, and click `Save note`. Status `Note saved` appears and the heading reads `Release checklist`.
- **Check persistence.** Click `All notes`, then click `Release checklist`. The editor shows both saved values.
- **Cancel draft.** Open a new note, fill `Title` with `Discard me`, and click `Cancel`. The note list returns with no `Discard me` link.
- **CLI entry.** Run `control-notes cli -- notes create --title "CLI note" --body "Created from terminal" --format json`. Exit code `0` and stdout hold the new note ID and title.
- **Proof.** Reopen both saved notes from `All notes`, then capture `artifacts/create-note/list.aria.txt` and `artifacts/create-note/list.png`.

## Gotchas

- Pressing `n` inside a textbox types `n` instead of opening an editor.
- Titles are trimmed on save. Check the rendered title, not the draft input value.
- A save status alone is not proof. Reopen the note from the list.
- Delete `Release checklist` and `CLI note` during cleanup, but keep their proof artifacts.
```
