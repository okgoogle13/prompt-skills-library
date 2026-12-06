# CLAUDE.md
# Instructions for Claude Code working in this repo

## Commands

- Bootstrap env: `uv sync`
- Validate all prompt/skill cards against schema (runs in CI on push/PR to `main`): `.venv/bin/python scripts/validate_cards.py`
  - Checks `examples/*prompt-card.yaml` and `examples/*skill-card.yaml` for the required root key (`prompt_card`/`skill_card`) and required fields (`id`, `title`, `version`, `status`)
- Validate and build canonical skills + platform upload packages:
  - Validate only: `.venv/bin/python scripts/build_skills.py --validate-only`
  - Build `dist/` & sync `.agents/skills/`: `.venv/bin/python scripts/build_skills.py`
    - Gemini Web ZIPs (`dist/uploads/02-gemini-web/`) are flat (`SKILL.md` at the archive root, no `<skill>/` prefix) and script-free: executable scripts (`.py`, `.sh`, `.js`, etc.) are stripped. `evals/`, root `README.md`/`BUILD-NOTES.md`/`CREDITS.md`, `.DS_Store` and `__pycache__` are excluded. For `prompt-router`, the Gemini Web ZIP also prunes `references/model-registry-archive.md` and non-`tier: active` guides under `references/model-guides/` (retaining only active-tier guides).
    - Claude (`03-claude-ai/`) and `bundles/` ZIPs stay wrapped as `<skill>/SKILL.md` and keep scripts (and all model guides + archive registry for `prompt-router`).
    - Non-failing Gemini build warnings: more than 100 files after exclusions and stripping; finished ZIP over 100 MB; retained Markdown appears to reference a stripped script. The script-reference check is a substring heuristic, not dependency analysis, and can give false positives.
- Validate `prompt-router` registry:
  - `.venv/bin/python -I skills/prompt-router/scripts/build_registry.py --check`
  - `.venv/bin/python -I skills/prompt-router/scripts/build_registry.py --self-test`
- Run unit tests: `.venv/bin/python -m unittest discover -s tests -v`

## Project identity

This is a curated, evidence-based prompt and skills library.
Its purpose is to adapt credible existing best practices into reusable, versioned artifacts
for Gemini in Chrome skills, Claude workflows, Antigravity orchestration, and local LLM use.

## Anti-reinvention rule

Before inventing any new structure, schema, workflow, or taxonomy:
1. Check `sources/registry.md` for an existing credible source that covers the need
2. Check existing prompt cards and skill cards for overlap
3. Only propose a new pattern if there is a documented gap
Always justify why adaptation of existing best practice is not enough.

## Repo structure

```
knowledge/         <- normalized source material (markdown, frontmatter)
schemas/           <- canonical YAML schemas — do not modify without versioning
skills/            <- canonical cross-platform skills (skills/<skill-name>/SKILL.md)
  <skill-name>/    <- canonical skill source (strict kebab-case name + <1024-char description)
  adapters/        <- optional platform-specific overlays (antigravity, chrome-gemini, claude, local-llm)
  chrome-gemini/   <- catalog/<skill-name>/SKILL.md holds 24 isolated browser micro-skills
  migration/       <- migration inventory & decision log
  claude/          <- deprecated legacy platform folder (pointer stubs)
  product-research/<- workflow docs & deprecated au-product-research stub
dist/              <- gitignored build outputs (dist/uploads/01..06, bundles/, index.json)
examples/          <- extracted examples from tutorials and docs
evals/             <- test inputs, expected outputs, regression notes
governance/        <- naming conventions, status model, review cadence
sources/           <- source registry and scraping manifest
kickoff/           <- founding brief and project history
tasks/             <- active task tracking (current phase, backlog, done)
tests/             <- unit tests for build_skills.py packaging and validation
```

## Phase awareness

Current phase: **Phase 1 — Antigravity / cloud**
Next phase: **Phase 2 — VS Code + local LLM** (when new laptop is ready)

In Phase 1:
- Focus on `skills/chrome-gemini/` and `skills/claude/` first
- Set `local_llm_safe: false` on all new skill cards until explicitly adapted
- Flag `local_llm_notes` with what would need to change for local model use

In Phase 2:
- Clone repo in VS Code + Continue.dev + Ollama
- Adapt `local_llm_template` fields in existing skill cards
- Test against real local models and update `eval_status`

## Schema rules

- All prompt cards use `schemas/prompt-card.yaml`
- All skill cards use `schemas/skill-card.yaml`
- Never modify a schema without incrementing its version and adding a changelog entry
- All artifacts must have at least one `source_refs` entry unless purely original

## Naming conventions

| Surface | Format | Example |
|---|---|---|
| Chrome Gemini | `run-<job>` | `run-extract-page-claims` |
| Claude | `critique-<job>` or `rewrite-<job>` | `critique-spec` |
| Antigravity | `author-<job>` or `review-<job>` | `review-prompt` |
| Firecrawl | `extract-<schema>` | `extract-article-evidence` |
| Local LLM | `local-<job>` | `local-summarise-page` |

## Status lifecycle

draft -> approved -> deprecated

Never delete. Mark deprecated first.

## When asked to create a new skill or prompt

1. Check `tasks/backlog.md` for an existing task
2. Check `sources/registry.md` for relevant source material
3. Use the canonical schema from `schemas/`
4. Set status: draft
5. Add to `tasks/in-progress.md`
6. When tested and reviewed, move to `tasks/done.md` and set status: approved

## Task tracking

Before picking up or creating any task:
1. Read `governance/task-planning-methodology.md` — all tasks must have a clear `Done when` criteria
2. Check `tasks/backlog.md` for the next unblocked task in priority order (unresolved dependencies = blocked)
3. Move the task to `tasks/in-progress.md` when started; move to `tasks/done.md` with evidence when complete
4. Do not start P1-007, P1-008, or P1-009 until their `Depends on` tasks are done
5. Read `governance/ingestion-workflow.md` before starting any ingestion task (P1-001 through P1-006)
6. Use `tasks/README.md` for current Phase 1 milestones and outcome definition

## Preferred working style

- Synthesise, classify, normalise, structure
- Flag duplication, ambiguity, and weak sourcing
- Prefer concise structured artifacts over long essays
- Proactively flag issues, gaps, and opportunities
- Use XML tags in Antigravity prompts (no native system instructions there)
