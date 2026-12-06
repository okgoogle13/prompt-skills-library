# Prompt Skills Library — Master Skills Inventory & Deployment Guide

> **Canonical Source of Truth:** `skills/<skill-name>/SKILL.md` (15 cross-platform skills) + `skills/chrome-gemini/catalog/<skill-name>/SKILL.md` (24 isolated Chrome browser micro-skills)
> **Generated Upload Packages:** `dist/uploads/` (built via `python3 scripts/build_skills.py`)
> **Machine-Readable Manifest:** [`dist/index.json`](dist/index.json)

---

## 1. Status & Readiness Labelling System

| Label | Meaning | Upload Subfolder Target |
| :--- | :--- | :--- |
| **`[READY:UNIVERSAL-ZIP]`** | Self-contained `<skill-name>/SKILL.md` with zero external runtime dependencies; uploads 1:1 to Gemini Web (flat zip, `SKILL.md` at root), Claude.ai, ChatGPT, and Antigravity. (12 skills) | `dist/uploads/01-model-agnostic-zips/`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| **`[READY:MULTI-FILE-BUNDLE]`** | Contains `SKILL.md` plus `references/` or `scripts/`. Full runtime zip (excluding `evals/` and repo dev notes) uploads to Claude.ai and ChatGPT; `02-gemini-web/` provides a Gemini-optimized flat zip (`au-product-research` and `ksc-response-bank-builder-utilizer` inline their Markdown references into `SKILL.md`; `prompt-router` bundles its active-tier runtime Markdown guides and prunes `model-registry-archive.md`, non-active guides, and its helper script, which are all kept in the Claude.ai zip). (3 skills) | `dist/uploads/02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| **`[READY:CHROME-ONLY]`** | Browser page/tab micro-prompts exported from `chrome://skills/yourSkills`, stripped of YAML frontmatter into `.txt`. Isolated from web agent upload queues. (24 skills) | `dist/uploads/06-chrome-gemini-txt/` |
| **`[ARCHIVED:DUPLICATE]`** | Byte-identical or superseded Downloads archives moved non-destructively out of active circulation. (5 Downloads items) | `~/Downloads/archived-skill-imports-2026-11-29/duplicate-superseded/` |

---

## 2. Canonical Cross-Platform Skills Inventory (15 Skills)

All 15 skills below use lowercase `kebab-case` folder/skill names, strict 2-key YAML frontmatter (`name`, `description` `< 1,024` chars starting with `"Use when the user..."`), and `<skill-name>/SKILL.md` top-level `.zip` packaging.

| # | Skill Name (`kebab-case`) | Category | Readiness Label | Purpose & Trigger Summary | Canonical Source | Upload Paths (`dist/uploads/`) |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `au-product-research` | Research & Shopping | `[READY:MULTI-FILE-BUNDLE]` | Evidence-grounded Australian consumer product research (exact AU SKUs, AUD landed cost, ACL/RCM checks). *Excludes quick single-tab review summaries.* | `skills/au-product-research/SKILL.md` (+ `references/`) | `02-gemini-web/au-product-research.zip` (inlined refs), `03-claude-ai/au-product-research.zip`, `04-chatgpt-codex/au-product-research.{zip,md}`, `05-antigravity/au-product-research/` |
| 2 | `cross-platform-skill-sync` | Meta / Skills Ops | `[READY:UNIVERSAL-ZIP]` | Standardize, convert, package, and sync `SKILL.md` libraries across Gemini Web, Gemini in Chrome, Claude, ChatGPT/Codex, Antigravity, and local LLMs. | `skills/cross-platform-skill-sync/SKILL.md` | `01-model-agnostic-zips/cross-platform-skill-sync.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 3 | `portable-skills-library-export` | Meta / Skills Ops | `[READY:UNIVERSAL-ZIP]` | Export workflows/prompts into standalone kebab-case `.md` files starting with a 1-line summary plus `skills-index.md`. | `skills/portable-skills-library-export/SKILL.md` | `01-model-agnostic-zips/portable-skills-library-export.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 4 | `prompt-router` | Prompt Engineering | `[READY:MULTI-FILE-BUNDLE]` | Write, optimise, review, or adapt/migrate LLM prompts using local per-model guides and safeguards. | `skills/prompt-router/SKILL.md` (+ `references/`, `scripts/`, `evals/`) | `02-gemini-web/prompt-router.zip`, `03-claude-ai/prompt-router.zip`, `04-chatgpt-codex/prompt-router.{zip,md}`, `05-antigravity/prompt-router/` |
| 5 | `match-my-writing-style` | Writing & Voice | `[READY:UNIVERSAL-ZIP]` | Learn the user's authentic voice from real writing samples and draft/rewrite emails, messages, posts, and documents to match. | `skills/match-my-writing-style/SKILL.md` | `01-model-agnostic-zips/match-my-writing-style.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 6 | `design-distiller` | Design Systems | `[READY:UNIVERSAL-ZIP]` | Scrape and distill a website's visual design system into a 9-module Design MD and composable tokens. | `skills/design-distiller/SKILL.md` | `01-model-agnostic-zips/design-distiller.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 7 | `document-design-distiller` | Document Design | `[READY:UNIVERSAL-ZIP]` | Extract a 9-module Document Design MD from a reference layout AND generate a printable A4/US Letter HTML/CSS template family preview. | `skills/document-design-distiller/SKILL.md` | `01-model-agnostic-zips/document-design-distiller.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 8 | `document-dna-distiller` | Document Design | `[READY:UNIVERSAL-ZIP]` | Extract print and typographic mechanics into a 9-module Document Design MD and portable Token Card without HTML/CSS rendering. | `skills/document-dna-distiller/SKILL.md` | `01-model-agnostic-zips/document-dna-distiller.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 9 | `document-family-previewer` | Document Design | `[READY:UNIVERSAL-ZIP]` | Render a Document Design MD, Token Card, or style brief into a printable A4/US Letter HTML/CSS template family preview. | `skills/document-family-previewer/SKILL.md` | `01-model-agnostic-zips/document-family-previewer.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 10 | `gemini-document-template-design-web-preview` | Document Design | `[READY:UNIVERSAL-ZIP]` | Art-direct editorial application-document families (resume, cover letter, KSC, references) across 3 ambition tiers as printable A4 HTML Canvas previews. | `skills/gemini-document-template-design-web-preview/SKILL.md` | `01-model-agnostic-zips/gemini-document-template-design-web-preview.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 11 | `the-material-3-expressive-architect` | Design Systems | `[READY:UNIVERSAL-ZIP]` | Reverse-engineer visual mood boards/swatches into a Brand Identity Bible and Material 3 (M3) Expressive Technical Style Guide. | `skills/the-material-3-expressive-architect/SKILL.md` | `01-model-agnostic-zips/the-material-3-expressive-architect.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 12 | `ksc-response-bank-builder-utilizer` | Career & Applications | `[READY:MULTI-FILE-BUNDLE]` | Build, search, manage, and adapt KSC Statement of Claims and STAR responses in a CSV response bank with keyword/tone optimization. | `skills/ksc-response-bank-builder-utilizer/SKILL.md` (+ `references/*.md`) | `02-gemini-web/ksc-response-bank-builder-utilizer.zip` (inlined refs), `03-claude-ai/ksc-response-bank-builder-utilizer.zip`, `04-chatgpt-codex/ksc-response-bank-builder-utilizer.{zip,md}`, `05-antigravity/ksc-response-bank-builder-utilizer/` |
| 13 | `experience-bullet-points-amplifier` | Career & Applications | `[READY:UNIVERSAL-ZIP]` | Transform resume duties into quantified PAR (Problem-Action-Result) bullet points aligned to a target job description. | `skills/experience-bullet-points-amplifier/SKILL.md` | `01-model-agnostic-zips/experience-bullet-points-amplifier.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 14 | `resume-summary-generator` | Career & Applications | `[READY:UNIVERSAL-ZIP]` | Draft a concise 3–4 sentence (max 100 words) resume summary tailored to a target role, value proposition, and career goals. | `skills/resume-summary-generator/SKILL.md` | `01-model-agnostic-zips/resume-summary-generator.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |
| 15 | `skills-matrix-pro` | Career & Applications | `[READY:UNIVERSAL-ZIP]` | Audit resume skills against a target job description and output a 10-skill relevance matrix with optional resume/cover-letter integration. | `skills/skills-matrix-pro/SKILL.md` | `01-model-agnostic-zips/skills-matrix-pro.zip`, `02-gemini-web/`, `03-claude-ai/`, `04-chatgpt-codex/`, `05-antigravity/` |

---

## 3. Isolated Chrome-Only Micro-Skills Catalog (24 Skills)

Kept separate from the 15 cross-platform upload packages (`[READY:CHROME-ONLY]`). Canonical copies live at `skills/chrome-gemini/catalog/<skill-name>/SKILL.md` and frontmatter-stripped `.txt` prompts live at `dist/uploads/06-chrome-gemini-txt/<skill-name>.txt`.

| # | Skill Name | Trigger Summary | Plain-Text Export |
| :-: | :--- | :--- | :--- |
| 1 | `action-items` | Extract tasks, owners, deadlines, and decisions from current webpage. | `dist/uploads/06-chrome-gemini-txt/action-items.txt` |
| 2 | `break-it-down` | Deconstruct dense webpage topics into progressive study steps. | `dist/uploads/06-chrome-gemini-txt/break-it-down.txt` |
| 3 | `buying-advice` | Balanced pros, cons, and buyer profile assessment on a product page. | `dist/uploads/06-chrome-gemini-txt/buying-advice.txt` |
| 4 | `check-job-fit` | Alignment score and skill gaps comparing webpage job ad to candidate profile. | `dist/uploads/06-chrome-gemini-txt/check-job-fit.txt` |
| 5 | `check-returns` | Extract return windows, conditions, and fees from a store return policy page. | `dist/uploads/06-chrome-gemini-txt/check-returns.txt` |
| 6 | `check-warranty` | Extract warranty coverage, exclusions, and claim steps from support pages. | `dist/uploads/06-chrome-gemini-txt/check-warranty.txt` |
| 7 | `compare-open-tabs` | Side-by-side comparison table across open product tabs. | `dist/uploads/06-chrome-gemini-txt/compare-open-tabs.txt` |
| 8 | `correct-grammar` | Refine grammar and spelling while preserving original author voice. | `dist/uploads/06-chrome-gemini-txt/correct-grammar.txt` |
| 9 | `create-an-outline` | Generate structured essay/report outline from current webpage. | `dist/uploads/06-chrome-gemini-txt/create-an-outline.txt` |
| 10 | `deep-research-prompt-builder` | Build rigorous, citation-mandated deep research prompts. | `dist/uploads/06-chrome-gemini-txt/deep-research-prompt-builder.txt` |
| 11 | `draft-a-professional-email` | Convert highlighted text or webpage into a structured professional email. | `dist/uploads/06-chrome-gemini-txt/draft-a-professional-email.txt` |
| 12 | `executive-summary` | Distill dense articles/reports into an action-oriented executive summary. | `dist/uploads/06-chrome-gemini-txt/executive-summary.txt` |
| 13 | `explain-slang-or-jargon` | Translate jargon/slang into plain and formal alternatives. | `dist/uploads/06-chrome-gemini-txt/explain-slang-or-jargon.txt` |
| 14 | `find-synonyms` | Generate tone-categorized synonyms (casual to academic) for highlighted terms. | `dist/uploads/06-chrome-gemini-txt/find-synonyms.txt` |
| 15 | `identify-specs` | Extract structured technical specs table and flag missing specs on product pages. | `dist/uploads/06-chrome-gemini-txt/identify-specs.txt` |
| 16 | `make-shopping-list` | Generate categorized grocery list from recipe ingredient measurements. | `dist/uploads/06-chrome-gemini-txt/make-shopping-list.txt` |
| 17 | `opposing-view` | Generate structured counter-arguments for the current webpage's thesis. | `dist/uploads/06-chrome-gemini-txt/opposing-view.txt` |
| 18 | `rewrite-with-a-friendly-tone` | Soften blunt or formal highlighted text into an empathetic tone. | `dist/uploads/06-chrome-gemini-txt/rewrite-with-a-friendly-tone.txt` |
| 19 | `shorten-text` | Condense lengthy highlighted text while preserving core intent. | `dist/uploads/06-chrome-gemini-txt/shorten-text.txt` |
| 20 | `study-guide` | Convert webpage into definitions, concept maps, and exam review aids. | `dist/uploads/06-chrome-gemini-txt/study-guide.txt` |
| 21 | `suggest-replies` | Generate brief, thorough, and diplomatic reply options for a page/message. | `dist/uploads/06-chrome-gemini-txt/suggest-replies.txt` |
| 22 | `summarise-as-table` | Convert unstructured lists/data points into a Markdown table. | `dist/uploads/06-chrome-gemini-txt/summarise-as-table.txt` |
| 23 | `summarise-as-text` | Extract core argument and bulleted takeaways from an article. | `dist/uploads/06-chrome-gemini-txt/summarise-as-text.txt` |
| 24 | `summarise-reviews` | Extract sentiment trends and trustworthiness indicators from customer reviews. | `dist/uploads/06-chrome-gemini-txt/summarise-reviews.txt` |

---

## 4. Rapid Deployment Sequencing (4-Stage Rollout)

1. **Stage 1 — Local Harnesses (Antigravity & Claude Code / Codex CLI): Instant (0 UI clicks)**
   - `.agents/skills/<skill-name>/SKILL.md` is already mirrored automatically by `scripts/build_skills.py`.
   - Run `/skills reload` in Antigravity or point Claude Code / Codex CLI to `skills/`.
2. **Stage 2 — Tier-1 Core Daily 5 (`dist/uploads/01-model-agnostic-zips/` + `02-gemini-web/` + `03-claude-ai/` + `04-chatgpt-codex/`):**
   - Upload in order: `match-my-writing-style.zip`, `au-product-research.zip`, `cross-platform-skill-sync.zip`, `portable-skills-library-export.zip`, `prompt-router.zip`.
   - Use `dist/uploads/02-gemini-web/` for **Gemini Web** (`Settings > Skills > Upload`), `03-claude-ai/` for **Claude.ai**, and `04-chatgpt-codex/` for **ChatGPT**.
3. **Stage 3 — Tier-2 Specialized Packs (Design & Career):**
   - **Design Pack (6):** `design-distiller.zip`, `document-design-distiller.zip`, `document-dna-distiller.zip`, `document-family-previewer.zip`, `gemini-document-template-design-web-preview.zip`, `the-material-3-expressive-architect.zip`. (Negative triggers prevent routing collisions.)
   - **Career Pack (4):** `ksc-response-bank-builder-utilizer.zip`, `experience-bullet-points-amplifier.zip`, `resume-summary-generator.zip`, `skills-matrix-pro.zip`.
4. **Stage 4 — Gemini in Chrome & Local LLMs:**
   - Update individual Chrome prompts from `dist/uploads/06-chrome-gemini-txt/` via `chrome://skills/browse` only as needed.
   - Point local LLM wrappers (Ollama / LM Studio) to `dist/index.json`.

---

## 5. Downloads Deduplication & Archive Audit Trail

All 14 raw items from `~/Downloads/` are archived non-destructively in `~/Downloads/archived-skill-imports-2026-11-29/`:
- **`canonical-imported/` (9):** `portable-skills-library.zip`, `au-product-research.zip`, `experience-bullet-points-amplifier.zip`, `resume-summary-generator.zip`, `skills-matrix-pro.zip`, `the-material-3-expressive-architect.zip`, `ksc-doc-champion.zip`, `ksc-response-bank-builder-utilizer.zip`, `chrome-skills-md.zip`.
- **`duplicate-superseded/` (5):** `au-product-research (1).zip`, `experience-bullet-points-amplifier (2).zip`, `match-my-writing-style.zip` (703 B stub superseded by 12.5 KB version), `portable_skills_library_export.md`, `cross_platform_skill_sync.md`.
