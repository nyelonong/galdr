#!/usr/bin/env python3
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(path.parent.name for path in ROOT.glob("skills/*/SKILL.md"))
OLD_GUARD = {"matcher": "Bash", "hooks": [{"type": "command", "command": "/home/x/.local/bin/galdr guard"}]}
OTHER = {"matcher": "Bash", "hooks": [{"type": "command", "command": "shop check"}]}


class InstallTest(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.home = Path(self.dir.name).resolve()
        for base in (".claude", ".pi/agent", ".gemini"):
            (self.home / base).mkdir(parents=True)

    def install(self, *args: str, code: int = 0) -> str:
        env = {"HOME": str(self.home), "PATH": "/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1"}
        result = subprocess.run([sys.executable, str(ROOT / "install.py"), *args], capture_output=True, text=True, env=env, timeout=60)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def write(self, name: str, text: str) -> Path:
        path = self.home / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def link(self, name: str, target: Path) -> Path:
        path = self.home / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.symlink_to(target)
        return path

    def files(self) -> dict:
        return {str(path): path.is_symlink() or path.is_dir() or path.read_bytes() for path in self.home.rglob("*")}

    def test_a_clean_home_gets_all_text_and_a_second_run_changes_nothing(self) -> None:
        self.install()
        for base in (".claude", ".pi/agent", ".gemini/config"):
            for name in SKILLS:
                self.assertEqual((self.home / base / "skills" / name).resolve(), ROOT / "skills" / name)
        self.assertEqual((self.home / ".pi/agent/AGENTS.md").resolve(), ROOT / "mantra.md")
        self.assertEqual((self.home / ".local/share/galdr/orchestrator.md").resolve(), ROOT / "orchestrator.md")
        self.assertIn(f"@{ROOT}/mantra.md\n", (self.home / ".claude/CLAUDE.md").read_text())
        self.assertIn(f"@[rules]({ROOT}/mantra.md)\n", (self.home / ".gemini/GEMINI.md").read_text())
        before = self.files()
        self.install()
        self.install("--check")
        self.assertEqual(self.files(), before)

    def test_each_agent_gets_only_the_tools_that_its_source_names(self) -> None:
        self.install()
        self.assertEqual((self.home / ".claude/agents/reviewer.md").resolve(), ROOT / "agents/reviewer.md")
        self.assertIn("\ntools: read, grep, find, ls, bash\n", (self.home / ".pi/agent/agents/reviewer.md").read_text())
        reviewer = (self.home / ".gemini/config/agents/reviewer.md").read_text()
        self.assertIn("\nmainAgent: false\ntools: [read_file, run_command, manage_task, send_message]\n", reviewer)
        lead = (self.home / ".gemini/config/agents/orchestrator.md").read_text()
        self.assertIn("\nmainAgent: true\n", lead)
        self.assertTrue(lead.endswith((ROOT / "orchestrator.md").read_text()))

    def test_an_agent_that_is_not_there_gets_nothing(self) -> None:
        (self.home / ".pi/agent").rmdir()
        (self.home / ".pi").rmdir()
        self.install()
        self.assertFalse((self.home / ".pi").exists())

    def test_a_home_without_an_agent_is_an_error(self) -> None:
        for base in (".claude", ".pi/agent", ".gemini"):
            (self.home / base).rmdir()
        self.assertIn("found no Claude", self.install(code=1))

    def test_own_text_and_settings_stay(self) -> None:
        self.write(".claude/CLAUDE.md", "# mine\n")
        self.write(".claude/settings.json", '{"model": "x", "hooks": {"PreToolUse": []}}')
        self.link(".local/bin/shop", ROOT / "install.py")
        self.write(".claude/skills/shop/SKILL.md", "mine\n")
        self.install()
        self.assertTrue((self.home / ".claude/CLAUDE.md").read_text().startswith("# mine\n"))
        self.assertEqual((self.home / ".claude/settings.json").read_text(), '{"model": "x", "hooks": {"PreToolUse": []}}')
        self.assertTrue((self.home / ".local/bin/shop").is_symlink())
        self.assertEqual((self.home / ".claude/skills/shop/SKILL.md").read_text(), "mine\n")

    def test_a_path_of_somebody_else_stops_it_before_the_first_write(self) -> None:
        for name in (".claude/skills/architect/SKILL.md", ".pi/agent/AGENTS.md", ".pi/agent/agents/reviewer.md", ".gemini/config/agents/orchestrator.md"):
            with self.subTest(name):
                path = self.write(name, "mine\n")
                before = self.files()
                self.assertIn("Nothing was changed", self.install(code=1))
                self.assertEqual(self.files(), before)
                path.unlink()
                if path.name == "SKILL.md":
                    path.parent.rmdir()

    def test_a_link_to_another_place_stops_it(self) -> None:
        self.link(".claude/skills/architect", self.home)
        self.assertIn("skills/architect: not made by this galdr", self.install(code=1))

    def test_broken_markers_and_settings_stop_it_before_the_first_write(self) -> None:
        for name, text in ((".claude/CLAUDE.md", "<!-- galdr:rules:start -->\n"), (".claude/settings.json", "{"), (".gemini/config/hooks.json", "[]x"), (".claude/settings.json", "[]")):
            with self.subTest(name + text):
                path = self.write(name, text)
                before = self.files()
                self.assertIn("Nothing was changed", self.install(code=1))
                self.assertEqual(self.files(), before)
                path.unlink()

    def old_home(self) -> None:
        self.link(".local/bin/galdr", ROOT / "bin/galdr")
        self.link(".local/share/galdr/explain", ROOT / "explain/gone")
        self.link(".pi/agent/extensions/galdr", ROOT / "adapters/pi")
        self.link(".claude/skills/go-engineering", ROOT / "skills/go-engineering")
        self.link(".pi/agent/AGENTS.md", ROOT / "rules.md")
        self.write(".gemini/config/skills/architect/SKILL.md", "old\n")
        self.write(".gemini/config/skills/architect/.galdr-managed", "")
        self.write(".gemini/config/agents/reviewer/agent.md", "old\n")
        self.write(".gemini/config/agents/reviewer/notes.md", "mine\n")
        self.write(".gemini/config/agents/reviewer/.galdr-managed", "")
        self.write(".pi/agent/agents/copy-checker.md", "---\n# galdr-managed\nname: copy-checker\n---\n")
        self.write(".claude/CLAUDE.md", f"# mine\n<!-- galdr:rules:start -->\n@{ROOT}/rules.md\n<!-- galdr:rules:end -->\n# more\n")
        self.write(".claude-work/CLAUDE.md", f"# work\n@{ROOT}/rules.md\n")
        self.write(".claude/settings.json", json.dumps({"model": "x", "hooks": {"PreToolUse": [OLD_GUARD, OTHER], "Stop": [OLD_GUARD]}}))
        self.write(".claude-work/settings.json", json.dumps({"hooks": {"PreToolUse": [OLD_GUARD]}}))
        self.write(".gemini/config/hooks.json", json.dumps({
            "galdr": {"PreInvocation": [{"type": "command", "command": "/home/x/.local/bin/galdr hook agy"}]}, "shop": {"PreToolUse": [OTHER]}}))

    def test_check_names_each_leftover_and_writes_nothing(self) -> None:
        self.old_home()
        before = self.files()
        said = self.install("--check", code=1)
        for name in (".local/bin/galdr", "galdr/explain", "extensions/galdr", "go-engineering", "copy-checker", "agents/reviewer:",
                     ".claude/settings.json", ".claude-work/settings.json", ".claude-work/CLAUDE.md", "hooks.json"):
            self.assertIn(name, said)
        self.assertEqual(self.files(), before)

    def test_an_old_installation_is_cleaned_up(self) -> None:
        self.old_home()
        self.install()
        self.install("--check")
        for name in (".local/bin/galdr", ".local/share/galdr/explain", ".pi/agent/extensions/galdr", ".claude/skills/go-engineering",
                     ".pi/agent/agents/copy-checker.md", ".gemini/config/agents/reviewer"):
            self.assertFalse((self.home / name).is_symlink() or (self.home / name).exists(), name)
        self.assertEqual(json.loads((self.home / ".claude/settings.json").read_text()), {"model": "x", "hooks": {"PreToolUse": [OTHER]}})
        self.assertEqual(json.loads((self.home / ".claude-work/settings.json").read_text()), {"hooks": {}})
        self.assertEqual(json.loads((self.home / ".gemini/config/hooks.json").read_text()), {"shop": {"PreToolUse": [OTHER]}})
        self.assertEqual((self.home / ".claude/CLAUDE.md").read_text(),
                         f"# mine\n<!-- galdr:rules:start -->\n@{ROOT}/mantra.md\n<!-- galdr:rules:end -->\n# more\n")
        self.assertEqual((self.home / ".claude-work/CLAUDE.md").read_text(), f"# work\n@{ROOT}/mantra.md\n")

    def test_each_replaced_file_is_kept(self) -> None:
        self.old_home()
        self.install()
        (kept,) = (self.home / ".local/state/galdr").glob("replaced-*")
        self.assertEqual((kept / ".gemini/config/agents/reviewer/notes.md").read_text(), "mine\n")
        self.assertIn("galdr guard", (kept / ".claude/settings.json").read_text())
        self.assertTrue((kept / ".local/bin/galdr").is_symlink())

    def test_a_settings_link_stays_a_link(self) -> None:
        real = self.write("dotfiles/hooks.json", json.dumps({"galdr": {"PreInvocation": [{"command": "galdr hook agy"}]}}))
        link = self.link(".gemini/config/hooks.json", real)
        self.install()
        self.assertTrue(link.is_symlink())
        self.assertEqual(json.loads(real.read_text()), {})
        (kept,) = (self.home / ".local/state/galdr").glob("replaced-*")
        self.assertIn("galdr hook agy", (kept / ".gemini/config/hooks.json").read_text())

    def test_two_links_to_one_rules_file_change_it_once(self) -> None:
        self.write(".claude/CLAUDE.md", f"# mine\n@{ROOT}/rules.md\n")
        self.link(".claude-work/CLAUDE.md", self.home / ".claude/CLAUDE.md")
        self.install()
        self.assertEqual((self.home / ".claude/CLAUDE.md").read_text().count(f"{ROOT}/mantra.md"), 2)
        self.install("--check")

    def test_a_profile_that_names_the_old_rules_file_gets_the_new_one(self) -> None:
        link = self.link(".claude-work/CLAUDE.md", ROOT / "rules.md")
        self.install("--check", code=1)
        self.install()
        self.assertEqual(link.resolve(), ROOT / "mantra.md")

    def test_a_profile_that_names_it_from_the_home_folder_gets_the_new_one(self) -> None:
        clone = self.home / "clone"
        clone.mkdir()
        for name in ("install.py", "mantra.md", "orchestrator.md"):
            shutil.copy(ROOT / name, clone)
        for name in ("skills", "agents"):
            shutil.copytree(ROOT / name, clone / name)
        profile = self.write(".claude-work/CLAUDE.md", "@~/clone/rules.md\n")
        subprocess.run([sys.executable, str(clone / "install.py")], check=True, capture_output=True, env={"HOME": str(self.home), "PATH": "/usr/bin:/bin"})
        self.assertEqual(profile.read_text(), "@~/clone/mantra.md\n")

    def test_a_link_to_nowhere_stops_it_before_the_first_write(self) -> None:
        for name in (".claude/CLAUDE.md", ".claude-work/CLAUDE.md", ".gemini/GEMINI.md", ".claude/settings.json"):
            with self.subTest(name):
                link = self.link(name, self.home / "gone")
                before = self.files()
                self.assertIn("Nothing was changed", self.install(code=1))
                self.assertEqual(self.files(), before)
                link.unlink()

    def test_two_agents_can_share_one_skill_folder(self) -> None:
        self.link(".claude/skills/go-engineering", ROOT / "skills/go-engineering")
        self.link(".pi/agent/skills", self.home / ".claude/skills")
        self.install()
        self.install("--check")

    def test_null_values_and_unwritable_text_in_the_settings(self) -> None:
        text = '{"hooks": {"Stop": null, "PreToolUse": [{"matcher": null, "hooks": []}]}}'
        path = self.write(".claude/settings.json", text)
        self.install()
        self.assertEqual(path.read_text(), text)
        path.write_text(json.dumps({"x": "\ud83d", "hooks": {"Stop": [OLD_GUARD]}}))
        self.assertIn("Nothing was changed", self.install(code=1))

    def test_the_mode_of_a_settings_file_stays(self) -> None:
        path = self.write(".claude/settings.json", json.dumps({"hooks": {"Stop": [OLD_GUARD]}}))
        path.chmod(0o600)
        self.install()
        self.assertEqual(json.loads(path.read_text()), {"hooks": {}})
        self.assertEqual(path.stat().st_mode & 0o777, 0o600)

    def test_a_reader_never_finds_a_swapped_file_missing(self) -> None:
        spec = importlib.util.spec_from_file_location("installer", ROOT / "install.py")
        installer = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(installer)
        installer.HOME, installer.BACKUP = self.home, self.home / "kept"
        path = self.write("rules.md", "0")
        swaps = threading.Thread(target=lambda: [installer.back_up_and_swap(path, str(n)) for n in range(300)])
        swaps.start()
        while swaps.is_alive():
            self.assertTrue(path.read_text())
        swaps.join()
        self.assertEqual(path.read_text(), "299")


if __name__ == "__main__":
    unittest.main()
