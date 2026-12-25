#!/usr/bin/env python3
"""Links the text of galdr into Claude, Pi and Antigravity. With --check it only names what differs."""
import json
import os
import re
import shlex
import shutil
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple, Union

ROOT = Path(__file__).resolve().parent
HOME = Path.home()
GONE = object()
START, END = "<!-- galdr:rules:start -->", "<!-- galdr:rules:end -->"
MARK, OLD_MARK = "# galdr-managed", ".galdr-managed"
BASES = {"claude": HOME / ".claude", "pi": HOME / ".pi/agent", "agy": HOME / ".gemini"}
PI_TOOLS = {"Read": ["read"], "Edit": ["edit"], "Write": ["write"], "Grep": ["grep"], "Glob": ["find", "ls"], "Bash": ["bash"]}
AGY_TOOLS = {"Read": ["read_file"], "Edit": ["edit_file"], "Write": ["write_file"], "Grep": ["read_file"], "Glob": ["read_file"],
             "Bash": ["run_command", "manage_task"]}
AGY_LEAD = ["read_file", "edit_file", "write_file", "run_command", "manage_task", "search_web", "ask_question", "schedule",
            "define_subagent", "invoke_subagent", "manage_subagents", "send_message"]
PI_HINT = " (Pi also reads APPEND_SYSTEM.md, a good place for your own text)"
BACKUP = HOME / ".local/state/galdr" / time.strftime("replaced-%Y%m%d-%H%M%S")


def agent(tool: str, source: Path) -> str:
    _, front, body = source.read_text(encoding="utf-8").split("---\n", 2)
    fields = dict(line.split(": ", 1) for line in front.strip().splitlines())
    names = [name for given in fields["tools"].split(", ") for name in (PI_TOOLS if tool == "pi" else AGY_TOOLS)[given]]
    more = [f"tools: {', '.join(names)}"] if tool == "pi" else [
        "subagent: true", "mainAgent: false", f"tools: [{', '.join(dict.fromkeys([*names, 'send_message']))}]"]
    return "\n".join(["---", MARK, f"name: {fields['name']}", f"description: {fields['description']}", *more, "---", "", body.strip(), ""])


def lead() -> str:
    front = ["---", MARK, "name: orchestrator", "description: Leads a project, and gives its tasks to subagents and tabs.",
             "subagent: false", "mainAgent: true", f"tools: [{', '.join(AGY_LEAD)}]", "---", ""]
    return "\n".join(front) + "\n" + (ROOT / "orchestrator.md").read_text(encoding="utf-8")


def with_rules(path: Path, text: str, line: str) -> str:
    block = f"{START}\n{line}\n{END}"
    if START not in text and END not in text:
        return (text.rstrip() + "\n\n" if text.strip() else "") + block + "\n"
    if (text.count(START), text.count(END)) != (1, 1) or text.index(START) > text.index(END):
        sys.exit(f"install: {path}: the galdr markers are broken; fix them by hand. Nothing was changed.")
    return text[:text.index(START)] + block + text[text.index(END) + len(END):]


def link_or_text_of_each_path() -> Dict[Path, Union[Path, str]]:
    out = {HOME / ".local/share/galdr/orchestrator.md": ROOT / "orchestrator.md"}
    for tool, base in BASES.items():
        if not base.is_dir():
            continue
        inner = base / "config" if tool == "agy" else base
        out.update({inner / "skills" / path.parent.name: path.parent for path in ROOT.glob("skills/*/SKILL.md")})
        for source in ROOT.glob("agents/*.md"):
            out[inner / "agents" / source.name] = source if tool == "claude" else agent(tool, source)
    if BASES["pi"].is_dir():
        out[BASES["pi"] / "AGENTS.md"] = ROOT / "mantra.md"
    if BASES["agy"].is_dir():
        out[BASES["agy"] / "config/agents/orchestrator.md"] = lead()
    return out


def ours(path: Path) -> bool:
    if path.is_symlink():
        return Path(os.path.realpath(path)).is_relative_to(ROOT)
    if path.is_dir():
        return (path / OLD_MARK).is_file()
    head = f"---\n{MARK}\n".encode()
    if not path.is_file():
        return False
    with path.open("rb") as file:
        return file.read(len(head)) == head


def hooks_without_galdr(node):
    if isinstance(node, list):
        kept = [new for new in map(hooks_without_galdr, node) if new is not GONE]
        return kept if kept or not node else GONE
    if not isinstance(node, dict):
        return node
    try:
        if Path((shlex.split(str(node.get("command", ""))) or [""])[0]).name == "galdr":
            return GONE
    except ValueError:
        return node
    kept = {key: new for key, value in node.items() if (new := hooks_without_galdr(value)) is not GONE}
    return GONE if node and (not kept or ("hooks" in node and "hooks" not in kept)) else kept


def back_up(path: Path) -> None:
    copy = BACKUP / path.relative_to(HOME)
    copy.parent.mkdir(parents=True, exist_ok=True)
    if path.is_dir() and not path.is_symlink():
        shutil.move(path, copy)
    else:
        shutil.copy2(path, copy, follow_symlinks=not ours(path))


def back_up_and_swap(path: Path, new: Union[Path, str]) -> None:
    if os.path.lexists(path):
        back_up(path)
    if isinstance(new, str) and path.is_symlink() and not ours(path):
        path = Path(os.path.realpath(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    fresh = path.with_name(f".{path.name}.{os.getpid()}")
    if isinstance(new, Path):
        fresh.symlink_to(new)
    else:
        fresh.write_text(new, encoding="utf-8")
        if path.is_file():
            shutil.copymode(path, fresh)
    fresh.replace(path)


def back_up_and_remove(path: Path) -> None:
    back_up(path)
    if os.path.lexists(path):
        path.unlink()


def distinct_files_of_installed_agents(*paths: Path) -> List[Path]:
    return list({os.path.realpath(path): path for path in reversed(paths) if path.parent.is_dir()}.values())


def repairs_and_foreign_paths() -> Tuple[List[tuple], List[Path]]:
    steps, foreign, owned, leftovers = [], [], link_or_text_of_each_path(), {}
    for path, new in owned.items():
        right = (path.is_symlink() and path.resolve() == new) if isinstance(new, Path) else (
            not path.is_symlink() and path.is_file() and path.read_text(encoding="utf-8") == new)
        if right:
            continue
        if os.path.lexists(path) and not ours(path):
            foreign.append(path)
        steps.append((f"{path}: missing, or not the one of galdr", back_up_and_swap, path, new))
    for folder in (".claude/skills", ".claude/agents", ".pi/agent/skills", ".pi/agent/agents", ".pi/agent/extensions",
                   ".gemini/config/skills", ".gemini/config/agents", ".local/share/galdr", ".local/bin"):
        for path in sorted((HOME / folder).glob("*")):
            if path not in owned and ours(path) and not (path.is_symlink() and path.exists()):
                leftovers[Path(os.path.realpath(path.parent)) / path.name] = path
    steps += [(f"{path}: left by an older galdr", back_up_and_remove, path) for path in leftovers.values()]
    profiles = sorted(HOME.glob(".claude-*"))
    for path in distinct_files_of_installed_agents(BASES["claude"] / "CLAUDE.md", BASES["agy"] / "GEMINI.md", *(base / "CLAUDE.md" for base in profiles)):
        if path.is_symlink() and (ours(path) or not path.exists()):
            if not ours(path):
                foreign.append(path)
            elif not path.exists():
                steps.append((f"{path}: does not load mantra.md", back_up_and_swap, path, ROOT / "mantra.md"))
            continue
        old = path.read_text(encoding="utf-8") if path.is_file() else ""
        line = f"@{ROOT}/mantra.md" if path.name == "CLAUDE.md" else f"@[rules]({ROOT}/mantra.md)"
        text = with_rules(path, old, line) if path.parent in BASES.values() else old
        for root in (str(ROOT), str(ROOT).replace(f"{HOME}/", "~/", 1)):
            text = text.replace(f"{root}/rules.md", f"{root}/mantra.md")
        if text != old:
            steps.append((f"{path}: does not load mantra.md", back_up_and_swap, path, text))
    for path in distinct_files_of_installed_agents(BASES["claude"] / "settings.json", BASES["agy"] / "config/hooks.json",
                                                   *(base / "settings.json" for base in profiles)):
        if path.is_symlink() and not path.exists():
            foreign.append(path)
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
            hooks = data if path.name == "hooks.json" else data.get("hooks")
            kept = hooks_without_galdr(hooks)
            kept = {} if kept is GONE else kept
            text = json.dumps(kept if path.name == "hooks.json" else {**data, "hooks": kept}, indent=2, ensure_ascii=False) + "\n"
            text.encode()
        except (ValueError, AttributeError) as error:
            sys.exit(f"install: {path}: not a JSON object that it can write again ({error}); fix it by hand. Nothing was changed.")
        if kept != hooks:
            steps.append((f"{path}: has a hook of the old galdr program. senpai asks before a push now: senpai install --agents",
                          back_up_and_swap, path, text))
    return steps, foreign


def main() -> int:
    if sys.argv[1:] not in ([], ["--check"]):
        print("usage: install.py [--check]", file=sys.stderr)
        return 2
    if not any(base.is_dir() for base in BASES.values()):
        print(f"install: found no Claude, Pi or Antigravity in {HOME}", file=sys.stderr)
        return 1
    steps, foreign = repairs_and_foreign_paths()
    if foreign and not sys.argv[1:]:
        for path in foreign:
            print(f"install: {path}: not made by this galdr; move it away{PI_HINT if path.name == 'AGENTS.md' else ''}", file=sys.stderr)
        print("Nothing was changed.", file=sys.stderr)
        return 1
    for text, act, *args in steps:
        print(f"FAIL {text}" if sys.argv[1:] else f"fixed {text}")
        if not sys.argv[1:]:
            act(*args)
    left = steps if sys.argv[1:] else repairs_and_foreign_paths()[0]
    if BACKUP.exists():
        print(f"install: the replaced files are in {BACKUP}")
    names = ", ".join(name for name, base in BASES.items() if base.is_dir())
    print(f"install: {len(left)} left to repair" if left else f"install: ok, {names}")
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
