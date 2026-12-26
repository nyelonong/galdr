#!/usr/bin/env python3
"""mantra.md keeps each safety sentence word for word, and each skill and agent that it names exists."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = Path(os.environ.get("GALDR_RULES", ROOT / "mantra.md"))

SAFETY = (
    "Never discard work, force a push or rewrite pushed history.",
    "Ask before an action that costs money, contacts a real person, shows private data or changes an external system.",
    "Never ask for a secret in chat.",
    "When a write may have run but its result is unknown (a timeout, a lost session, a compaction), check its effect first.",
    "Never run it again blind.",
    "Before you write an SQL migration, load the `mantra-migrations` skill.",
    "Do not call work done until a check that you ran after the last change passes.",
    "Report each failure and each skip.",
    "I must review the diff",
    "Open a review only if I ask for one or the change is high-risk.",
    "High-risk means that it touches money, authentication or permissions, sends to real people, or can lose data.",
)
NAMED = re.compile(r"`(mantra-[a-z-]+|architect|prototype|no-comments|reviewer|comment-sicko)`")


class MantraTest(unittest.TestCase):
    def setUp(self) -> None:
        self.text = " ".join(RULES.read_text(encoding="utf-8").split())

    def test_each_safety_sentence_is_there(self) -> None:
        self.assertEqual([sentence for sentence in SAFETY if sentence not in self.text], [])

    def test_the_safety_rules_win(self) -> None:
        self.assertRegex(self.text, r"These rules win over any [a-z, ]*skill or playbook\.")

    def test_the_review_rule_is_read_from_git(self) -> None:
        self.assertIn("`git config hook.senpai.command`", self.text)

    def test_each_named_skill_and_agent_exists(self) -> None:
        names = set(NAMED.findall(self.text))
        self.assertIn("mantra-migrations", names)
        gone = [name for name in sorted(names)
                if not (ROOT / "skills" / name / "SKILL.md").is_file() and not (ROOT / "agents" / f"{name}.md").is_file()]
        self.assertEqual(gone, [])


if __name__ == "__main__":
    unittest.main()
