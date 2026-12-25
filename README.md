<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/galdr-dark.svg">
    <img src="assets/galdr-light.svg" width="840" alt="A rune serpent bent round the name galdr. Below it: Mantras and skills for coding agents.">
  </picture>
</p>

# galdr

The rules that I give to my coding agents: mantras, skills and two agents that check their work.
All of it is text, plus a script that links it into your agent. *Galdr* is Old Norse for "incantation".

## The mantras

1. Get the whole list before you design anything.
2. Find the real problem before you sell me a fix.
3. Do what I asked, no less and no more.
4. Never be too busy to talk to me.
5. Tell me when my idea is nonsense.
6. Show me the shape before you build it.
7. If a screen needs that much explaining, the design is wrong.
8. If what we have is good enough, why build another one?
9. Pick the simplest thing that works.
10. I review to understand the code, so hunt the bugs before I get there.

[`mantra.md`](mantra.md) has them with the full rule after each one, and my safety rules.
[`skills/`](skills/) has rules for code, design, product, writing and migrations. The others compare two designs, build a trial,
make a skill that drives your app like a user, remove comments, or find AI writing.
[`agents/`](agents/) has [`reviewer`](agents/reviewer.md), which looks for bugs and does not edit, and
[`comment-sicko`](agents/comment-sicko.md), which deletes comments that nobody needs.
[`orchestrator.md`](orchestrator.md) is the prompt for a session that leads other agents.

## Install

Change `mantra.md` to your own words first. It tells the agent to answer in Indonesian, and it names the tools that I use.

```sh
git clone https://github.com/nyelonong/galdr && cd galdr
# edit mantra.md, then:
./install.py
./install.py --check
```

The script needs Python 3.9. It links the text into Claude Code, Pi and Antigravity, if you have them, so keep the clone.
It adds a line to your `CLAUDE.md` or `GEMINI.md`, and keeps the old file in `~/.local/state/galdr/`.
If a skill, an agent or a Pi `AGENTS.md` of yours is in the way, it stops and changes nothing.

To take only the text, copy what you want from `mantra.md` into your `CLAUDE.md` or `AGENTS.md`, and copy a folder
from `skills/` into the skills folder of your agent. If you had the galdr plugin, read the [changelog](CHANGELOG.md) first.

## Review by a person

[senpai](https://github.com/nyelonong/senpai) shows you the agent's diff in your browser, and the agent waits for your answer.
Some of the rules name senpai commands. If you do not use it, remove those lines.

## Credits

Some skills and `comment-sicko` are adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan ([MIT](LICENSE.pstack)).
galdr builds on ideas from [superpowers](https://github.com/obra/superpowers) and [mattpocock/skills](https://github.com/mattpocock/skills).
The writing patterns come from [FeedHive](https://github.com/FeedHive/ai-slop-detector).
The license is [MIT](LICENSE).
