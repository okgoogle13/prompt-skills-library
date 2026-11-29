---
name: cross-platform-skill-sync
description: Use when the user wants to standardize, convert, package, or synchronize reusable AI skills (SKILL.md) across Gemini Web, Gemini in Chrome, Claude, ChatGPT/Codex, Antigravity, and local LLMs from a Git-backed source of truth. Do not load for simple flat Markdown file exports without platform packaging.
---

# Skill: Cross-Platform Skill Library Sync

## Purpose

Standardize, convert, and synchronize reusable AI skills and prompt presets across Gemini (`SKILL.md`), Gemini in Chrome, Claude (web and Claude Code), ChatGPT/Codex, and local LLMs using a Git-backed single source of truth.

## When to Use

* When the user wants to sync skills between Gemini in Chrome and `SKILL.md`-based assistant skill libraries.

* When maintaining or exporting a cross-platform prompt and skill library targeting Claude, ChatGPT/GPT, Gemini, and local LLMs (such as Ollama or LM Studio) from the GitHub repository `https://github.com/okgoogle13/prompt-skills-library`.

## Inputs

* **Required:** One or more skill definitions (either `SKILL.md` files from `skills/<skill-name>/SKILL.md` or copied name/prompt pairs from Gemini in Chrome).

* **Optional:** Target platforms (defaults to all supported platforms: Gemini, Gemini in Chrome, Claude, ChatGPT/Codex, and local LLMs) and repository build configuration.

## Procedure

1. **Standardize Source of Truth:** Store each skill in `skills/<skill-name>/SKILL.md` with YAML frontmatter (`name`, `description`) and a Markdown instruction body, plus optional `scripts/`, `references/`, or `assets/` subdirectories.

2. **Import from Gemini in Chrome:**

   * Open Gemini in Chrome and type `/` in the prompt box or navigate to `chrome://skills/browse`.

   * Open **Edit** on each custom skill to copy its name and prompt text.

   * Convert the copied prompt into a structured `SKILL.md` file with trigger-oriented YAML frontmatter.

3. **Export to Target Platforms:**

   * **Gemini (app/web), Claude (web & Claude Code), ChatGPT/Codex:** Package each skill folder into a `.zip` bundle or standalone `SKILL.md` for upload/loading.

   * **Gemini in Chrome:** Strip YAML frontmatter and condense multi-step instructions into a single plain-text prompt suitable for `/` **Add Skill +** (noting that multi-file or tool-backed skills do not port 1:1).

   * **Local LLMs (Ollama, LM Studio, etc.):** Generate stripped `.txt` prompt files and an `index.json` manifest (`name`, `description`, `path`) so local wrappers can inject metadata into the system prompt and lazy-load the full `SKILL.md` body on match.

## Output Format

* Canonical source files at `skills/<skill-name>/SKILL.md`.

* Build outputs in `dist/` consisting of:

  * Per-skill `.zip` bundles for Gemini, Claude, and ChatGPT/Codex.

  * Plain-text `.txt` prompts (frontmatter stripped) for Gemini in Chrome and local LLMs.

  * An `index.json` manifest containing `name`, `description`, and `path` for programmatic discovery.

## Rules and Constraints

* **Platform Dependency:** Targets GitHub repository `https://github.com/okgoogle13/prompt-skills-library`, Gemini (`SKILL.md` / Settings > Skills > Upload), Gemini in Chrome (`chrome://skills/browse`), Claude / Claude Code, ChatGPT / Codex, and local LLM wrappers.

* **Always** write the YAML `description` as a trigger (starting with *"Use when the user..."*) rather than a passive summary so auto-matching works across Claude, ChatGPT, and Gemini.

* **Always** keep `description` under 1,024 characters to satisfy Gemini metadata limits while remaining compatible with all other platforms.

* **Never** assume automatic bidirectional sync between Gemini in Chrome and `SKILL.md` libraries; always treat `SKILL.md` in Git as the single source of truth and generate platform exports from it.

## Quality Checks

* Confirm every skill's `description` is under 1,024 characters and phrased as a trigger condition.

* Confirm exported `.zip` bundles contain a valid `SKILL.md` at the expected path.

* Confirm Gemini in Chrome exports have YAML frontmatter removed and fit within a single-prompt format.

* If a multi-file skill cannot port 1:1 to Gemini in Chrome, explicitly document the limitation or provide a condensed single-prompt variant.

## Examples

* **Input:** A copied Gemini in Chrome skill name and prompt text.

* **Output:** A `skills/<skill-name>/SKILL.md` file with `< 1,024`-character trigger `description`, plus generated `dist/<skill-name>.zip`, `dist/<skill-name>.txt`, and updated `dist/index.json` entry.

## Source Evidence

* `"i want to sync my gemini in chrome skills with the skills here. can you review and help me identify the simplest quickest easiest way to achieve this?"` — \[2026-11-17\]

* `"and what if i want to build a prompt library for all models claude gpt gemini local llms .....as per my project  https://github.com/okgoogle13/prompt-skills-library"` — \[2026-11-17\]
