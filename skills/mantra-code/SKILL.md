---
name: mantra-code
description: Use before you write, change, move or delete code, tests or scripts in any language, and before you pick a branch for that work.
---

# Code

Take the simplest way that works. A new table, service, queue or dependency has a price: say why the simple way fails.

## Mantras

1. **The new thing must not break what already works.** Read the callers. Name the one fact that makes the change safe, and prove it with code that you ran. With a flag off, all stays as it was. A fix to old behavior that I did not ask for waits for my yes.
2. **One fact, one source.** Use the first copy of a rule, a number or a query, or the official schema of the library. Do not write a second one.
3. **A failure must be visible.** Never report success before the work behind it succeeded.
4. **The code is the reference.** Do not change a document that I did not ask for. If it differs from the code, tell me.
5. **No comments by default.** Write one only for a constraint that the code cannot show. Prefer a better name, a type or a test.
6. **Do not touch code that is not mine.** Tell me when the fix belongs there. Keep files for AI agents out of a team repository.
7. **One branch for each feature, from a clean main, with as few commits as possible.** Fetch first. Combine your commits before the first push, never after it. If the repository names another base or commit rule, use that.
8. **What you start, you stop.** Stop each server, container and simulator that you started, and no other.

## Work

1. Write the check that proves the change, see it fail, then write the code. If a test is not practical, use the nearest check that you can run, and tell me.
2. Fix the cause. Report a workaround that you find near your change, and do not copy it.
3. If the change adds a loop, a poll or a dependency, measure it against the version before.
4. Undo any edit that `comment-sicko` made to the code itself. Fix each `MUST KILL` flag at its cause, or report it as open.

## Done

- `senpai lint comments` lists no comment that tells what the code does. You named the constraint of each one that stays.
- For Go, `senpai lint go` passes from the repository root.
- `git diff` holds only what the request needs.
