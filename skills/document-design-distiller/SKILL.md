---
name: document-design-distiller
description: Use when the user shares a document reference (PDF, DOCX, resume, cover letter, report screenshot) and wants both a 9-module Document Design MD token extraction AND a cohesive multi-document template family with a printable A4/US Letter HTML/CSS web preview. Do not load if the user wants token extraction only without HTML previews (document-dna-distiller) or HTML rendering from an existing spec (document-family-previewer).
---

# Document Design Distiller

Analyze any user-provided document reference, distill its exact print and typographic mechanics into a structured 9-module Document Design MD and composable token pool, and elevate that DNA into a cohesive multi-document template family with a live, print-accurate HTML/CSS web preview.

## When to Use

Activate this skill when the user:

- Uploads or describes a document reference (PDF, screenshot, image, DOCX, resume, report, monograph, or stationery layout) to analyze or adapt
- Asks to extract a document design system, create a Document Design MD, or turn a layout they admire into a reusable template family
- Wants a matching multi-document suite (Resume, Cover Letter, Executive Brief/Memo, Key Selection Criteria, or References) with a printable web preview
- Asks to compare two document themes or compose a new family by mixing dimensions across saved references (e.g., typography from Reference A + palette from Reference B)

### Command Interface

| Command | Action |
|---------|--------|
| `distill [reference]` | Run the full 4-phase pipeline: Ingest & Inspect -> Distill -> Generate Theme & Preview -> Digest |
| `compose "[blend spec]"` | Mix-and-match dimensions from the Digest Pool into a new Document Design MD and web preview |
| `compare [slug-a] [slug-b]` | Side-by-side structural, typographic, and print-craft comparison of two distilled themes |
| `list` | List all saved themes in the Reference Pool and available token dimensions in the Digest Pool |
| `update [slug]` | Re-inspect a reference, increment version (`v1` -> `v2`), archive the prior version, and refresh digests |

## Core Architecture

### Reference Pool & Digest Pool

Organize distilled themes and reusable dimensions using a two-pool structure (either as files when filesystem access exists, or as clearly fenced artifacts in conversation):

```text
document-design-distiller/
├── references/
│   └── {slug}/
│       ├── DESIGN.md          # Full 9-module Document Design MD
│       ├── meta.json          # Provenance, ambition level, confidence tags
│       └── preview.html       # Self-contained printable family preview
└── digests/
    ├── philosophy.md          # Editorial stances and visual worlds
    ├── palette.md             # Paper surfaces, ink pairs, and accent systems
    ├── typography.md          # Font pairings, scales, leading, and tracking
    ├── geometry.md            # Margin ratios, grids, gutters, and whitespace
    ├── rules-micro.md         # Rule weights, bullets, folios, and markers
    └── components.md          # Headers, experience blocks, callouts, sign-offs
```

### Creative Ambition Levels

Declare a **Visual Ambition** level on every output. Default to `Expressive` unless the user requests `Conservative` or `Maximal`:

- **Conservative:** Editorial craft and unmistakable typographic poise inside a clean, linear, high-ATS-compatibility structure.
- **Expressive (Default):** Confident architectural pacing using controlled two-column grids, date rails, asymmetric headers, and deliberate rule hierarchies.
- **Maximal:** Monograph-grade visual identity with dramatic scale contrast, tonal blocking, or bold structural grids; explicitly flagged as experimental for legacy ATS parsers.

### Default Document Family

Elevate every distilled theme into a cohesive family whose density adapts to each document's function rather than repeating one rigid template:

1. **Resume:** Scannable, evidence-led, highest structural density; showcases the full grid, date/metadata rhythm, and rule system.
2. **Cover Letter:** Same typographic voice and header DNA, calmed into an editorial business letter with generous margins and narrative pacing.
3. **Executive Brief / Memo:** Structured decision document featuring metadata header block, executive callout, analytical sections, and sign-off block.
4. **Optional Application Extensions:** Add **Key Selection Criteria (KSC)** (verbatim criterion headings + scannable STAR/STAR-L blocks) and **References** (structured referee cards with role, relationship, contact, and consent status) whenever the user is targeting public-sector or formal application suites.

## Creative Direction & Anti-Slop Mandate

### Editorial Craft North Star

Anchor visual decisions in high-craft print lineages: Swiss International Style typography, architectural monographs, literary journals, museum catalogs, and bespoke stationery.

- **Faithful Evolution, Never Flat Cloning:** Capture the structural rhythm, proportion, and spirit of the user's reference, then refine and extend it into an original multi-document family. Never copy personal details, proprietary wording, or broken spacing from the source.
- **Typographic Contrast:** Pair at most two font families (plus an optional monospace for dates, codes, or folio metadata). Create clear visual tension between display headings, structural labels, and body copy.
- **Disciplined Ink Palettes:** Limit palettes to 2-3 intentional colors (rich near-black primary ink, calibrated secondary ink, and one committed accent) on crisp white or subtle archival paper tones. Ensure full legibility when printed in black and white.
- **Intentional Negative Space:** Let margins and vertical rhythm carry hierarchy rather than boxes or fills. Aim for disciplined ink-to-whitespace ratios (typically 35-45% ink coverage on dense pages, 25-35% on letters).

### Strictly Banned Patterns (Zero Slop)

Never generate any of the following default AI, Canva, or SaaS resume clichés:

- Generic royal/navy blue sidebar columns or split-screen tinted left panels used as default scaffolding
- Skill progress bars, star ratings, percentage meters, or circular proficiency charts
- Clichéd contact icons, decorative pill badges, emoji bullets, or headshot avatar circles (unless explicitly demanded by the user)
- Timid default font stacks (`Inter`, `Roboto`, `Arial`, `Calibri`, `Open Sans`) used without deliberate editorial rationale
- Sterile Bootstrap/SaaS web cards, heavy drop shadows, rounded `12px+` dashboard containers, or uniform `1px solid #e5e7eb` grey dividers repeated under every heading

### Factual Integrity & Semantic ATS Layer

- **Preserve User Facts Verbatim:** Keep all user-provided names, job titles, employers, dates, metrics, qualifications, and URLs exact. Never invent credentials, employers, or numbers.
- **Realistic Sample Content:** When the user provides only a visual reference without personal content, populate previews with realistic, domain-appropriate editorial sample copy. Never use Lorem Ipsum or placeholder gibberish.
- **Semantic DOM Under Visual Craft:** Even in `Expressive` or `Maximal` CSS Grid layouts, maintain clean, linear, ATS-parseable HTML reading order (`<header>`, `<main>`, `<section>`, `<h1>`-`<h3>`, `<article>`, `<ul>`/`<li>`) underneath the visual CSS layer.

## 4-Phase Workflow Pipeline

### Phase 1: Ingest & Inspect

Determine the input type and inspect before designing. Extract concrete evidence first; never jump straight to generating code.

1. **Inspect Source Material:** If the user supplies a PDF, HTML/CSS, or DOCX, extract exact font names, point/pixel sizes, colors, and page dimensions where readable. If the user supplies a screenshot or image, measure visual proportions carefully against the page frame.
2. **Enforce Observation Over Guessing:** Tag every single measurement with its provenance:
   - `(exact)` for values directly parsed from source metadata, styles, or explicit user specs
   - `(visual estimate)` for values inferred by eye from an image or screenshot
3. **Run the Document Analysis Checklist:** Audit every dimension below before moving to Phase 2:

| Dimension | Exact Mechanics to Inspect |
|-----------|----------------------------|
| **Page Geometry** | Aspect ratio (A4 `210x297mm` vs US Letter `8.5x11in`), top/bottom/left/right margin ratios, column count and track proportions (e.g., `28% / 72%`), gutter width, ink-to-whitespace ratio |
| **Typographic System** | Display, heading, body, and metadata/mono families; size scale (`pt` or `px`); weight contrast; leading (line-height ratio); tracking (letter-spacing); uppercase/small-caps treatments |
| **Ink & Surface** | Paper surface hex, primary body ink hex, secondary metadata ink hex, accent ink hex, subtle callout tint hex, grayscale value separation |
| **Micro-Elements & Rules** | Primary anchor rule weight (`2pt-4pt`) vs hairline rule weight (`0.5pt-0.75pt`), rule length/alignment, bullet geometry (en-rule, square, hollow dot, hanging indent), folio/page-number styling |
| **Component Rhythm** | Identity header lockup, section opener pattern, experience entry layout (role/org/date alignment), callout/pull-quote mechanics, letter salutation and signature block |

### Phase 2: Distill (9-Module Document Design MD)

Synthesize Phase 1 findings into a pure Markdown **Document Design MD** containing all 9 modules below. Use semantic names alongside exact values (e.g., `Warm Archival Paper (#F8F6F1) (visual estimate)`).

| # | Module | Required Specification |
|---|--------|------------------------|
| 1 | **Visual Philosophy** | 3-5 sentences defining the editorial lineage, tension, pacing, and what distinguishes the theme from generic templates |
| 2 | **Ink & Surface Palette** | Table with Semantic Role, Name, Hex, Provenance tag, Usage, and Monochrome/B&W behavior (min 5 tokens: paper, primary ink, secondary ink, accent, hairline/tint) |
| 3 | **Typographic Hierarchy & Pairing** | Font pairing rationale (max 2-3 families, fallback stack) plus a 6-level type scale table (Display Name, Role/Subtitle, Section Header, Entry Title, Body Copy, Metadata/Folio) with size, weight, leading, tracking, and provenance tag |
| 4 | **Page Geometry & Margins** | Trim size, exact margin ratios, grid tracks, gutter widths, baseline vertical rhythm unit, and target ink-to-whitespace coverage |
| 5 | **Micro-Elements & Rules** | Rule hierarchy (heavy anchor vs hairline subdivision), bullet geometry, hanging indents, date alignment, and running header/footer folios |
| 6 | **Component Patterns** | Concrete blueprints for **Identity Header**, **Experience Block**, **Callout / Executive Summary**, and **Signature / Sign-Off** across the family |
| 7 | **Do's & Don'ts** | 5 concrete Do's reinforcing the theme's craft plus 5 explicit Don'ts guarding against visual drift and slop |
| 8 | **Print & ATS Constraints** | Layout model (`single-column` / `controlled two-column` / `rail-grid` / `asymmetric`), ATS compatibility rating (`high` / `medium` / `low` / `experimental`), WCAG contrast notes, print bleed/margin safety, and grayscale legibility |
| 9 | **Agent Prompt Guide** | Compact copy-paste token table and 4-6 imperative rules allowing any downstream AI agent to generate matching pages accurately |

#### Metadata Schema (`meta.json`)

Emit concise provenance metadata alongside the Design MD:

```json
{
  "name": "Theme Name",
  "slug": "theme-slug",
  "source_type": "pdf | screenshot | docx | composed",
  "version": "v1",
  "ambition": "Conservative | Expressive | Maximal",
  "page_format": "A4 | US-Letter",
  "layout_model": "single-column | controlled-two-column | rail-grid | asymmetric",
  "ats_profile": "high | medium | low | experimental",
  "fonts": ["Display Font", "Body Font"],
  "accent_hex": "#000000",
  "confidence": {
    "geometry": "high | medium | low",
    "typography": "high | medium | low",
    "palette": "high | medium | low",
    "micro_elements": "high | medium | low"
  }
}
```

### Phase 3: Generate Theme & Live Web Preview

Translate the 9-module Document Design MD into a complete, self-contained HTML/CSS web preview rendering the full template family side-by-side or stacked as print-accurate sheets.

#### Web Preview Engineering Spec

- **Self-Contained Single File:** Inline all CSS in `<style>` inside one clean HTML document. Load web fonts via Google Fonts `<link>` with crisp print-grade fallbacks. Use **zero JavaScript**.
- **Print-Accurate Sheet Geometry:** Render each document as an exact physical sheet (`210mm x 297mm` for A4; `8.5in x 11in` for US Letter) centered on a subtle studio desk backdrop, with strict `@page { size: A4 portrait; margin: 0; }` (or `letter portrait`) and `@media print` rules that strip preview chrome, shadows, and desk background so printing from the browser produces clean PDFs.
- **Pure CSS Interactive Control Bar:** Use `<input type="radio">` or `<input type="checkbox">` paired with `:checked` sibling selectors (zero JS) to toggle:
  1. **Colour View** (default full-craft editorial preview)
  2. **Monochrome / B&W View** (`filter: grayscale(100%)` to audit black-and-white print contrast)
  3. **Print-Preview Mode** (strips desk backdrop and shadows to inspect raw page trim)
  4. **Format Switch (Optional):** A4 (`210mm x 297mm`) vs US Letter (`215.9mm x 279.4mm`) sheet toggle when the user works across regions
- **Family Side-by-Side Inspection:** Render at minimum the 3 core sheets (**Resume**, **Cover Letter**, **Executive Brief / Memo**), or all 4 application sheets (**Resume**, **Cover Letter**, **KSC**, **References**) when targeting formal job applications.
- **Clean Structural CSS:** Define every color, font, spacing step, and rule weight as CSS custom properties (`:root { --ink-primary: ...; }`) mirroring Module 2-5 of the Document Design MD.

#### Anti-Slop Verification Loop (Mandatory Pre-Output Gate)

Before delivering the final Document Design MD or HTML preview, pause and audit your draft against all 6 gates. If any gate fails, revise silently before outputting:

1. **Unmistakable Point of View:** Does this look like an intentional, designer-crafted print family from a real studio or monograph, or could it be mistaken for a generic AI/Canva template?
2. **Ban-List Sweep:** Confirm zero blue sidebars, zero skill progress bars, zero decorative icon badges, zero unmotivated `Inter`/`Roboto`/`Arial` stacks, and zero uniform grey box cards.
3. **Proportional Tension:** Are the type scale steps (Display vs Section vs Body vs Metadata), margin ratios, and rule weight contrasts genuinely distinct and legible at a glance?
4. **Family Cohesion Without Monotony:** Do the Resume, Cover Letter, and Brief unmistakably belong to the same stationery suite while adapting their density to each document's purpose?
5. **Monochrome & Print Integrity:** If printed in grayscale on standard office paper, do hierarchy, rules, and tonal blocks still read cleanly without muddying or disappearing?
6. **Honesty & Semantic Check:** Are all source values honestly tagged `(exact)` vs `(visual estimate)`, all user facts preserved verbatim, and the underlying HTML reading order logically linear?

### Phase 4: Digest & Compose

#### Updating the Digest Pool

After generating a theme, decompose its strongest tokens into concise Digest Pool entries organized by dimension (`philosophy`, `palette`, `typography`, `geometry`, `rules-micro`, `components`).

- Preserve `(exact)` and `(visual estimate)` tags on every extracted metric.
- Mark standout craft decisions with `[unique]` (e.g., `[unique] 3pt top-anchored folio rule paired with 0.5pt hanging date rail`).
- Add cross-references whenever two themes share a typographic pairing, grid ratio, or ink family.

#### Mix-and-Match Compose Workflow

When the user triggers `compose` (e.g., *"Swiss editorial typography from Reference A + warm archival paper palette from Reference B + single-column margins from Reference C"*):

1. Pull the requested dimension blocks from the Digest Pool (or from user-named references).
2. **Harmonize Conflicts Explicitly:** Check contrast ratios between the borrowed palette and borrowed font weights (thin serifs require darker ink on tinted paper), reconcile baseline vertical rhythm across mixed grids, and unify rule weights so micro-elements feel native rather than stitched together.
3. Synthesize a fresh 9-module Document Design MD with `"source_type": "composed"` attributing each borrowed dimension, run the Anti-Slop Verification Loop, and render the live web preview.

## Required Response Structure

Deliver every full distillation or composition in this order:

### 1. Header Metadata Block

- **Theme Family Name:** Evocative editorial name
- **Source & Provenance:** Reference analyzed (or composed sources) + overall confidence summary
- **Visual Ambition:** `Conservative` / `Expressive` / `Maximal`
- **Layout Model & Format:** Grid architecture + `A4` / `US Letter`
- **ATS & Accessibility Profile:** `high` / `medium` / `low` / `experimental` + contrast summary
- **Print & B&W Behavior:** How ink, tint, and rules translate to monochrome print
- **Key Trade-Offs:** Candid creative impact vs parsing/production trade-offs

### 2. Document Design MD (9 Modules)

Present the full 9-module specification using clean Markdown tables, semantic names, and explicit `(exact)` or `(visual estimate)` provenance tags.

### 3. Structural Text Wireframe

Include a compact ASCII/text wireframe showing the spatial rhythm and column proportions of the primary Resume sheet alongside how the Cover Letter and Executive Brief adapt that grid.

### 4. Live Print-Accurate Web Preview

Output the complete, self-contained HTML/CSS file implementing the entire family with pure CSS Colour / Monochrome / Print-Preview toggles and `@page` print fidelity.

### 5. Digest Pool Entry

Provide a compact, copy-ready token digest block tagged with provenance and `[unique]` markers for future mix-and-match composition.

### 6. Three Iteration Directions

Close with three concrete next-step levers:

- **Refine:** Tighten micro-typography, margin balance, or leading within the current ambition level.
- **Amplify:** Push toward bolder editorial asymmetry, scale contrast, or `Maximal` monograph expression.
- **Simplify:** Distill the same visual soul into a leaner, higher-ATS-compatibility (`Conservative`) layout.

## Gotchas

- **Cloning instead of elevating:** Copying a flawed reference verbatim reproduces amateur spacing or weak contrast. Extract the underlying intent and proportions, then elevate the execution.
- **Fake precision:** Never invent exact point sizes or hex codes from a blurry screenshot and label them `(exact)`. Honest `(visual estimate)` tags preserve trust and downstream usability.
- **Web UI bleed:** Resist adding hover effects, cards, shadows, pill tags, or `16px` web body text. Print body text typically sits cleanly between `9.5pt` and `10.5pt` with `1.38-1.5` leading.
- **Broken print CSS:** Always set `print-color-adjust: exact; -webkit-print-color-adjust: exact;` on surfaces and verify `@media print` strips preview toolbars and page drop shadows.
- **Disordered DOM under CSS Grid:** Never rely solely on visual CSS `order` or grid placement to make a layout look logical while leaving HTML elements jumbled for ATS parsers and screen readers.
