"""work 전수조사(2026-11-09)의 tdd 쪽 계약 회귀 검사 중 슬림화 뒤에도 유효한 것만 남긴다.

각 검사 이름에 결함 ID(fNN)를 붙였다. 실제 모델 세션의 행동(질문 UI·도구 호출)은 이 검사가 증명하지 않는다.
"""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TDD = ROOT / ".claude/skills/tdd"
GOLDEN = ROOT / "tests/golden-scenarios.md"


def line_with(text: str, *needles: str) -> str:
    return next(line for line in text.splitlines() if all(needle in line for needle in needles))


def description() -> str:
    meta = (TDD / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
    return line_with(meta, "description:")


class EntryDescriptionTests(unittest.TestCase):
    def test_f02_description_targets_explicit_tdd_handoff_and_resume(self):
        text = description()
        for needle in ("TDD", "work", "재개"):
            self.assertIn(needle, text)
        self.assertNotIn("기능 개발·버그 수정의 TDD 실행", text)
        self.assertRegex(text, r"일반[^.]*work", "일반 개발 요청은 work가 먼저 받는다")


DEV_SKILL = re.compile(r"(?<![A-Za-z0-9_./-])(?:/(?:ttuk-ttak:)?)?dev(?![A-Za-z0-9_./-])")


class LegacyAndReferenceTests(unittest.TestCase):
    def test_f32_only_legacy_context_mentions_ttuk_dev(self):
        for path in sorted(TDD.rglob("*.md")):
            for line in path.read_text(encoding="utf-8").splitlines():
                if not DEV_SKILL.search(line):
                    continue
                with self.subTest(path=str(path.relative_to(TDD)), line=line[:50]):
                    self.assertRegex(line, r"제거|이력|다른 파이프라인|구버전")
                    self.assertNotRegex(line, r"dev로|dev를 사용|/dev")
        self.assertNotIn("`/dev", GOLDEN.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
