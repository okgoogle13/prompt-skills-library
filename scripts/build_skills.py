#!/usr/bin/env python3
"""Build portable exports from canonical Agent Skills.

Reads skills/<skill-name>/SKILL.md, validates the canonical metadata contract
and optional platform adapters, mirrors canonical skills to .agents/skills/,
and writes:

- dist/skills/<skill-name>/SKILL.md
- dist/chrome-gemini/<skill-name>.txt
- dist/bundles/<skill-name>.zip (with top-level <skill-name>/SKILL.md)
- dist/uploads/01-model-agnostic-zips/<skill-name>.zip
- dist/uploads/02-gemini-web/<skill-name>.zip
- dist/uploads/03-claude-ai/<skill-name>.zip
- dist/uploads/04-chatgpt-codex/<skill-name>.zip + <skill-name>.md
- dist/uploads/05-antigravity/<skill-name>/
- dist/uploads/06-chrome-gemini-txt/<skill-name>.txt
- dist/index.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import stat
import tempfile
import zipfile
from pathlib import Path
from typing import Any

import yaml

SUPPORTED_PLATFORMS = (
    "gemini-web",
    "chrome-gemini",
    "claude",
    "chatgpt",
    "antigravity",
    "local-llm",
)
VALID_STATUSES = {"draft", "approved", "deprecated"}
NON_SKILL_DIRS = {"adapters", "migration", "_template"}
LEGACY_PLATFORM_DIRS = {"chrome-gemini", "claude", "antigravity", "local-llm", "product-research"}
SKIP_SKILL_DIRS = NON_SKILL_DIRS | LEGACY_PLATFORM_DIRS
MANAGED_DIST_ENTRIES = {".gitkeep", "skills", "chrome-gemini", "bundles", "uploads", "index.json"}
IGNORED_FILE_NAMES = {".DS_Store", "Thumbs.db"}
IGNORED_DIR_NAMES = {"__MACOSX", "__pycache__"}
NON_RUNTIME_ZIP_FILE_NAMES = {"BUILD-NOTES.md", "CREDITS.md", "README.md"}
NON_RUNTIME_ZIP_DIR_NAMES = {"evals"}
SCRIPT_SUFFIXES = {".py", ".sh", ".bash", ".zsh", ".js", ".ts", ".ps1", ".bat", ".cmd"}
GEMINI_MAX_FILES = 100
GEMINI_MAX_ZIP_BYTES = 100 * 1024 * 1024
INLINE_GEMINI_REF_SKILLS = {"au-product-research", "ksc-response-bank-builder-utilizer"}

FRONTMATTER_RE = re.compile(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", re.DOTALL)
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VERSION_RE = re.compile(r"^v?\d+\.\d+(?:\.\d+)?$")
ZIP_TIMESTAMP = (2026, 1, 1, 0, 0, 0)


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Parse YAML frontmatter and return (metadata, markdown_body)."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("Missing YAML frontmatter")

    try:
        parsed = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid YAML frontmatter: {exc}") from exc

    if not isinstance(parsed, dict) or not all(isinstance(k, str) for k in parsed):
        raise ValueError("YAML frontmatter must be a mapping with string keys")

    body = text[match.end():].lstrip()
    return parsed, body


def render_minimal_skill_md(name: str, description: str, body: str) -> str:
    """Render SKILL.md with strictly two YAML frontmatter keys: name and description."""
    dumped = yaml.safe_dump(
        {"name": name, "description": description},
        sort_keys=False,
        allow_unicode=True,
        width=1000,
    ).strip()
    return f"---\n{dumped}\n---\n\n{body.strip()}\n"


def _require_non_empty_str(metadata: dict[str, Any], key: str, skill_file: Path) -> str:
    """Return a stripped non-empty string field or raise ValueError."""
    value = metadata.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing or invalid '{key}': {skill_file}")
    return value.strip()


def _resolve_repo_path(repo_root: Path, raw_path: str, label: str, skill_file: Path) -> Path:
    """Resolve a repo-relative path and ensure it stays within repo_root."""
    candidate = Path(raw_path)
    if candidate.is_absolute():
        raise ValueError(f"{label} must be repo-relative, got '{raw_path}': {skill_file}")

    resolved = (repo_root / candidate).resolve()
    if not resolved.is_relative_to(repo_root):
        raise ValueError(f"{label} escapes repository root '{raw_path}': {skill_file}")
    return resolved


def validate_evidence(raw_evidence: Any, repo_root: Path, skill_file: Path) -> list[dict[str, str]]:
    """Validate optional evidence entries and verify local paths exist."""
    if not isinstance(raw_evidence, list) or not raw_evidence:
        raise ValueError(f"Missing or empty 'evidence' list: {skill_file}")

    validated: list[dict[str, str]] = []
    for idx, entry in enumerate(raw_evidence):
        if not isinstance(entry, dict):
            raise ValueError(f"Evidence entry #{idx + 1} must be a mapping: {skill_file}")

        path_val = entry.get("path")
        url_val = entry.get("url")
        if path_val is None and url_val is None:
            raise ValueError(f"Evidence entry #{idx + 1} requires 'path' or 'url': {skill_file}")

        item: dict[str, str] = {}
        if path_val is not None:
            if not isinstance(path_val, str) or not path_val.strip():
                raise ValueError(f"Evidence entry #{idx + 1} has invalid 'path': {skill_file}")
            resolved = _resolve_repo_path(repo_root, path_val.strip(), "Evidence path", skill_file)
            if not resolved.exists():
                raise ValueError(f"Evidence path does not exist '{path_val}': {skill_file}")
            item["path"] = path_val.strip()

        if url_val is not None:
            if not isinstance(url_val, str) or not url_val.strip().startswith(("http://", "https://")):
                raise ValueError(f"Evidence entry #{idx + 1} has invalid 'url': {skill_file}")
            item["url"] = url_val.strip()

        validated.append(item)
    return validated


def validate_metadata(
    metadata: dict[str, Any],
    expected_name: str,
    repo_root: Path,
    skill_file: Path,
) -> dict[str, Any]:
    """Validate the canonical skill metadata contract (strict name + description; optional governance fields)."""
    name = _require_non_empty_str(metadata, "name", skill_file)
    if name != expected_name:
        raise ValueError(f"Name/folder mismatch: {name} != {expected_name} ({skill_file})")
    if not SKILL_NAME_RE.match(name) or len(name) > 64:
        raise ValueError(f"Invalid skill name '{name}': {skill_file}")

    description = _require_non_empty_str(metadata, "description", skill_file)
    if len(description) > 1024:
        raise ValueError(f"Description exceeds 1,024 characters: {skill_file}")

    version = "1.0.0"
    if "version" in metadata:
        version = _require_non_empty_str(metadata, "version", skill_file)
        if not VERSION_RE.match(version):
            raise ValueError(f"Invalid semantic version '{version}': {skill_file}")

    status = "approved"
    if "status" in metadata:
        status = _require_non_empty_str(metadata, "status", skill_file)
        if status not in VALID_STATUSES:
            raise ValueError(
                f"Invalid status '{status}' (expected one of {sorted(VALID_STATUSES)}): {skill_file}"
            )

    owner = ""
    if "owner" in metadata:
        owner = _require_non_empty_str(metadata, "owner", skill_file)

    expected_source = f"skills/{expected_name}/SKILL.md"
    source_of_truth = expected_source
    if "source_of_truth" in metadata:
        source_of_truth = _require_non_empty_str(metadata, "source_of_truth", skill_file)
        if source_of_truth != expected_source:
            raise ValueError(
                f"Invalid 'source_of_truth' '{source_of_truth}' (expected '{expected_source}'): {skill_file}"
            )

    platforms: list[str] = list(SUPPORTED_PLATFORMS)
    if "platforms" in metadata:
        raw_platforms = metadata.get("platforms")
        if not isinstance(raw_platforms, list) or not raw_platforms:
            raise ValueError(f"Missing or empty 'platforms' list: {skill_file}")
        platforms = []
        for platform in raw_platforms:
            if not isinstance(platform, str) or platform not in SUPPORTED_PLATFORMS:
                raise ValueError(
                    f"Unsupported platform '{platform}' (expected subset of {SUPPORTED_PLATFORMS}): {skill_file}"
                )
            if platform in platforms:
                raise ValueError(f"Duplicate platform '{platform}': {skill_file}")
            platforms.append(platform)

    evidence: list[dict[str, str]] = []
    if "evidence" in metadata:
        evidence = validate_evidence(metadata.get("evidence"), repo_root, skill_file)

    explicit_adapters: dict[str, str] = {}
    if "adapters" in metadata and metadata.get("adapters") is not None:
        raw_adapters = metadata.get("adapters")
        if not isinstance(raw_adapters, dict):
            raise ValueError(f"'adapters' must be a mapping of platform to path: {skill_file}")
        for platform, adapter_rel in raw_adapters.items():
            if not isinstance(platform, str) or platform not in SUPPORTED_PLATFORMS:
                raise ValueError(f"Unsupported adapter platform '{platform}': {skill_file}")
            if platform not in platforms:
                raise ValueError(f"Adapter platform '{platform}' is not declared in 'platforms': {skill_file}")
            if not isinstance(adapter_rel, str) or not adapter_rel.strip():
                raise ValueError(f"Invalid adapter path for '{platform}': {skill_file}")
            explicit_adapters[platform] = adapter_rel.strip()

    return {
        "name": name,
        "description": description,
        "version": version,
        "status": status,
        "owner": owner,
        "source_of_truth": source_of_truth,
        "platforms": platforms,
        "evidence": evidence,
        "adapters": explicit_adapters,
    }


def resolve_adapters(
    repo_root: Path,
    name: str,
    platforms: list[str],
    explicit_adapters: dict[str, str],
    skill_file: Path,
) -> dict[str, Path]:
    """Resolve and validate platform adapters for a canonical skill."""
    adapters_root = (repo_root / "skills" / "adapters").resolve()
    resolved: dict[str, Path] = {}

    for platform, rel_path in explicit_adapters.items():
        adapter_path = _resolve_repo_path(repo_root, rel_path, f"Adapter path ({platform})", skill_file)
        if not adapter_path.is_relative_to(adapters_root / platform):
            raise ValueError(
                f"Adapter path for '{platform}' must live under skills/adapters/{platform}/: {skill_file}"
            )
        if not adapter_path.is_file():
            raise ValueError(f"Referenced adapter does not exist '{rel_path}': {skill_file}")
        resolved[platform] = adapter_path

    for platform in SUPPORTED_PLATFORMS:
        convention_path = (adapters_root / platform / f"{name}.md").resolve()
        if not convention_path.is_file():
            continue
        if platform not in platforms:
            raise ValueError(
                f"Adapter exists for undeclared platform '{platform}': {convention_path.relative_to(repo_root)}"
            )
        if platform in resolved and resolved[platform] != convention_path:
            raise ValueError(
                f"Conflicting adapter paths for '{platform}': "
                f"{resolved[platform].relative_to(repo_root)} vs {convention_path.relative_to(repo_root)}"
            )
        resolved[platform] = convention_path

    for platform, adapter_path in resolved.items():
        content = adapter_path.read_text(encoding="utf-8")
        if not content.strip():
            raise ValueError(f"Adapter file is empty: {adapter_path.relative_to(repo_root)}")
        if platform == "chrome-gemini" and FRONTMATTER_RE.match(content):
            raise ValueError(
                f"Chrome Gemini adapter must not contain YAML frontmatter: {adapter_path.relative_to(repo_root)}"
            )

    return resolved


def validate_dist_root(repo_root: Path, dist_root: Path, skills_root: Path) -> None:
    """Reject output directories that overlap repository sources or unexpected files."""
    git_root = (repo_root / ".git").resolve()

    if dist_root == repo_root or repo_root.is_relative_to(dist_root):
        raise ValueError(f"Refusing unsafe --dist-root equal to or containing repo root: {dist_root}")
    if dist_root == skills_root or dist_root.is_relative_to(skills_root) or skills_root.is_relative_to(dist_root):
        raise ValueError(f"Refusing unsafe --dist-root overlapping skills directory: {dist_root}")
    if dist_root == git_root or dist_root.is_relative_to(git_root):
        raise ValueError(f"Refusing unsafe --dist-root targeting .git directory: {dist_root}")

    if dist_root.exists():
        if not dist_root.is_dir():
            raise ValueError(f"Refusing --dist-root that is not a directory: {dist_root}")
        for entry in dist_root.iterdir():
            if entry.name not in MANAGED_DIST_ENTRIES:
                raise ValueError(
                    f"Refusing to clean unsafe --dist-root containing unexpected entry: {entry}"
                )
        if (
            dist_root.is_relative_to(repo_root)
            and dist_root != (repo_root / "dist").resolve()
            and (dist_root / ".gitkeep").exists()
        ):
            raise ValueError(f"Refusing --dist-root targeting tracked placeholder directory: {dist_root}")


def prepare_dist_root(dist_root: Path) -> None:
    """Clear only generated build artifacts in dist_root while preserving .gitkeep."""
    dist_root.mkdir(parents=True, exist_ok=True)
    for subdir in ("skills", "chrome-gemini", "bundles", "uploads"):
        target = dist_root / subdir
        if target.is_symlink() or target.is_file():
            target.unlink()
        elif target.is_dir():
            shutil.rmtree(target)
        target.mkdir(parents=True)

    for upload_sub in (
        "01-model-agnostic-zips",
        "02-gemini-web",
        "03-claude-ai",
        "04-chatgpt-codex",
        "05-antigravity",
        "06-chrome-gemini-txt",
    ):
        (dist_root / "uploads" / upload_sub).mkdir(parents=True, exist_ok=True)

    index_path = dist_root / "index.json"
    if index_path.exists() or index_path.is_symlink():
        index_path.unlink()


def build_chrome_gemini_export(body: str, adapter_path: Path | None) -> str:
    """Compose the frontmatter-free Chrome Gemini export from canonical body and adapter."""
    parts = [body.strip()]
    if adapter_path is not None:
        parts.append(adapter_path.read_text(encoding="utf-8").strip())
    return "\n\n".join(part for part in parts if part) + "\n"


def _is_ignored_path(rel_path: Path, exclude_non_runtime: bool = False) -> bool:
    """Return True if any path segment is macOS/Python junk or excluded non-runtime metadata."""
    if rel_path.name in IGNORED_FILE_NAMES or rel_path.name.endswith(".pyc"):
        return True
    if any(part in IGNORED_DIR_NAMES for part in rel_path.parts):
        return True
    if exclude_non_runtime:
        if rel_path.name in NON_RUNTIME_ZIP_FILE_NAMES and len(rel_path.parts) == 1:
            return True
        if any(part in NON_RUNTIME_ZIP_DIR_NAMES for part in rel_path.parts):
            return True
    return False


def write_reproducible_zip(
    source_dir: Path,
    bundle_path: Path,
    root_folder_name: str | None,
    exclude_non_runtime: bool = True,
    strip_scripts: bool = False,
) -> tuple[list[Path], list[Path]]:
    """Write a deterministic zip nesting entries under <root_folder_name>/ (None = archive root).

    Returns (included, stripped) relative paths, counted after all exclusions and stripping.
    """
    included: list[Path] = []
    stripped: list[Path] = []
    with zipfile.ZipFile(bundle_path, "w", zipfile.ZIP_DEFLATED) as bundle:
        for file_path in sorted(source_dir.rglob("*")):
            if not file_path.is_file():
                continue
            rel_path = file_path.relative_to(source_dir)
            if _is_ignored_path(rel_path, exclude_non_runtime=exclude_non_runtime):
                continue
            if strip_scripts and rel_path.suffix.lower() in SCRIPT_SUFFIXES:
                stripped.append(rel_path)
                continue
            arc_name = rel_path.as_posix() if root_folder_name is None else f"{root_folder_name}/{rel_path.as_posix()}"
            info = zipfile.ZipInfo(filename=arc_name, date_time=ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            mode = 0o755 if os.access(file_path, os.X_OK) else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            bundle.writestr(info, file_path.read_bytes())
            included.append(rel_path)
    return included, stripped


def _has_bundled_assets(skill_dir: Path) -> bool:
    """Return True if skill_dir contains runtime files or subdirectories beyond SKILL.md."""
    for child in skill_dir.iterdir():
        if (
            child.name == "SKILL.md"
            or child.name in IGNORED_FILE_NAMES
            or child.name in IGNORED_DIR_NAMES
            or child.name in NON_RUNTIME_ZIP_FILE_NAMES
            or child.name in NON_RUNTIME_ZIP_DIR_NAMES
        ):
            continue
        if child.is_dir() or child.is_file():
            return True
    return False


def _prune_gemini_prompt_router_refs(stage_dir: Path) -> None:
    """Keep only active-tier model guides and drop the archive registry for Gemini Web."""
    archive_file = stage_dir / "references" / "model-registry-archive.md"
    if archive_file.exists():
        archive_file.unlink()

    guides_dir = stage_dir / "references" / "model-guides"
    if not guides_dir.is_dir():
        return

    for guide_path in guides_dir.rglob("*.md"):
        try:
            fm, _ = parse_frontmatter(guide_path.read_text(encoding="utf-8"))
        except ValueError:
            fm = {}
        if fm.get("tier") != "active":
            guide_path.unlink()


def _build_gemini_web_zip(
    name: str,
    description: str,
    body: str,
    source_dir: Path,
    dest_zip: Path,
) -> None:
    """Build Gemini Web zip with <skill-name>/SKILL.md and strict 2-key frontmatter."""
    with tempfile.TemporaryDirectory() as tmp:
        stage_dir = Path(tmp) / name
        stage_dir.mkdir(parents=True, exist_ok=True)

        # Inline markdown references for single-file Gemini Web skills so the parser keeps full context.
        effective_body = body
        if name in INLINE_GEMINI_REF_SKILLS and (source_dir / "references").is_dir():
            ref_sections: list[str] = []
            for ref_md in sorted((source_dir / "references").glob("*.md")):
                ref_sections.append(
                    f"## Bundled Reference: {ref_md.name}\n\n{ref_md.read_text(encoding='utf-8').strip()}"
                )
            if ref_sections:
                effective_body = f"{body.strip()}\n\n" + "\n\n".join(ref_sections)
            (stage_dir / "SKILL.md").write_text(
                render_minimal_skill_md(name, description, effective_body),
                encoding="utf-8",
            )
        else:
            shutil.copytree(
                source_dir,
                stage_dir,
                dirs_exist_ok=True,
                ignore=shutil.ignore_patterns(
                    ".DS_Store",
                    "Thumbs.db",
                    "__MACOSX",
                    "__pycache__",
                    "*.pyc",
                    "evals",
                    "BUILD-NOTES.md",
                    "CREDITS.md",
                    "README.md",
                ),
            )
            (stage_dir / "SKILL.md").write_text(
                render_minimal_skill_md(name, description, effective_body),
                encoding="utf-8",
            )

        if name == "prompt-router":
            _prune_gemini_prompt_router_refs(stage_dir)

        included, stripped = write_reproducible_zip(
            stage_dir, dest_zip, root_folder_name=None, exclude_non_runtime=True, strip_scripts=True
        )

        if len(included) > GEMINI_MAX_FILES:
            print(f"[WARN] {name}: Gemini zip has {len(included)} files (limit {GEMINI_MAX_FILES}).")
        zip_bytes = dest_zip.stat().st_size
        if zip_bytes > GEMINI_MAX_ZIP_BYTES:
            print(f"[WARN] {name}: Gemini zip is {zip_bytes / (1024 * 1024):.1f} MB (limit 100 MB).")
        if stripped:
            texts = [
                (stage_dir / rel).read_text(encoding="utf-8", errors="ignore")
                for rel in included
                if rel.suffix.lower() == ".md"
            ]
            referenced = [
                rel.as_posix()
                for rel in stripped
                if any(rel.as_posix() in text or rel.name in text for text in texts)
            ]
            if referenced:
                print(f"[WARN] {name}: Gemini zip strips scripts still referenced in markdown: {referenced}")


def collect_skills(repo_root: Path) -> list[dict[str, Any]]:
    """Discover and validate all canonical skills in the repository."""
    skills_root = (repo_root / "skills").resolve()
    if not skills_root.is_dir():
        raise ValueError(f"Missing skills directory: {skills_root}")

    collected: list[dict[str, Any]] = []
    for skill_dir in sorted(path for path in skills_root.iterdir() if path.is_dir()):
        if skill_dir.name.startswith(".") or skill_dir.name in SKIP_SKILL_DIRS:
            continue

        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            raise ValueError(f"Missing SKILL.md in canonical skill directory: {skill_dir}")

        text = skill_file.read_text(encoding="utf-8")
        raw_metadata, body = parse_frontmatter(text)
        if not body.strip():
            raise ValueError(f"Skill body is empty: {skill_file}")

        validated = validate_metadata(raw_metadata, skill_dir.name, repo_root, skill_file)
        adapters = resolve_adapters(
            repo_root,
            validated["name"],
            validated["platforms"],
            validated["adapters"],
            skill_file,
        )
        collected.append(
            {
                "skill_dir": skill_dir,
                "skill_file": skill_file,
                "metadata": validated,
                "body": body,
                "adapters": adapters,
                "has_bundled_assets": _has_bundled_assets(skill_dir),
            }
        )

    return collected


def collect_chrome_catalog(repo_root: Path) -> list[dict[str, Any]]:
    """Discover isolated Chrome-only micro-skills under skills/chrome-gemini/catalog/."""
    catalog_root = (repo_root / "skills" / "chrome-gemini" / "catalog").resolve()
    if not catalog_root.is_dir():
        return []

    items: list[dict[str, Any]] = []
    for skill_dir in sorted(path for path in catalog_root.iterdir() if path.is_dir()):
        if skill_dir.name.startswith("."):
            continue
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            raise ValueError(f"Missing SKILL.md in Chrome catalog directory: {skill_dir}")
        text = skill_file.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        name = _require_non_empty_str(meta, "name", skill_file)
        description = _require_non_empty_str(meta, "description", skill_file)
        items.append(
            {
                "name": name,
                "folder": skill_dir.name,
                "description": description,
                "body": body,
                "canonical_path": skill_file.relative_to(repo_root).as_posix(),
            }
        )
    return items


def sync_antigravity_workspace(repo_root: Path, skills: list[dict[str, Any]]) -> None:
    """Mirror canonical skills into <repo_root>/.agents/skills/<skill-name>/."""
    agents_skills_root = repo_root / ".agents" / "skills"
    if agents_skills_root.exists():
        shutil.rmtree(agents_skills_root)
    agents_skills_root.mkdir(parents=True, exist_ok=True)

    for entry in skills:
        name = entry["metadata"]["name"]
        shutil.copytree(
            entry["skill_dir"],
            agents_skills_root / name,
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns(".DS_Store", "Thumbs.db", "__MACOSX", "__pycache__", "*.pyc"),
        )


def build(repo_root: Path, dist_root: Path) -> list[dict[str, object]]:
    """Validate canonical skills and emit reproducible exports into dist_root."""
    resolved_repo = repo_root.resolve()
    resolved_dist = dist_root.resolve()
    skills_root = (resolved_repo / "skills").resolve()

    validate_dist_root(resolved_repo, resolved_dist, skills_root)
    skills = collect_skills(resolved_repo)
    chrome_catalog = collect_chrome_catalog(resolved_repo)
    prepare_dist_root(resolved_dist)
    sync_antigravity_workspace(resolved_repo, skills)

    index: list[dict[str, object]] = []
    for entry in skills:
        skill_dir: Path = entry["skill_dir"]
        skill_file: Path = entry["skill_file"]
        metadata: dict[str, Any] = entry["metadata"]
        body: str = entry["body"]
        adapters: dict[str, Path] = entry["adapters"]
        has_assets: bool = entry["has_bundled_assets"]
        name: str = metadata["name"]
        description: str = metadata["description"]
        readiness_label = "[READY:MULTI-FILE-BUNDLE]" if has_assets else "[READY:UNIVERSAL-ZIP]"

        output_dir = resolved_dist / "skills" / name
        shutil.copytree(
            skill_dir,
            output_dir,
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns(".DS_Store", "Thumbs.db", "__MACOSX", "__pycache__", "*.pyc"),
        )
        # Ensure strict 2-field YAML frontmatter inside exported dist skill copy.
        minimal_md = render_minimal_skill_md(name, description, body)
        (output_dir / "SKILL.md").write_text(minimal_md, encoding="utf-8")

        chrome_gemini_rel: str | None = None
        if "chrome-gemini" in metadata["platforms"]:
            chrome_path = resolved_dist / "chrome-gemini" / f"{name}.txt"
            chrome_path.write_text(
                build_chrome_gemini_export(body, adapters.get("chrome-gemini")),
                encoding="utf-8",
            )
            chrome_gemini_rel = chrome_path.relative_to(resolved_dist).as_posix()

        bundle_path = resolved_dist / "bundles" / f"{name}.zip"
        write_reproducible_zip(output_dir, bundle_path, root_folder_name=name)

        # Platform-readiness upload folders
        upload_paths: dict[str, str] = {}
        if not has_assets:
            agnostic_zip = resolved_dist / "uploads" / "01-model-agnostic-zips" / f"{name}.zip"
            write_reproducible_zip(output_dir, agnostic_zip, root_folder_name=name)
            upload_paths["model_agnostic_zip"] = agnostic_zip.relative_to(resolved_dist).as_posix()

        gemini_zip = resolved_dist / "uploads" / "02-gemini-web" / f"{name}.zip"
        _build_gemini_web_zip(name, description, body, output_dir, gemini_zip)
        upload_paths["gemini_web_zip"] = gemini_zip.relative_to(resolved_dist).as_posix()

        claude_zip = resolved_dist / "uploads" / "03-claude-ai" / f"{name}.zip"
        write_reproducible_zip(output_dir, claude_zip, root_folder_name=name)
        upload_paths["claude_ai_zip"] = claude_zip.relative_to(resolved_dist).as_posix()

        chatgpt_zip = resolved_dist / "uploads" / "04-chatgpt-codex" / f"{name}.zip"
        chatgpt_md = resolved_dist / "uploads" / "04-chatgpt-codex" / f"{name}.md"
        write_reproducible_zip(output_dir, chatgpt_zip, root_folder_name=name)
        chatgpt_md.write_text(minimal_md, encoding="utf-8")
        upload_paths["chatgpt_zip"] = chatgpt_zip.relative_to(resolved_dist).as_posix()
        upload_paths["chatgpt_md"] = chatgpt_md.relative_to(resolved_dist).as_posix()

        antigravity_dir = resolved_dist / "uploads" / "05-antigravity" / name
        shutil.copytree(
            skill_dir,
            antigravity_dir,
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns(".DS_Store", "Thumbs.db", "__MACOSX", "__pycache__", "*.pyc"),
        )
        upload_paths["antigravity_dir"] = antigravity_dir.relative_to(resolved_dist).as_posix()

        index.append(
            {
                "name": name,
                "description": description,
                "version": metadata["version"],
                "status": metadata["status"],
                "readiness_label": readiness_label,
                "has_bundled_assets": has_assets,
                "owner": metadata["owner"],
                "platforms": metadata["platforms"],
                "canonical_path": skill_file.relative_to(resolved_repo).as_posix(),
                "bundle_path": bundle_path.relative_to(resolved_dist).as_posix(),
                "chrome_gemini_path": chrome_gemini_rel,
                "upload_paths": upload_paths,
                "adapters": {
                    platform: path.relative_to(resolved_repo).as_posix()
                    for platform, path in sorted(adapters.items())
                },
            }
        )

    chrome_index: list[dict[str, str]] = []
    for item in chrome_catalog:
        txt_path = resolved_dist / "uploads" / "06-chrome-gemini-txt" / f"{item['folder']}.txt"
        txt_path.write_text(item["body"].strip() + "\n", encoding="utf-8")
        chrome_index.append(
            {
                "name": item["name"],
                "description": item["description"],
                "readiness_label": "[READY:CHROME-ONLY]",
                "canonical_path": item["canonical_path"],
                "upload_txt_path": txt_path.relative_to(resolved_dist).as_posix(),
            }
        )

    index_payload = {
        "generated_from": "skills/",
        "total_canonical": len(index),
        "total_chrome_catalog": len(chrome_index),
        "skills": index,
        "chrome_catalog": chrome_index,
    }
    index_path = resolved_dist / "index.json"
    index_path.write_text(json.dumps(index_payload, indent=2) + "\n", encoding="utf-8")
    return index


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--dist-root", type=Path, default=None)
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Validate canonical skills and adapters without writing dist outputs.",
    )
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    if args.validate_only:
        skills = collect_skills(repo_root)
        print(f"Validated {len(skills)} canonical skills in {repo_root}")
        return

    dist_root = (args.dist_root or repo_root / "dist").resolve()
    skills = build(repo_root, dist_root)
    print(f"Built {len(skills)} canonical skill exports in {dist_root}")


if __name__ == "__main__":
    main()
