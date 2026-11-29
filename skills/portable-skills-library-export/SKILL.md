---
name: portable-skills-library-export
description: Use when the user asks to export, organize, or document a collection of workflows or prompts into standalone kebab-case Markdown files beginning with a one-line description and accompanied by a master skills-index.md file. Do not load when building .zip platform packages or syncing chrome://skills.
---

# Skill: Portable Skills Library Export

## Purpose
Organize exported skills, workflows, or prompt libraries into a portable, indexable collection of standalone Markdown files with consistent naming and metadata.

## When to Use
- When the user asks to export, organize, or package a set of skills, workflows, or prompts as a portable skills library.
- When deliverables must be structured as one Markdown file per skill accompanied by a master index file (`skills-index.md`).

## Inputs
- **Required:** Source skills, workflows, or prompt definitions to export.
- **Optional:** Target repository or output directory (defaults to a flat set of Markdown files).

## Procedure
1. Identify each distinct, self-contained skill to be exported.
2. Assign each skill a descriptive, stable, kebab-case filename ending in `.md`.
3. Write one standalone Markdown file per skill, beginning line 1 with a concise one-line description suitable for inclusion in a skills index.
4. Preserve all procedural steps, tool names, formatting rules, and constraints within each skill's Markdown body.
5. Compile a master index file named `skills-index.md` listing every exported skill alongside its purpose, trigger conditions, and filename.

## Output Format
- One `.md` file per skill using descriptive, stable, kebab-case filenames (for example: `research-product-shortlist.md`, `polish-copy-concise.md`, `repository-handover.md`).
- Each skill file begins with a single-line description on the first line, followed by the full skill specification.
- One index file named `skills-index.md` containing a structured table or list with columns/fields for:
  - Skill name
  - Purpose
  - Trigger conditions
  - Filename

## Rules and Constraints
- **Always** use one Markdown file per skill; never merge unrelated skills into a single file.
- **Always** use descriptive, stable, kebab-case filenames.
- **Always** begin each skill file with a one-line description suitable for a skills index.
- **Always** provide an index file named `skills-index.md` at the end listing every exported skill, its purpose, trigger conditions, and filename.

## Quality Checks
- Verify every exported skill has its own `.md` file and appears in `skills-index.md`.
- Verify all filenames strictly follow lowercase kebab-case without spaces or underscores.
- Verify line 1 of every skill file is a self-contained one-line description.
- If a skill's trigger conditions are ambiguous or missing, derive them from its stated scope or flag the gap before finalizing.

## Examples
- **Input:** A set of three reusable workflows (product research, concise copy editing, repository handover).
- **Output:** `research-product-shortlist.md`, `polish-copy-concise.md`, `repository-handover.md` (each starting with a one-line description), plus `skills-index.md` mapping each skill's purpose, trigger conditions, and filename.

## Source Evidence
- `"Organise the output as a portable skills library: - Use one Markdown file per skill. - Use filenames that are descriptive, stable, and kebab-case, for example: research-product-shortlist.md, polish-copy-concise.md, repository-handover.md. - Begin each file with a one-line description suitable for a skills index. - At the end, provide an index file named skills-index.md listing every exported skill, its purpose, trigger conditions, and filename."` — [2026-11-27]
