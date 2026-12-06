# Canonical skills migration

## Objective

Establish a single canonical source of truth for reusable skills while preserving explicit platform adaptations for Gemini in Chrome, Claude, Antigravity, and local LLM workflows.

## Target architecture

```text
skills/
├── <skill-name>/
│   ├── SKILL.md
│   ├── references/
│   ├── assets/
│   └── scripts/
├── adapters/
│   ├── antigravity/
│   ├── chrome-gemini/
│   ├── claude/
│   └── local-llm/
└── migration/

scripts/
└── build_skills.py

 dist/
├── skills/
├── chrome-gemini/
├── bundles/
└── index.json
```

## Principles

1. `skills/<skill-name>/SKILL.md` is canonical.
2. Platform differences are explicit adapters, not duplicate skills.
3. Evidence, research, schemas, governance, and evaluations remain separate from deployable skill code.
4. Generated exports belong in `dist/` and must not be manually maintained.
5. Every migration decision is recorded in `skills/migration/inventory.md`.

## Migration sequence

1. Audit every legacy platform folder.
2. Identify canonical skills, overlaps, duplicates, and one-off prompts.
3. Create canonical `SKILL.md` files from shared workflows.
4. Move platform-specific variations into adapters.
5. Link evidence, governance status, schemas, and evaluations.
6. Run the build script and validate generated exports.
7. Deprecate legacy folders only after the migration inventory is complete.

## Build outputs

| Output | Purpose |
|---|---|
| `dist/skills/<skill-name>/` | Portable skill bundle with normalized 2-key YAML frontmatter (`name`, `description`) |
| `dist/bundles/<skill-name>.zip` | Reproducible upload-ready archive nested under `<skill-name>/SKILL.md` |
| `dist/uploads/01-model-agnostic-zips/` | Self-contained `[READY:UNIVERSAL-ZIP]` single-file skill archives |
| `dist/uploads/02-gemini-web/` | Gemini Web archives: flat (`SKILL.md` at the root), scripts stripped, Markdown references inlined where configured, and `prompt-router` pruned to active-tier model guides only (archive registry and non-active guides omitted) |
| `dist/uploads/03-claude-ai/` | Full runtime multi-file archives for Claude.ai (excluding `evals/` and repo dev notes) |
| `dist/uploads/04-chatgpt-codex/` | Upload archives + copy-ready `.md` exports for ChatGPT and Codex |
| `dist/uploads/05-antigravity/` | Unpacked skill directories (also mirrored to gitignored `.agents/skills/`) |
| `dist/uploads/06-chrome-gemini-txt/` | Frontmatter-free `.txt` prompts for the 24 isolated Chrome catalog micro-skills |
| `dist/chrome-gemini/<skill-name>.txt` | Frontmatter-free prompt for canonical skills declaring `chrome-gemini` |
| `dist/index.json` | Machine-readable manifest covering `skills` (15) and `chrome_catalog` (24) |

## Validation

The build script (`scripts/build_skills.py`) validates:

- `SKILL.md` exists for every canonical skill directory under `skills/<skill-name>/`
- YAML frontmatter parses cleanly and requires `name` and `description` (while validating optional governance fields `version`, `status`, `owner`, `source_of_truth`, `platforms`, `evidence` whenever present)
- `name` is valid kebab-case (`<= 64` chars) and matches its parent folder
- `description` is present (including folded/multiline YAML values) and `<= 1,024` characters
- When present, `version` is semantic (`vX.Y` / `X.Y.Z`), `status` is `draft | approved | deprecated`, `source_of_truth` points to `skills/<skill-name>/SKILL.md`, `platforms` is a non-empty subset of supported platforms, and `evidence` paths exist
- Adapter references (`adapters` metadata or `skills/adapters/<platform>/<skill-name>.md`) resolve to existing files for declared platforms, and Chrome Gemini adapters contain no YAML frontmatter
- `--dist-root` never overlaps repository source directories or deletes unexpected files (preserving `dist/.gitkeep`)
- Generated `.zip` archives always nest under `<skill-name>/SKILL.md`, omit `.DS_Store` / `__MACOSX` and non-runtime files (`evals/`, `BUILD-NOTES.md`, `CREDITS.md`, `README.md`), and remain byte-reproducible
