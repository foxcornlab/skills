import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from validate_skills import parse_frontmatter, validate  # noqa: E402

GOOD_SKILL = """---
name: demo-skill
description: "Do a demo thing well and prove it worked. Use when a demo is asked for."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: meta
---
# Demo Skill

## When to use
{body}
## Inputs
{body}
## Workflow
{body}
## Verification
{body}
## Output
{body}
## Guardrails
{body}
""".format(body=" ".join(["word"] * 60) + "\n\n")


def make_pack(root: Path, skill_text: str = GOOD_SKILL) -> Path:
    skill_dir = root / "skills" / "demo-skill"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text(skill_text, encoding="utf-8")
    (root / "catalog.json").write_text(
        json.dumps({"skills": [{"name": "demo-skill"}]}), encoding="utf-8"
    )
    evals = root / "evals"
    evals.mkdir()
    (evals / "cases.json").write_text(
        json.dumps(
            {
                "cases": [
                    {"skill": "demo-skill", "kind": "should-trigger", "prompt": "demo"},
                    {"skill": "demo-skill", "kind": "should-not-trigger", "prompt": "no"},
                ]
            }
        ),
        encoding="utf-8",
    )
    return root


class ValidateSkillsTest(unittest.TestCase):
    def test_good_pack_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(validate(make_pack(Path(tmp))), [])

    def test_name_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_pack(Path(tmp), GOOD_SKILL.replace("demo-skill", "other", 1))
            self.assertTrue(any("!=" in e for e in validate(root)))

    def test_missing_trigger_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_pack(Path(tmp), GOOD_SKILL.replace("Use when", "For"))
            self.assertTrue(any("Use when" in e for e in validate(root)))

    def test_missing_section_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_pack(Path(tmp), GOOD_SKILL.replace("## Guardrails", "## Notes"))
            self.assertTrue(any("Guardrails" in e for e in validate(root)))

    def test_catalog_drift_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_pack(Path(tmp))
            (root / "catalog.json").write_text('{"skills": []}', encoding="utf-8")
            self.assertTrue(any("out of sync" in e for e in validate(root)))

    def test_frontmatter_parsing(self):
        fm = parse_frontmatter(GOOD_SKILL)
        self.assertEqual(fm["name"], "demo-skill")
        self.assertEqual(fm["category"], "meta")
        self.assertEqual(fm["version"], "1.0.0")


if __name__ == "__main__":
    unittest.main()
