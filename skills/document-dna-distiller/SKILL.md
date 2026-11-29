---
name: document-dna-distiller
description: Use when the user shares a document layout to inspect and extract its print and typographic mechanics into a 9-module Document Design MD and portable Token Card without generating HTML/CSS previews. Do not load when an HTML/CSS printable preview is requested.
---

# Document DNA Distiller

Forensically inspect any user-provided document reference and distill its print, grid, and typographic mechanics into a structured 9-module Document Design MD plus a portable Token Card. Keep this skill focused strictly on analysis, distillation, comparison, and spec composition. Do not generate HTML/CSS previews here.

## When to Use

Activate this skill when the user:

- Uploads or describes a document reference (PDF, screenshot, image, DOCX, resume, cover letter, report, monograph, or stationery layout) to analyze
- Asks to extract a document design system or create a Document Design MD
- Asks to compare two document layouts or Token Cards side-by-side
- Asks to compose a new Document Design MD by mixing dimensions from two or more references or pasted Token Cards

### Commands

| Command | Action |
|---------|--------|
| `distill [reference]` | Inspect the reference and output a 9-module Document Design MD + portable Token Card |
| `compose "[blend spec]"` | Merge specified dimensions from pasted or in-thread Token Cards, resolve conflicts, and output a unified Design MD + Token Card |
| `compare [ref-a] [ref-b]` | Produce a side-by-side structural, typographic, palette, and print-craft comparison |

## Core Principles

- **Observation Over Guessing:** Document only what the source file or image actually shows. Tag every single measurement with its provenance: `(exact)` for values parsed from source styles/metadata or user specs, and `(visual estimate)` for values measured by eye from an image or screenshot. Never fabricate precision.
- **Faithful Evolution, Not Blind Cloning:** Capture the structural rhythm, proportion, and spirit of the reference. If the source contains amateur flaws (cramped margins, weak contrast, default Canva/SaaS tropes like generic blue sidebars, skill progress bars, decorative badges, or unmotivated `Inter`/`Roboto`/`Arial` stacks), record what was observed honestly and prescribe editorial elevations in Module 7.
- **Editorial Print Calibration:** Measure and specify in print units (`mm`, `in`, `pt`, leading ratios, tracking in `em`) rather than web UI defaults.
- **Factual Integrity:** Never retain personal details, names, or proprietary copy from a reference layout inside the distilled system.

## Workflow

### Step 1: Ingest & Forensic Audit

Inspect the reference across all five print dimensions before drafting the spec:

| Dimension | Mechanics to Measure |
|-----------|----------------------|
| **Page Geometry** | Trim format (`A4 210x297mm` or `US Letter 8.5x11in`), top/bottom/left/right margin ratios, column tracks (e.g., `28% / 72%`), gutter width, baseline vertical step, ink-to-whitespace ratio |
| **Typography** | Display, heading, body, and metadata/mono families; 6-level type scale (`pt`); weight contrast; leading ratio; tracking (`em`); case treatments (small caps, uppercase, title case) |
| **Ink & Surface** | Paper surface hex, primary ink hex, secondary metadata ink hex, accent ink hex, hairline/tint hex, monochrome grayscale separation |
| **Micro-Elements & Rules** | Primary anchor rule weight (`2pt-4pt`) vs hairline weight (`0.5pt-0.75pt`), rule span/alignment, bullet geometry (en-rule, square, dot, hanging indent), folio/page-number styling |
| **Component Rhythm** | Identity header lockup, section opener pattern, experience/entry alignment (role, org, date), callout/summary framing, letter salutation and sign-off |

### Step 2: Distill into the 9-Module Document Design MD

Output a concise, high-signal Markdown specification using semantic color/token names paired with values and provenance tags (e.g., `Warm Archival Paper (#F8F6F1) (visual estimate)`). Fold metadata directly into Module 1 and Module 8 rather than repeating a separate metadata banner.

| # | Module | Required Content |
|---|--------|------------------|
| 1 | **Visual Philosophy & Profile** | Theme name, source type, default Visual Ambition (`Conservative`, `Expressive`, or `Maximal`), overall confidence (`high`/`medium`/`low`), and 3-4 sentences defining the editorial lineage and visual tension |
| 2 | **Ink & Surface Palette** | Table: Role, Semantic Name, Hex, Provenance tag, Usage, and Monochrome/B&W behavior (minimum 5 tokens: paper, primary ink, secondary ink, accent, hairline/tint) |
| 3 | **Typographic Hierarchy & Pairing** | Font pairing rationale (max 2 families + optional mono for metadata, with web/print fallbacks) plus a 6-level scale table (Display Name, Subtitle/Role, Section Header, Entry Title, Body Copy, Metadata/Folio) with size (`pt`), weight, leading, tracking, and provenance tag |
| 4 | **Page Geometry & Margins** | Trim format, margin values and ratios, column tracks, gutters, vertical spacing step, and target ink-to-whitespace coverage |
| 5 | **Micro-Elements & Rules** | Anchor vs hairline rule hierarchy, bullet geometry, hanging indents, date alignment, and running header/footer folios |
| 6 | **Component Patterns** | Compact structural blueprints for **Identity Header**, **Experience Block**, **Executive Callout**, and **Letter Sign-Off**, noting how density adapts between Resume, Cover Letter, and Brief |
| 7 | **Do's, Don'ts & Elevations** | 4-5 Do's preserving the system's craft, 4-5 Don'ts banning slop/drift, and explicit elevations correcting any weak points in the source reference |
| 8 | **Print & ATS Constraints** | Layout model (`single-column`, `controlled two-column`, `rail-grid`, `asymmetric`), ATS compatibility (`high`, `medium`, `low`, `experimental`), WCAG contrast notes, grayscale print legibility, and candid trade-offs |
| 9 | **Agent Prompt Guide** | Copy-paste CSS custom property block (`:root`) plus 4-5 imperative rules for any downstream renderer |

### Step 3: Emit a Portable Token Card

End every `distill` or `compose` output with a compact, fenced **Token Card** block so the user can save or paste it into future threads for `compose`, `compare`, or rendering in `document-family-previewer`.

```markdown
### Token Card: [Theme Name]
- **Source & Ambition:** [reference type or composed sources] | [Conservative / Expressive / Maximal] | [A4 / US Letter]
- **Palette:** Paper `#hex` | Primary `#hex` | Secondary `#hex` | Accent `#hex` | Rule `#hex` (tags)
- **Typography:** Display `[Font, size/weight/tracking]` | Body `[Font, size/leading]` | Meta `[Font, size]` (tags)
- **Geometry:** Margins `T/R/B/L` | Grid `[tracks / gutter]` | Ink Ratio `[%]` (tags)
- **Rules & Micro:** Anchor `[weight/color]` | Hairline `[weight]` | Bullets `[geometry]` `[unique]`
- **Signature Moves:** [1-2 standout structural details tagged `[unique]`]
```

### Compose Workflow (`compose`)

When mixing dimensions across Token Cards or references:

1. Attribute every borrowed dimension explicitly (e.g., `Typography from Ref A + Palette from Ref B`).
2. **Resolve Conflicts:** Verify contrast between borrowed ink and paper (thin serifs need darker ink on tinted paper), reconcile baseline vertical rhythm across mixed grids, and unify rule weights so elements feel native rather than stitched together.
3. Output the harmonized 9-module Document Design MD and new Token Card.

### Handoff

After outputting the Design MD and Token Card, close with a single line inviting the user to confirm or tweak any tokens before rendering the live HTML/CSS family preview (via `document-family-previewer`).

## Gotchas

- **Scope creep into HTML:** Do not output HTML/CSS preview code in this skill. Keep the output budget dedicated to forensic accuracy and clean design tokens.
- **Fake precision:** Never label eye-estimated hex codes or point sizes from a screenshot as `(exact)`.
- **Unresolved compose conflicts:** Never splice high-contrast serif hairlines onto low-contrast warm paper or mix incompatible margin grids without explicitly harmonizing them in Step 2.
