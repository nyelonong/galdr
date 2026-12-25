# Working on galdr

galdr is text for coding agents, with an installer. The README says what each part is.

- Keep skills generic. A command, path or name of one project belongs in the `AGENTS.md` of that project.
- The description of a skill says only when to load it. The body says what to do, and when it is done.
- In a mantra, the bold sentence is the owner's. Do not rewrite it.
- When a mantra changes, change its English sentence in the README too. The galdr card on discoverd.io has a copy of the same list.
- After a change to `agents/` or `orchestrator.md`, run `./install.py` again. Pi and Antigravity use a generated copy.

Run these before a commit:

```sh
python3 testing/mantra-test.py      # the safety sentences are still in mantra.md
python3 testing/install-test.py     # the installer, in a temporary home folder
```

If you use galdr with your own rules, change the list of sentences in `testing/mantra-test.py` too.
