---
name: no-comments
description: Use after code and checks pass to run comment-sicko on the unit diff, fix accepted findings, and encode claimed constraints.
---

<!-- Adapted from pstack, Copyright (c) 2026 Lauren Tan (MIT). -->

# No comments

Spawn `comment-sicko`, act on accepted findings, and encode claimed constraints.

## Scope

Use the files or diff that the caller gives. If none is given, use the current diff against `main`, including the working tree.

## Steps

1. Spawn the `comment-sicko` subagent with the scope. Do not restate its rules.
2. Check its report and `git diff`. Reject any application-code edit or out-of-scope edit.
3. Also reject deletions of valid keep-list comments, wrong `MUST KILL` reasons, and flags on kept intentional code. Keep reshape flags on our-code surprises actionable, and do not restore those comments.
4. Check for missed lint or type suppressions in scope. Keep correctness or safety suppressions as actionable `MUST KILL` flags.
5. Before you accept or reject a thin `IMPORTANT` or `do not remove` comment, trace the symbol and check git history with `git log -S` or `git blame`. Restore a deleted comment only with an exact keep-list rule and proof of an external constraint we cannot change. Do not restore an unclear deletion. Delete a kept comment if tracing disproves it or leaves it unclear.
6. If you reject the report, revert its edits and rerun `comment-sicko` once with the failure named. If a second report fails, revert it, report the failure open, and stop.
7. Fix trivial accepted flags directly. Delete a dead path, drop an unused parameter, or call the real API.
8. If a fix needs a shape change, load the `architect` skill once for the accepted flags and nearby code. Stop at the sketch, then write code in the next step.
9. Implement the smallest root-cause fix inside scope. Delete every named workaround instead of adding symptom guards. If the root cause sits outside scope, land the smallest in-scope fix and report the rest open.
10. Check constraint comments such as `do not remove`, `do not change wording`, or `talk to X before changing`. Keep external constraints that we cannot change. For our own code, offer the cheapest in-scope type, runtime check, test, or lint rule and wait for user approval. If approved, add that check and delete the comment. If not approved, delete the comment, report the constraint open, and note out-of-scope work.
11. Rerun the unit checks after the last edit.

## Report

List these items in your final reply:

- Deletion count, restored comments, and reruns.
- Any `architect` sketch and implemented fixes.
- Offered checks, added checks, unenforced constraints, and open work.

## Done

Check all four conditions before you stop:

- `comment-sicko` finished cleanly.
- Accepted flags are fixed or reported open.
- Unit checks pass after the last edit.
- `senpai lint comments` prints no unexplained narration comments.
