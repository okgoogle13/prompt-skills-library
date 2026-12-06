# Skills migration inventory

This inventory records the migration of legacy platform-first folders and imported Downloads skill bundles into the canonical `skills/<skill-name>/SKILL.md` structure.

## Status

- [x] Audit `skills/antigravity/`
- [x] Audit `skills/chrome-gemini/`
- [x] Audit `skills/claude/`
- [x] Audit `skills/local-llm/`
- [x] Audit and deduplicate 14 Downloads skill bundles (`archived-skill-imports-2026-11-29/`)
- [x] Identify duplicate or overlapping workflows (`ksc-doc-champion` + `ksc-response-bank-builder-utilizer`, `match-my-writing-style`, `au-product-research`)
- [x] Create 15 canonical `skills/<skill-name>/SKILL.md` files with minimal 2-field YAML frontmatter
- [x] Isolate 24 Chrome-only micro-skills under `skills/chrome-gemini/catalog/`
- [x] Generate and validate `dist/` exports, `dist/uploads/01..06`, `index.md`, and `skills-index.md`

## Migration Record

| Source | Proposed Canonical Skill | Readiness Label | Overlap / Conflict | Disposition | Notes |
|---|---|---|---|---|---|
| `skills/claude/prompt-router/` | `skills/prompt-router/SKILL.md` | `[READY:MULTI-FILE-BUNDLE]` | Legacy platform folder | Promoted, stub retained, legacy duplicates removed | Normalized frontmatter to 2 fields (`name`, `description`); legacy `SKILL.md` marked `status: deprecated`; unreferenced duplicate legacy files (`BUILD-NOTES.md`, `CREDITS.md`, `README.md`, `evals/`, `references/`, `scripts/`) removed after router convergence (2026-12-07) |
| `skills/product-research/au-product-research/` + `Downloads/au-product-research.zip` | `skills/au-product-research/SKILL.md` | `[READY:MULTI-FILE-BUNDLE]` | Byte-identical `au-product-research (1).zip`; older repo copy | Promoted & deprecated stub left | Legacy `SKILL.md` marked `status: deprecated`; `02-gemini-web/` inlines Markdown refs |
| `Downloads/portable-skills-library.zip` (8 `.md` skills) | `skills/<name>/SKILL.md` (8 skills) | `[READY:UNIVERSAL-ZIP]` | `match-my-writing-style.zip` (703 B stub); `portable_skills_library_export.md` & `cross_platform_skill_sync.md` duplicates | Imported & normalized | `antigravity-ingestion-prompt.md` saved to `docs/antigravity-ingestion-prompt.md` |
| `Downloads/ksc-doc-champion.zip` + `Downloads/ksc-response-bank-builder-utilizer.zip` | `skills/ksc-response-bank-builder-utilizer/SKILL.md` | `[READY:MULTI-FILE-BUNDLE]` | Overlapping KSC drafts; `ksc-doc-champion` contained raw chat transcript + 4.2 MB binaries | Consolidated & distilled | Transcript stripped; `.docx` and 2 `.pdf`s distilled into anonymized `references/*.md` (raw binaries archived in `~/Downloads/archived-skill-imports-2026-11-29/`) |
| `Downloads/experience-bullet-points-amplifier.zip` | `skills/experience-bullet-points-amplifier/SKILL.md` | `[READY:UNIVERSAL-ZIP]` | Byte-identical `(2).zip`; empty `description: >-` | Imported & normalized | Cleaned legacy Gem wrapper into structured Markdown |
| `Downloads/resume-summary-generator.zip` | `skills/resume-summary-generator/SKILL.md` | `[READY:UNIVERSAL-ZIP]` | Empty `description: >-` | Imported & normalized | Cleaned legacy Gem wrapper into structured Markdown |
| `Downloads/skills-matrix-pro.zip` | `skills/skills-matrix-pro/SKILL.md` | `[READY:UNIVERSAL-ZIP]` | Empty `description: >-`; duplicated `Prompt 3:` block | Imported & normalized | Deduplicated Prompt 3 and cleaned legacy wrapper |
| `Downloads/the-material-3-expressive-architect.zip` | `skills/the-material-3-expressive-architect/SKILL.md` | `[READY:UNIVERSAL-ZIP]` | Unformatted single-block text | Imported & normalized | Structured into clean Markdown phases and artifacts |
| `Downloads/chrome-skills-md.zip` (24 skills) | `skills/chrome-gemini/catalog/<name>/SKILL.md` | `[READY:CHROME-ONLY]` | Browser-only micro-prompts | Isolated | Exported frontmatter-free `.txt` prompts to `dist/uploads/06-chrome-gemini-txt/` |

## Decision rules

Promote an artifact to a canonical skill only when it has:

- A repeatable workflow
- A clear trigger and outcome
- Reusable instructions or references
- A defined output or acceptance criterion

Keep browser-only micro-prompts isolated in `skills/chrome-gemini/catalog/` and one-off prompts as prompt cards or examples rather than polluting the cross-platform upload queue.
