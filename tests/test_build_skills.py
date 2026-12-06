"""Tests for scripts/build_skills.py."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import build_skills  # noqa: E402


VALID_SKILL_BODY = """# Demo Skill

## Purpose

Test canonical skill body.
"""


def create_repo_fixture(root: Path) -> None:
    """Create a minimal repository structure for build_skills tests."""
    for rel in (
        "skills/adapters/chrome-gemini",
        "skills/adapters/claude",
        "skills/adapters/antigravity",
        "skills/adapters/local-llm",
        "skills/migration",
        "skills/_template",
        "skills/antigravity",
        "skills/chrome-gemini",
        "skills/claude",
        "skills/local-llm",
        "skills/product-research",
        "research",
        "sources",
        "docs",
        "dist",
    ):
        (root / rel).mkdir(parents=True, exist_ok=True)
    (root / "dist" / ".gitkeep").write_text("", encoding="utf-8")
    (root / "docs" / "notes.md").write_text("# Notes\n", encoding="utf-8")


def write_skill(
    root: Path,
    name: str = "demo-skill",
    frontmatter_overrides: dict[str, str | None] | None = None,
    body: str = VALID_SKILL_BODY,
    minimal: bool = False,
) -> Path:
    """Write a canonical SKILL.md under root/skills/<name>/SKILL.md."""
    if minimal:
        fields: dict[str, str] = {
            "name": name,
            "description": ">-\n  Use when testing minimal two-field YAML frontmatter.",
        }
    else:
        fields = {
            "name": name,
            "description": ">-\n  Use when testing folded YAML descriptions across\n  multiple lines.",
            "version": "0.1.0",
            "status": "draft",
            "owner": "Test Owner",
            "source_of_truth": f"skills/{name}/SKILL.md",
            "platforms": "\n  - chrome-gemini\n  - claude",
            "evidence": "\n  - path: research/\n  - path: sources/",
        }
    if frontmatter_overrides:
        for key, value in frontmatter_overrides.items():
            if value is None:
                fields.pop(key, None)
            else:
                fields[key] = value

    fm_lines = ["---"]
    for key, value in fields.items():
        if value.startswith("\n"):
            fm_lines.append(f"{key}:{value}")
        else:
            fm_lines.append(f"{key}: {value}")
    fm_lines.append("---")

    skill_dir = root / "skills" / name
    skill_dir.mkdir(parents=True, exist_ok=True)
    skill_file = skill_dir / "SKILL.md"
    skill_file.write_text("\n".join(fm_lines) + "\n\n" + body, encoding="utf-8")
    return skill_file


class BuildSkillsTests(unittest.TestCase):
    def test_template_metadata_validates_cleanly(self) -> None:
        template_file = REPO_ROOT / "skills" / "_template" / "SKILL.md"
        raw_meta, body = build_skills.parse_frontmatter(template_file.read_text(encoding="utf-8"))
        validated = build_skills.validate_metadata(raw_meta, "example-skill-name", REPO_ROOT, template_file)
        self.assertEqual(validated["name"], "example-skill-name")
        self.assertIn("Use when the user needs to", validated["description"])
        self.assertTrue(body.strip())

    def test_minimal_two_field_frontmatter_and_zip_root_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root, minimal=True)

            index = build_skills.build(root, root / "dist")
            self.assertEqual(len(index), 1)
            self.assertEqual(index[0]["readiness_label"], "[READY:UNIVERSAL-ZIP]")

            for zip_path in (
                root / "dist" / "bundles" / "demo-skill.zip",
                root / "dist" / "uploads" / "01-model-agnostic-zips" / "demo-skill.zip",
                root / "dist" / "uploads" / "03-claude-ai" / "demo-skill.zip",
                root / "dist" / "uploads" / "04-chatgpt-codex" / "demo-skill.zip",
            ):
                self.assertTrue(zip_path.exists(), f"Missing zip: {zip_path}")
                with zipfile.ZipFile(zip_path) as z:
                    self.assertEqual(z.namelist(), ["demo-skill/SKILL.md"])

            with zipfile.ZipFile(root / "dist" / "uploads" / "02-gemini-web" / "demo-skill.zip") as z:
                self.assertEqual(z.namelist(), ["SKILL.md"])

            self.assertTrue((root / ".agents" / "skills" / "demo-skill" / "SKILL.md").exists())
            self.assertTrue((root / "dist" / "uploads" / "04-chatgpt-codex" / "demo-skill.md").exists())
            self.assertTrue((root / "dist" / "uploads" / "05-antigravity" / "demo-skill" / "SKILL.md").exists())

    def test_folded_yaml_description_parsed_and_length_checked(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root)

            index = build_skills.build(root, root / "dist")
            self.assertEqual(len(index), 1)
            self.assertEqual(
                index[0]["description"],
                "Use when testing folded YAML descriptions across multiple lines.",
            )

            long_desc = ">-\n  " + ("word " * 250)
            write_skill(root, frontmatter_overrides={"description": long_desc})
            with self.assertRaisesRegex(ValueError, "1,024"):
                build_skills.build(root, root / "dist")

    def test_invalid_optional_metadata_rejected_when_present(self) -> None:
        cases = [
            ({"version": "invalid"}, "semantic version"),
            ({"status": "published"}, "Invalid status"),
            ({"source_of_truth": "skills/other/SKILL.md"}, "source_of_truth"),
            ({"platforms": "\n  - unknown-platform"}, "Unsupported platform"),
            ({"evidence": "\n  - path: missing-dir/"}, "does not exist"),
        ]
        for overrides, pattern in cases:
            with self.subTest(pattern=pattern), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                create_repo_fixture(root)
                write_skill(root, frontmatter_overrides=overrides)
                with self.assertRaisesRegex(ValueError, pattern):
                    build_skills.build(root, root / "dist")

    def test_unsafe_dist_root_rejected_and_gitkeep_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root)

            unsafe_targets = [
                root,
                root.parent,
                root / "skills",
                root / "skills" / "demo-skill",
                root / "docs",
            ]
            for target in unsafe_targets:
                with self.subTest(target=target):
                    with self.assertRaisesRegex(ValueError, "Refusing"):
                        build_skills.build(root, target)
                    self.assertTrue((root / "docs" / "notes.md").exists())
                    self.assertTrue((root / "skills" / "demo-skill" / "SKILL.md").exists())

            build_skills.build(root, root / "dist")
            self.assertTrue((root / "dist" / ".gitkeep").exists())
            self.assertTrue((root / "dist" / "index.json").exists())

    def test_chrome_gemini_adapter_and_catalog_txt_export(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root)
            adapter_file = root / "skills" / "adapters" / "chrome-gemini" / "demo-skill.md"
            adapter_file.write_text("## Chrome constraints\n\nKeep output under 150 words.\n", encoding="utf-8")

            catalog_skill = root / "skills" / "chrome-gemini" / "catalog" / "sample-micro"
            catalog_skill.mkdir(parents=True)
            (catalog_skill / "SKILL.md").write_text(
                "---\nname: sample-micro\ndescription: Micro prompt.\n---\n\nDo the micro task.\n",
                encoding="utf-8",
            )

            index = build_skills.build(root, root / "dist")
            chrome_out = (root / "dist" / "chrome-gemini" / "demo-skill.txt").read_text(encoding="utf-8")
            self.assertIn("Test canonical skill body.", chrome_out)
            self.assertIn("## Chrome constraints", chrome_out)
            self.assertFalse(chrome_out.startswith("---"))
            self.assertEqual(
                index[0]["adapters"],
                {"chrome-gemini": "skills/adapters/chrome-gemini/demo-skill.md"},
            )

            catalog_txt = (root / "dist" / "uploads" / "06-chrome-gemini-txt" / "sample-micro.txt").read_text(
                encoding="utf-8"
            )
            self.assertEqual(catalog_txt, "Do the micro task.\n")
            self.assertFalse((root / "dist" / "uploads" / "01-model-agnostic-zips" / "sample-micro.zip").exists())

            adapter_file.write_text("---\nname: bad\n---\n\nBody\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "must not contain YAML frontmatter"):
                build_skills.build(root, root / "dist")

    def test_chrome_gemini_export_skipped_when_platform_not_declared(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root, frontmatter_overrides={"platforms": "\n  - claude"})

            index = build_skills.build(root, root / "dist")
            self.assertIsNone(index[0]["chrome_gemini_path"])
            self.assertFalse((root / "dist" / "chrome-gemini" / "demo-skill.txt").exists())

    def test_undeclared_adapter_and_missing_skill_md_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root, frontmatter_overrides={"platforms": "\n  - claude"})
            (root / "skills" / "adapters" / "chrome-gemini" / "demo-skill.md").write_text(
                "Chrome note\n", encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "undeclared platform"):
                build_skills.build(root, root / "dist")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            (root / "skills" / "incomplete-skill").mkdir(parents=True)
            with self.assertRaisesRegex(ValueError, "Missing SKILL.md"):
                build_skills.build(root, root / "dist")

    def test_reproducible_zip_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root)

            build_skills.build(root, root / "dist")
            first_bytes = (root / "dist" / "bundles" / "demo-skill.zip").read_bytes()
            first_index = json.loads((root / "dist" / "index.json").read_text(encoding="utf-8"))

            build_skills.build(root, root / "dist")
            second_bytes = (root / "dist" / "bundles" / "demo-skill.zip").read_bytes()
            second_index = json.loads((root / "dist" / "index.json").read_text(encoding="utf-8"))

            self.assertEqual(first_bytes, second_bytes)
            self.assertEqual(first_index, second_index)

    def test_web_zips_exclude_non_runtime_files_and_inline_gemini_refs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root, name="ksc-response-bank-builder-utilizer", minimal=True)
            skill_dir = root / "skills" / "ksc-response-bank-builder-utilizer"
            (skill_dir / "references").mkdir(parents=True, exist_ok=True)
            (skill_dir / "references" / "action-verb-word-bank.md").write_text(
                "# Action Verbs\n\n- Spearheaded\n",
                encoding="utf-8",
            )
            (skill_dir / "evals").mkdir(parents=True, exist_ok=True)
            (skill_dir / "evals" / "evals.json").write_text("{}", encoding="utf-8")
            (skill_dir / "BUILD-NOTES.md").write_text(" internal notes\n", encoding="utf-8")
            (skill_dir / "CREDITS.md").write_text(" credits\n", encoding="utf-8")
            (skill_dir / "README.md").write_text(" readme\n", encoding="utf-8")

            index = build_skills.build(root, root / "dist")
            self.assertEqual(index[0]["readiness_label"], "[READY:MULTI-FILE-BUNDLE]")

            # Claude & ChatGPT zips keep runtime references/ but omit evals/ and dev markdown files.
            claude_zip = root / "dist" / "uploads" / "03-claude-ai" / "ksc-response-bank-builder-utilizer.zip"
            with zipfile.ZipFile(claude_zip) as z:
                self.assertEqual(
                    z.namelist(),
                    [
                        "ksc-response-bank-builder-utilizer/SKILL.md",
                        "ksc-response-bank-builder-utilizer/references/action-verb-word-bank.md",
                    ],
                )

            # Gemini Web zip inlines references/*.md directly into a single SKILL.md entry.
            gemini_zip = root / "dist" / "uploads" / "02-gemini-web" / "ksc-response-bank-builder-utilizer.zip"
            with zipfile.ZipFile(gemini_zip) as z:
                self.assertEqual(z.namelist(), ["SKILL.md"])
                gemini_skill_md = z.read("SKILL.md").decode("utf-8")
                self.assertIn("## Bundled Reference: action-verb-word-bank.md", gemini_skill_md)
                self.assertIn("- Spearheaded", gemini_skill_md)

            # Antigravity workspace mirror retains the full source folder.
            self.assertTrue(
                (root / "dist" / "uploads" / "05-antigravity" / "ksc-response-bank-builder-utilizer" / "evals" / "evals.json").exists()
            )

    def _build_with_assets(self, root: Path, files: dict[str, str], skill_md_extra: str = "") -> str:
        """Build demo-skill with extra files; return captured stdout."""
        create_repo_fixture(root)
        write_skill(root, minimal=True, body=VALID_SKILL_BODY + skill_md_extra)
        skill_dir = root / "skills" / "demo-skill"
        for rel, content in files.items():
            target = skill_dir / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            build_skills.build(root, root / "dist")
        return buf.getvalue()

    def test_gemini_zip_is_flat_and_claude_zip_stays_wrapped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._build_with_assets(root, {"references/a.md": "# A\n"})
            with zipfile.ZipFile(root / "dist/uploads/02-gemini-web/demo-skill.zip") as z:
                self.assertEqual(z.namelist(), ["SKILL.md", "references/a.md"])
            for rel in ("uploads/03-claude-ai/demo-skill.zip", "bundles/demo-skill.zip"):
                with zipfile.ZipFile(root / "dist" / rel) as z:
                    self.assertEqual(z.namelist(), ["demo-skill/SKILL.md", "demo-skill/references/a.md"])

    def test_gemini_zip_strips_scripts_and_non_runtime_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._build_with_assets(
                root,
                {
                    "scripts/x.py": "print(1)\n",
                    "scripts/y.sh": "echo 1\n",
                    "references/a.md": "# A\n",
                    "evals/e.json": "{}",
                    "README.md": "readme\n",
                    "__pycache__/z.pyc": "x",
                },
            )
            with zipfile.ZipFile(root / "dist/uploads/02-gemini-web/demo-skill.zip") as z:
                self.assertEqual(z.namelist(), ["SKILL.md", "references/a.md"])
            with zipfile.ZipFile(root / "dist/uploads/03-claude-ai/demo-skill.zip") as z:
                self.assertIn("demo-skill/scripts/x.py", z.namelist())
                self.assertIn("demo-skill/scripts/y.sh", z.namelist())

    def test_gemini_file_count_warning_counts_after_stripping(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            # 99 refs + SKILL.md = 100 files, plus 5 stripped scripts: no warning.
            files = {f"references/r{i}.md": "x\n" for i in range(99)}
            files.update({f"scripts/s{i}.py": "x\n" for i in range(5)})
            out = self._build_with_assets(Path(tmp), files)
            self.assertNotIn("Gemini zip has", out)
        with tempfile.TemporaryDirectory() as tmp:
            files = {f"references/r{i}.md": "x\n" for i in range(100)}
            out = self._build_with_assets(Path(tmp), files)
            self.assertIn("[WARN] demo-skill: Gemini zip has 101 files", out)

    def test_gemini_zip_size_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(build_skills, "GEMINI_MAX_ZIP_BYTES", 10):
                out = self._build_with_assets(Path(tmp), {"references/a.md": "# A\n"})
            self.assertIn("[WARN] demo-skill: Gemini zip is", out)
            self.assertIn("limit 100 MB", out)
        with tempfile.TemporaryDirectory() as tmp:
            out = self._build_with_assets(Path(tmp), {"references/a.md": "# A\n"})
            self.assertNotIn("limit 100 MB", out)

    def test_gemini_warns_when_stripped_script_is_referenced(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = self._build_with_assets(
                Path(tmp),
                {"scripts/tool.py": "print(1)\n"},
                skill_md_extra="\nRun `scripts/tool.py` first.\n",
            )
            self.assertIn("strips scripts still referenced in markdown: ['scripts/tool.py']", out)
        with tempfile.TemporaryDirectory() as tmp:
            out = self._build_with_assets(Path(tmp), {"scripts/tool.py": "print(1)\n"})
            self.assertNotIn("still referenced", out)

    def test_gemini_prompt_router_prunes_non_active_model_guides(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            create_repo_fixture(root)
            write_skill(root, name="prompt-router", minimal=True)
            skill_dir = root / "skills" / "prompt-router"
            files = {
                "references/model-registry.md": "# Active\n",
                "references/model-registry-archive.md": "# Archive\n",
                "references/model-guides/active-model.md": "---\ntier: active\n---\n# Active\n",
                "references/model-guides/legacy-model.md": "---\nstatus: legacy\n---\n# Legacy\n",
                "references/model-guides/nested/archived-model.md": "---\nstatus: legacy\n---\n# Nested\n",
                "references/model-guides/no-fm.md": "# No frontmatter\n",
            }
            for rel, content in files.items():
                target = skill_dir / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")

            build_skills.build(root, root / "dist")

            with zipfile.ZipFile(root / "dist/uploads/02-gemini-web/prompt-router.zip") as z:
                self.assertEqual(
                    z.namelist(),
                    [
                        "SKILL.md",
                        "references/model-guides/active-model.md",
                        "references/model-registry.md",
                    ],
                )
            with zipfile.ZipFile(root / "dist/uploads/03-claude-ai/prompt-router.zip") as z:
                self.assertIn("prompt-router/references/model-registry-archive.md", z.namelist())
                self.assertIn("prompt-router/references/model-guides/legacy-model.md", z.namelist())


if __name__ == "__main__":
    unittest.main()
