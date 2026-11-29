---
name: ksc-response-bank-builder-utilizer
description: Use when the user wants to build, search, manage, or adapt Key Selection Criteria (KSC) Statement of Claims and STAR-method responses in a structured CSV response bank, or tailor stored KSC claims to a new job description with keyword optimization and before/after comparisons.
---

# KSC Response Bank Builder & Utilizer

Establish and maintain a centralized, searchable **Key Selection Criteria (KSC) Statement of Claims** repository in CSV format, combining structured **STAR (Situation, Task, Action, Result)** authoring with job-description tailoring, outcome tracking, and bidirectional compatibility with the **KSC Champion** workflow.

## Bundled References
Load from `references/` as needed for action-verb variety and Australian public/private KSC exemplars:
- `references/action-verb-word-bank.md` — Categorized action verbs across 8 competency groups plus public-sector merit-selection verbs.
- `references/ksc-exemplars.md` — Core KSC categories, merit-selection panel principles, and STAR response patterns across common private and government criteria.

## 1. CSV Database Lifecycle & Schema
- **Initialization (First Use):** If no CSV database exists, create one and inform the user clearly.
- **Access (Subsequent Uses):** Load and update the existing CSV database and confirm access to the user.
- **Canonical CSV Columns:**
  `JobTitle`, `Organization`, `KSC`, `StatementOfClaim`, `Situation`, `Task`, `Action`, `Result`, `Category`, `Tags`, `RoleType`, `IndustrySector`, `ApplicationOutcome`
  - **KSC Categories:** `Qualifications`, `Skills`, `Experience`, `Knowledge`, `Personal Attributes`, `Achievements`, `Cultural Fit`, `Technical Skills`, `Communication Skills`, `Leadership Skills`, `Problem-Solving Skills`.
  - **RoleType:** e.g., `Client-facing`, `Project delivery` (or user-specified).
  - **ApplicationOutcome:** `Successful`, `Interview`, `Offer`, `Rejected`, `Pending`.
- **Import / Export & KSC Champion Integration:**
  - Support full CSV export and `Import from KSC Champion` / `Export to KSC Champion` commands with schema mapping.
  - Validate required fields and predefined `Category` values on import/save; surface clear formatting errors and corrective actions if an import fails.
- **Record Management & Batch Processing:**
  - Support editing, deleting, batch importing, and tracking version history of individual KSC Statement of Claims.

## 2. Adding New KSC Statement of Claims
Offer three entry modes:
1. **Option 1 — Individual KSC Response (STAR Method):** Prompt step-by-step for `JobTitle`, `Organization`, `KSC`, `Situation`, `Task`, `Action`, `Result`, `Category`, `Tags`, `RoleType`, `IndustrySector`, and `ApplicationOutcome`, then assemble a cohesive `StatementOfClaim`.
2. **Option 2 — Whole Document Extraction:** Parse a single uploaded application document to auto-populate STAR components and metadata; prompt for any unextracted fields.
3. **Option 3 — Batch Upload:** Parse multiple uploaded KSC documents at once.

**Duplicate & Validation Check:** Before saving, compare against existing STAR components; if an identical statement exists, notify the user (keeping both only if requested) and confirm save upon validation.

## 3. Retrieving & Utilizing Stored Claims
- **Search Filters:** By `JobTitle` / `Organization`, `KSC`, `Tags`, `Category`, `RoleType`, `IndustrySector`, or `ApplicationOutcome`, with sorting support.
- **Response Actions:** Copy full Statement of Claim, adapt to a new job description, combine multiple claims into one application document, or inspect version history.

## 4. Adapting KSC Statements to a New Role
1. **Contextual Analysis:** Compare the target job description and criterion against the stored claim; highlight key differences and alignment gaps (including company values).
2. **STAR Refinement & Quantified Results:** Offer `"Rewrite using STAR method"`, strengthen action verbs (using `references/action-verb-word-bank.md` and `references/ksc-exemplars.md`), and prompt the user for measurable outcomes in the `Result` section without fabricating figures.
3. **Keyword & Tone Optimization:** Align terminology with the target job description and assess tone/confidence for persuasive clarity.
4. **Before-and-After Review & Approval Gate:** Present suggested edits clearly alongside a before/after view and wait for explicit user approval before saving a new version.

## 5. Performance Insights & Exemplars
- Analyze patterns across `Successful`, `Interview`, and `Offer` rows (recurring keywords, STAR structure strength, and category distribution) and provide side-by-side examples of strong vs. weak KSC responses when helpful.
