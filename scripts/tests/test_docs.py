"""Tests that the documents name the tools, so that readers and agents can find them."""

from __future__ import annotations

import unittest

import check
from lib import project

RULES = (project.ROOT / "CLAUDE.md").read_text(encoding="utf-8")
README = (project.ROOT / "README.md").read_text(encoding="utf-8")


class DocumentationTest(unittest.TestCase):
    def test_the_agent_rules_name_every_script_that_has_a_command(self):
        commands = [p.name for p in project.SCRIPTS.glob("*.py") if '__name__ == "__main__"' in p.read_text("utf-8")]
        self.assertEqual([name for name in sorted(commands) if f"scripts/{name}" not in RULES], [])

    def test_every_check_describes_itself(self):
        self.assertEqual([name for name, function in check.CHECKS.items() if not function.__doc__], [])

    def test_the_readme_lists_every_check(self):
        self.assertEqual([name for name in check.CHECKS if f"| `{name}` |" not in README], [])

    def test_every_skill_is_named_in_the_agent_rules_and_the_readme(self):
        skills = sorted(path.parent.name for path in (project.ROOT / ".claude" / "skills").glob("*/SKILL.md"))
        for document in (RULES, README):
            self.assertEqual([name for name in skills if f"`{name}`" not in document], [])
