import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


class CompletionGateTests(unittest.TestCase):
    def test_work_entry_delegates_completion_to_the_single_tdd_pipeline(self):
        entry = (REPO / ".claude/skills/work/SKILL.md").read_text(encoding="utf-8")
        self.assertIn('Skill("ttuk-ttak:tdd"', entry)
        self.assertNotIn("## Step 5.5", entry)
        self.assertFalse((REPO / ".claude/skills/dev").exists())


if __name__ == "__main__":
    unittest.main()
