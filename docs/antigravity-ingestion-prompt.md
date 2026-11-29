Operational ingestion and execution prompt for Google Antigravity agents, specifying scopes, sandbox permissions, and cross-referenced Perplexity Agent (Nov 2026) prompt and skill enhancements.

# Antigravity Agent Ingestion & Operationalization Prompt

This guide provides the **required scopes and permission policies** for [Google Antigravity](https://antigravity.google/docs/skills/), a **cross-reference of [Perplexity Agent's latest prompt and skill enhancements](https://www.perplexity.ai/hub/blog/self-improving-skills)** (as of November 2026), and a **copy-ready prompt** to ingest and operationalize `portable-skills-library.zip` in Antigravity App, CLI, or IDE.

## 1. Required Antigravity Scopes & Permission Policies

Configure these settings before running the ingestion prompt (via **Settings > General > Global Permissions**, **Settings > Projects**, or `/permissions` in Antigravity CLI). Remember Antigravity's strict precedence rule: **`Deny > Ask > Allow`** ([Permissions | Google Antigravity Docs](https://antigravity.google/docs/permissions/)).

### Target Skill & Customization Scopes

| Surface / Scope | Path | Purpose |
| :--- | :--- | :--- |
| **Workspace Skills** | `<workspace-root>/.agents/skills/<skill-name>/SKILL.md` | Project-scoped skills committed to Git (`prompt-skills-library`). Legacy `.agent/skills/` is supported, but `.agents/skills/` is the current default ([Agent skills](https://antigravity.google/docs/skills/)). |
| **Global Skills** | `~/.gemini/config/skills/<skill-name>/SKILL.md` | Workstation-wide skills shared across Antigravity App, CLI, and IDE ([Agent skills](https://antigravity.google/docs/skills/)). |
| **Workspace Rules** | `<workspace-root>/.agents/rules/*.md` | Persistent standing constraints and skill-routing rules loaded automatically ([Rules](https://antigravity.google/docs/rules/)). |
| **Lifecycle Hooks** | `<workspace-root>/.agents/hooks.json` | Deterministic `PreToolUse` / `PostToolUse` shell validators (e.g., YAML frontmatter & byte-length checks) ([Verification and guardrails](https://antigravity.google/docs/learn/verification-and-guardrails/)). |

### Recommended Permission Preset & Fine-Grained Rules

- **Recommended Preset:** **`Auto`** (runs commands in the OS-level Terminal sandbox by default and auto-approves safe, reversible host commands while pausing on risky/irreversible actions) or **`Default`** (prompts for all out-of-sandbox commands) ([Agent settings](https://antigravity.google/docs/agent-settings/), [Terminal sandbox](https://antigravity.google/docs/sandbox/)).
- **Recommended CLI Mode:** Start with **`/plan`** (or `Shift + Tab` → `plan`) so the agent produces an approval plan before mutating files, then switch to **`auto`** ([Choose an execution mode](https://antigravity.google/docs/cli/modes/)).

```text
# Allow list (uninterrupted ingestion, validation, and Git packaging)
write_file(.agents/)
write_file(skills/)
write_file(dist/)
write_file(scripts/)
write_file(~/.gemini/config/skills/)         # Optional: include only if installing globally
command(python3)
command(unzip)
command(zip)
command(git status)
command(git diff)
command(git add)
command(git commit)
read_url(github.com)                         # Populates sandbox outbound network allowlist if fetching repo metadata

# Ask list (explicit human gate before remote pushes or external browser/MCP actions)
command(git push)
execute_url(*)
mcp(*)

# Deny list (hard guardrails — always overrides Allow/Ask)
command(rm -rf)
command(sudo)
write_file(.git/)
write_file(~/.ssh)
```

---

## 2. Cross-Reference: Perplexity Agent Prompt & Skill Enhancements (Nov 2026)

Incorporate these current Perplexity Agent API and Computer/Brain patterns directly into the Antigravity skill library so every skill works identically across Antigravity, Gemini, Claude, ChatGPT, and Perplexity:

| Perplexity Agent Enhancement (Nov 2026) | Verified Behavior & Source | How to Operationalize in Antigravity |
| :--- | :--- | :--- |
| **Two-Surface Prompt Separation (`instructions` vs `input`)** | Standing rules (role, tone, hard do/don'ts) live in `instructions`; per-turn entities, timeframes, and retrieval targets live in `input`. Hard constraints belong in structured parameters rather than repeated prose ([Prompt the agent](https://docs.perplexity.ai/docs/agent-api/building-agents/prompt-the-agent)). | Keep standing constraints in `.agents/rules/*.md` and `SKILL.md` bodies; keep user prompts focused strictly on task-specific `input` entities and acceptance criteria. |
| **Negative-Trigger Guardrails in `description`** | `description` (1–1,024 bytes) acts as both routing trigger *and* guard—explicitly stating **when NOT to load** protects the step budget (`load_skill` consumes one turn) ([Skills - Perplexity docs](https://docs.perplexity.ai/docs/agent-api/skills)). | Write every `SKILL.md` `description` in third person, under 1,024 bytes, containing both `"Use when..."` triggers and `"Do not load for..."` exclusions (especially separating `document-design-distiller`, `document-dna-distiller`, `document-family-previewer`, and `gemini-document-template-design-web-preview`). |
| **Prefix Cache Stability (`prompt_cache_key`)** | Dynamic effort levels rely on a stable shared prompt prefix for caching ([Effort - Perplexity docs](https://docs.perplexity.ai/docs/agent-api/effort)). | Keep `.agents/rules/*.md` and `SKILL.md` frontmatter stable and concise; never inject volatile timestamps or per-run state into top-level rule headers. |
| **Deterministic Sandbox Self-Checks** | Custom skills bundle `.py`/`.sh` validators inside `scripts/` that the agent runs in the sandbox to verify output contracts before answering ([Skills - Perplexity docs](https://docs.perplexity.ai/docs/agent-api/skills)). | Pair `SKILL.md` with black-box validator scripts (`scripts/validate_skills.py`) and wire them into `.agents/hooks.json` (`PostToolUse`) so validation is deterministic rather than prompt-only. |
| **Versioned Bundles vs. Inline Skills** | Custom skills are immutable versioned ZIP bundles (≤32 MiB, ≤100 files, one top-level folder + `SKILL.md`), pinned by version in production; inline skills (≤65,536 bytes) handle ephemeral rules ([Skills - Perplexity docs](https://docs.perplexity.ai/docs/agent-api/skills)). | Export each skill in `dist/perplexity/<skill-name>.zip` with a single top-level `<skill-name>/SKILL.md` folder (≤32 MiB) and semantic version metadata for safe pinning. |
| **Self-Improving Skills Loop (Perplexity Brain)** | 4-stage loop (**Evidence → Reflection → Verification → Activation**): requires **2+ independent occurrences** to create a new skill, **1 grounded occurrence** (max 1 edit per run) to update an existing skill, and enforces a **cap of ~10 active personal skills** (retiring stale ones to avoid discovery-index bloat) ([Self-improving skills](https://www.perplexity.ai/hub/blog/self-improving-skills)). | Mirror this workflow with Antigravity's `/learn` command (which generates `learning_proposal.md` for human review before applying) ([Learn command](https://antigravity.google/docs/commands/learn/)). Keep the active catalog concise (currently 8 skills) and require explicit retirement justification before exceeding 10 active global skills. |

---

## 3. Copy-Ready Antigravity Ingestion & Execution Prompt

Paste the block below directly into **Antigravity App, CLI, or IDE** inside your `prompt-skills-library` workspace after placing `portable-skills-library.zip` in the workspace root (or adjust the archive path in `INPUT`).

```markdown
/plan

You are executing a deterministic skills-library ingestion and cross-platform packaging workflow inside this workspace (`https://github.com/okgoogle13/prompt-skills-library`).

### INPUT
- Source archive: `./portable-skills-library.zip` (contains 8 kebab-case skill `.md` files plus `skills-index.md`).
- Target workspace skill directory: `./.agents/skills/`
- Target canonical repo directory: `./skills/`
- Target cross-platform export directory: `./dist/`
- Optional global sync target (only if approved in plan review): `~/.gemini/config/skills/`

### REQUIRED EXECUTION STEPS
1. **Unpack & Inspect:**
   - Extract `./portable-skills-library.zip` to a temporary staging folder `./tmp_skills_import/`.
   - Verify all 8 skill files and `skills-index.md` are present and non-empty:
     1. `design-distiller.md`
     2. `document-design-distiller.md`
     3. `document-dna-distiller.md`
     4. `document-family-previewer.md`
     5. `gemini-document-template-design-web-preview.md`
     6. `match-my-writing-style.md`
     7. `portable-skills-library-export.md`
     8. `cross-platform-skill-sync.md`

2. **Convert to Open `SKILL.md` Standard (Antigravity + Perplexity + Claude + ChatGPT Compatible):**
   - For each of the 8 skills, create `./skills/<skill-name>/SKILL.md` AND mirror it into `./.agents/skills/<skill-name>/SKILL.md`.
   - Prepend valid YAML frontmatter containing strictly `name` (lowercase kebab-case, 1–64 chars) and `description` (third-person routing trigger, ≤1,024 bytes).
   - **Apply Perplexity Agent negative-trigger guardrails** to every `description`: explicitly state both when to load (`Use when...`) and when NOT to load (`Do not load for...`) so overlapping document skills (`document-design-distiller`, `document-dna-distiller`, `document-family-previewer`, `gemini-document-template-design-web-preview`) never collide or waste step budgets.
   - Preserve the full body instructions, tables, rules, and examples verbatim without dropping technical details.

3. **Author Workspace Routing Rule & Deterministic Validator Hook:**
   - Create `./.agents/rules/skills-governance.md` encoding:
     - Two-surface separation (standing rules in `.agents/rules/` & `SKILL.md`; task-specific entities/constraints in turn `input`).
     - Self-improvement hygiene adapted from Perplexity Brain + Antigravity `/learn`: require ≥2 independent recurring sessions before proposing a new skill, ≥1 grounded failure/correction (scoped to 1 change per run) before updating an existing skill, and enforce a soft cap of 10 active skills (require explicit retirement rationale before adding an 11th).
   - Create `./scripts/validate_skills.py` (callable as a black-box CLI with `--help`) to assert:
     - Valid YAML frontmatter (`name` matches folder, `description` ≤1,024 bytes, includes both positive and negative triggers).
     - Every skill in `./skills/` is mirrored in `./.agents/skills/` and listed in `skills-index.md`.
     - Exported `.zip` bundles contain exactly one top-level `<skill-name>/SKILL.md` folder, ≤100 files, and ≤32 MiB (Perplexity Custom Skills upload contract).
   - Propose a `./.agents/hooks.json` `PostToolUse` hook entry to run `python3 scripts/validate_skills.py` whenever files under `.agents/skills/` or `skills/` are modified.

4. **Generate Cross-Platform Distribution Artifacts (`./dist/`):**
   - Create `./scripts/build_dist.py` and run it to output:
     - `./dist/bundles/<skill-name>.zip` (compatible with Gemini Settings > Skills > Upload, Claude, ChatGPT/Codex, and Perplexity `/v1/skills` custom skill uploads).
     - `./dist/chrome/<skill-name>.txt` (YAML frontmatter stripped, condensed single-prompt header for Gemini in Chrome `/` Add Skill +).
     - `./dist/index.json` (machine-readable manifest with `name`, `description`, `path`, `byte_length`, and `version` for local LLMs such as Ollama/LM Studio and Perplexity inline-skill loading).

5. **Verify, Reload, & Clean Up:**
   - Run `python3 scripts/validate_skills.py` and confirm exit code `0` with zero warnings.
   - Remove `./tmp_skills_import/`.
   - Show a `git status` and diff summary, then remind the user to run `/skills reload` (in Antigravity CLI) or refresh Customizations in the Antigravity side panel before committing or pushing.

### GUARDRAILS & PERMISSION CONSTRAINTS
- Operate strictly within workspace paths unless global sync (`~/.gemini/config/skills/`) is explicitly approved in the plan review.
- Do NOT run `git push`, `rm -rf`, or modify `.git/` or `~/.ssh`.
- Pause after presenting the implementation plan and wait for explicit approval before writing files.
```
