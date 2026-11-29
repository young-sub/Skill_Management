from pathlib import Path
import json
import unittest


REPO_ROOT = Path(__file__).resolve().parents[2]


class PublicCatalogTests(unittest.TestCase):
    def test_only_supported_and_professional_skills_are_public(self) -> None:
        expected = {
            "agent-workflow",
            "architect",
            "setup-project-verification",
            "maintain-project-verification",
            "finance-research",
            "fixing-accessibility",
            "hwp-form-fill",
            "impeccable",
            "explore-idea",
            "design-goal",
            "execute-codex-goal",
            "diagnose",
            "close-goal",
            "critical-thinking",
            "maintain-agent-harness",
            "multi-agent-review",
            "prototype",
            "recall",
            "setup-agent-harness",
            "teach",
            "vercel-react-best-practices",
            "zoom-out",
        }
        actual = {
            skill_file.parent.name
            for skill_file in (REPO_ROOT / "skills").glob("*/SKILL.md")
        }
        catalog = json.loads(
            (REPO_ROOT / "distribution" / "catalog.json").read_text(
                encoding="utf-8"
            )
        )
        declared = set(catalog["public_skills"])

        self.assertSetEqual(declared, expected)
        self.assertSetEqual(actual, declared)
        self.assertIn("write-a-skill", catalog["intentionally_absent"])
        self.assertNotIn("legacy_skills", catalog)
        self.assertFalse((REPO_ROOT / "legacy-skills").exists())


if __name__ == "__main__":
    unittest.main()
