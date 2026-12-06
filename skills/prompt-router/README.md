# prompt-router skill

A portable, modular skill for writing, optimising, adapting and reviewing LLM prompts and context, and recommending the best-fit model, reasoning effort, and run settings for a prompt draft. It reduces prompt, context and token bloat while preserving essential meaning and task requirements.

## Package layout

- `SKILL.md` — always loaded: the 5 safeguards, intake, route table, model lookup, output tiers and the pre-return gate.
- `references/patterns.md` — loaded on `write` and `optimise` only: literal-token rules, Karpathy rules, Context Audit, coding-task brief and Claude-target rules.
- `references/review.md` / `references/adapt.md` — lazy route shards, loaded only on `review` / `adapt`.
- `references/model-registry.md` — active shortlist (`tier: active` guides, with a guide-backed `Profile` column), read when resolving or recommending a model.
- `references/model-registry-archive.md` — all other models, read once only on a shortlist miss.
- `references/model-guides/` — 89 model-specific guides (85 from the supplied archive plus 4 frontier model and orchestrator guides).
- `references/platform-guides/` — provider/client/plan notes kept separate from model behaviour.
- `evals/` — evaluation cases, trigger tests, manual tests and fixture prompts.
- `CREDITS.md` — provenance and licence notices.

## Core routes

- **Write** — turn a brief, sketch or notes into a complete prompt (resolves a recommended model, effort level, and guide-supported run settings when no model is named).
- **Optimise** — materially improve prompts and context; remove redundancy and token/context bloat while preserving the task contract (resolves a recommended model, effort level, and guide-supported run settings when no model is named).
- **Adapt** — adapt, migrate, port or convert a prompt to or between concrete models (`[source unspecified]` runs with the named target guide alone; unspecified, host-only, or family-only targets fail closed to `clarify`). `prompt-router` handles adapt/migrate/port/convert; the separate `migrate-prompt` skill is retired.
- **Review** — identify material weaknesses without rewriting, and handle standalone model/effort/run-settings selection on a draft; applies model-specific checks only when material and never manufactures findings merely because a model was recommended.
- **Clarify** — fail-closed gate asking one focused question (0 guides read) when input is empty, a model phrase is unresolved/ambiguous, an `adapt` target is missing/host-only, or a `write` brief has materially divergent readings.

## Portability

The package uses relative references and does not require a separate migration skill, vendor-specific absolute paths, a plugin cache, a shell, or a named file-reading tool. A host must still support loading a skill and reading its packaged reference files. If it cannot, the skill must say so rather than pretending a guide was consulted.

Keep the directory structure intact when installing. Do not copy only `SKILL.md`.

## Platform profiles

- `references/platform-guides/codex-cli-chatgpt-go.md` records this user's reported selectable Codex CLI models under ChatGPT Go.
- `references/platform-guides/perplexity-pro.md` records this user's reported GPT-6.1 Sol access through Perplexity Pro.
- `references/platform-guides/google-ai-pro-antigravity.md` records this user's observed selectable Antigravity models and Orchestrator options under Google AI Pro, noting that Gemini 4 Carbon and Carbon Orchestrator are unavailable on Pro and require Google AI Ultra or Gemini Enterprise.

These are account-specific observations, not universal plan guarantees. Re-check the provider's live model picker when availability matters.

## Maintenance

`last_verified` means **last written**, not independently fact-checked against vendor documentation. Model-guide facts are only as current as that date. Update a guide and its frontmatter together, then regenerate both registry files with `.venv/bin/python -I scripts/build_registry.py --write` (check: `--check`; tests: `--self-test`; run separately, the flags are mutually exclusive; stdlib only). It fails on duplicate aliases, aliases that match `references/hosts.json` reserved names, an active guide that is not `status: current` or lacks an 8–16-word (or `unverified`) `profile:`, a `profile:` on an archive guide, and an active count different from `hosts.json` `active_count`; it reports missing and stale (>180 days) guides. To promote or demote a model, add or remove `tier: active` and `profile:` in its guide frontmatter and adjust `active_count`. Platform access notes should be updated separately from model capability notes.

## Conventions

- `(unverified)` in a guide marks an unverified claim: flag it, never present it as established fact.
- Bare `spark` is not an alias. It asks whether Gemini Spark (host, no guide) or `muse-spark-1.3` is meant.

## Migration note

The command stays `prompt-router`. This package replaces the earlier `prompt-router` and retires `migrate-prompt`; adaptation is route **adapt**. Starting from the 85 original guides (`muse-spark-1.3` lost the `spark` alias), the registry now holds 89 guides after adding `gemini-4-neon`, `gemini-4-neon-orchestrator`, `gemini-4-carbon-orchestrator`, and `claude-opus-5-5-orchestrator`.

Canonical source of truth: `skills/prompt-router/` in `prompt-skills-library`. Install or update `~/.claude/skills/prompt-router/` as a one-way derived copy via `rsync -a --delete`. Check registry integrity with `.venv/bin/python -I skills/prompt-router/scripts/build_registry.py --check`.
