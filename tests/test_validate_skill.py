from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts.validate_skill import validate_repository


REQUIRED_FILES = {
    "SKILL.md": """---\nname: pitchpilot\ndescription: Student pitch coaching skill\n---\n\nSee [intake](references/intake.md), [structures](references/pitch-structures.md), [rubric](references/quality-rubric.md), and [examples](references/examples.md).\n""",
    "README.md": "# PitchPilot\n",
    "LICENSE": "MIT License\n",
    "references/intake.md": "# Intake\n",
    "references/pitch-structures.md": "# Pitch Structures\n",
    "references/quality-rubric.md": "# Quality Rubric\n",
    "references/examples.md": "# Examples\n",
    "scripts/validate_skill.py": "# validator fixture\n",
    "tests/test-cases.md": "# Manual Test Cases\n",
}


class RepositoryFixture:
    def __init__(self) -> None:
        self._temp = tempfile.TemporaryDirectory()
        self.root = Path(self._temp.name)
        for relative_path, content in REQUIRED_FILES.items():
            path = self.root / relative_path
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

    def close(self) -> None:
        self._temp.cleanup()


class ValidateRepositoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = RepositoryFixture()

    def tearDown(self) -> None:
        self.repo.close()

    def test_valid_repository_has_no_errors(self) -> None:
        self.assertEqual(validate_repository(self.repo.root), [])

    def test_missing_required_file_is_reported(self) -> None:
        (self.repo.root / "README.md").unlink()

        errors = validate_repository(self.repo.root)

        self.assertTrue(any("Missing required file: README.md" in error for error in errors))

    def test_missing_skill_metadata_field_is_reported(self) -> None:
        (self.repo.root / "SKILL.md").write_text(
            "---\nname: pitchpilot\n---\n\nBody\n", encoding="utf-8"
        )

        errors = validate_repository(self.repo.root)

        self.assertTrue(any("description" in error for error in errors))

    def test_broken_relative_markdown_reference_is_reported(self) -> None:
        skill = self.repo.root / "SKILL.md"
        skill.write_text(
            skill.read_text(encoding="utf-8") + "\n[Missing](references/missing.md)\n",
            encoding="utf-8",
        )

        errors = validate_repository(self.repo.root)

        self.assertTrue(any("references/missing.md" in error for error in errors))

    def test_placeholder_marker_is_reported(self) -> None:
        marker = "TO" + "DO"
        (self.repo.root / "README.md").write_text(
            f"# PitchPilot\n{marker}: finish\n", encoding="utf-8"
        )

        errors = validate_repository(self.repo.root)

        self.assertTrue(any("placeholder" in error.lower() for error in errors))

    def test_likely_openai_secret_is_reported(self) -> None:
        (self.repo.root / "references/examples.md").write_text(
            "Example key: " + "sk-" + ("a" * 32) + "\n", encoding="utf-8"
        )

        errors = validate_repository(self.repo.root)

        self.assertTrue(any("secret" in error.lower() for error in errors))


if __name__ == "__main__":
    unittest.main()
