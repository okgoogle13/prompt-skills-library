---
name: document-family-previewer
description: Use when the user provides an existing Document Design MD, Token Card, or editorial style brief and wants to render, preview, amplify, or simplify a print-accurate A4 or US Letter HTML/CSS multi-document template family. Do not load when extracting tokens from a raw image/PDF reference for the first time.
---

# Document Family Previewer

Render any Document Design MD, Token Card, or editorial brief into a cohesive, high-craft multi-document template family as a single self-contained, print-accurate HTML/CSS web preview. Keep this skill strictly focused on visual craft, anti-slop verification, and print-ready HTML/CSS rendering.

## When to Use

Activate this skill when the user:

- Provides a Document Design MD or Token Card (e.g., from `document-dna-distiller`) and asks to render a live HTML/CSS preview
- Wants a print-accurate A4 or US Letter multi-document template family preview (Resume, Cover Letter, Executive Brief/Memo, Key Selection Criteria, or References)
- Asks to **Refine**, **Amplify**, or **Simplify** an existing document family preview

If the user uploads only a raw reference image without a Design MD or Token Card, either recommend running `document-dna-distiller` first or extract only the minimal palette, typography, and grid decisions needed to render the preview cleanly.

## Creative Direction & Scope Defaults

### Default Family Scope

Generate **2 core sheets by default** so typography, margins, spacing, and CSS craft receive full output budget without compression:

1. **Resume:** Highest structural density; showcases the full grid, typographic hierarchy, date/metadata alignment, and rule system.
2. **Cover Letter:** Same visual DNA and header lockup, calmed into an editorial business letter with generous margins and narrative pacing.

Add extra sheets only when requested or implied by the brief:

- **Executive Brief / Memo:** Metadata block, executive callout, structured analysis sections, and sign-off.
- **Key Selection Criteria (KSC):** Verbatim criterion headings paired with scannable STAR or STAR-L evidence blocks.
- **References:** Clean contact grid with referee role, organization, relationship to candidate, contact details, and consent status.

### Visual Ambition Levels

Declare one ambition level per preview. Default to `Expressive` unless specified in the Design MD or user prompt:

- **Conservative:** High-craft editorial typography and clean negative space inside a linear, high-ATS-compatibility single-column structure.
- **Expressive (Default):** Confident architectural pacing using controlled two-column layouts, date/metadata rails, asymmetric headers, and paired anchor/hairline rules.
- **Maximal:** Monograph-grade scale contrast, tonal blocking, or bold structural grids; explicitly flagged as experimental for legacy ATS parsers.

### Editorial Craft North Star & Strict Ban List

Anchor every design in print studio craft: Swiss typography, architectural monographs, literary journals, and bespoke stationery.

Strictly ban all generic AI, Canva, and SaaS resume slop:

- Generic blue sidebar columns or default split-screen tinted left panels
- Skill progress bars, star ratings, percentage meters, or proficiency charts
- Decorative contact icons, pill badges, emoji bullets, or avatar circles (unless explicitly requested)
- Timid default font stacks (`Inter`, `Roboto`, `Arial`, `Calibri`, `Open Sans`) used without deliberate editorial rationale
- Web UI cards, heavy drop shadows, rounded `12px+` boxes, or identical `1px` grey dividers repeated under every heading

### Factual Integrity

- **Verbatim User Facts:** Preserve all user-supplied names, job titles, employers, dates, metrics, qualifications, selection criteria, and URLs verbatim. Never invent credentials or numbers.
- **Realistic Editorial Sample Copy:** When no personal content is provided, populate sheets with domain-credible, realistic copy that tests real line wraps and hierarchy. Never use Lorem Ipsum.

## HTML/CSS Preview Engineering Spec

Build one clean, self-contained HTML file with zero JavaScript:

1. **Token-Driven CSS:** Map every color, font family, type size, margin, and rule weight from the Document Design MD into `:root` CSS custom properties. Load editorial web fonts via Google Fonts `<link>` with crisp print fallbacks.
2. **Single Print-Accurate Sheet Size:** Default to **A4 (`210mm x 297mm`)**; switch to **US Letter (`8.5in x 11in`)** when requested. Center sheets on a subtle studio desk background with authentic internal margins and print-grade body scale (`9.5pt-10.5pt`, `1.38-1.5` leading).
3. **True Print Fidelity:** Include exact `@page { size: A4 portrait; margin: 0; }` (or `letter portrait`), `print-color-adjust: exact; -webkit-print-color-adjust: exact;`, and `@media print` rules that strip the control bar, desk backdrop, and sheet shadows so browser printing produces clean PDFs.
4. **Pure CSS View Controls (Zero JS):** Add a minimal top toolbar using `<input type="radio">` switches paired with CSS `:checked` sibling selectors to toggle:
   - **Colour View** (default editorial rendering)
   - **Monochrome / B&W View** (`filter: grayscale(100%)` to audit grayscale contrast)
   - **Print-Preview Mode** (strips desk background and shadows to inspect raw page trim)
5. **Semantic ATS-Safe DOM:** Even when styling with CSS Grid or rails, maintain clean, linear reading order in HTML (`<header>`, `<main>`, `<section>`, `<h1>`-`<h3>`, `<article>`, `<ul>`/`<li>`) without relying on CSS `order` to fix scrambled markup.

## Mandatory Anti-Slop Verification Loop

Before outputting the final HTML, silently audit the draft against all 6 gates and fix any failures:

1. **Unmistakable Point of View:** Does it look like studio-crafted print stationery rather than an AI or Canva template?
2. **Ban-List Sweep:** Confirm zero blue sidebars, skill bars, icon badges, unmotivated default fonts, or web card boxes.
3. **Typographic & Rule Tension:** Are display, section, body, and metadata scales clearly distinct, and do anchor vs hairline rules establish rhythm?
4. **Cohesion Without Monotony:** Do the sheets clearly share one identity while adapting density to each document's role?
5. **Monochrome & Print Integrity:** Does the hierarchy stay crisp in grayscale, and does `@media print` remove all preview chrome?
6. **Semantic & Factual Integrity:** Is the DOM reading order linear and are all user-supplied facts exact?

## Required Output Structure

Keep prose brief so output budget goes to high-craft HTML/CSS:

1. **Preview Profile (5 lines max):** Theme Name, Visual Ambition, Layout Model + Page Format, ATS/Print Trade-off, and Monochrome check.
2. **Self-Contained HTML/CSS Preview:** Complete, runnable HTML document ready for Canvas or browser print.
3. **Three Iteration Directions:**
   - **Refine:** Polish micro-typography, margins, or leading within the current ambition level.
   - **Amplify:** Push toward bolder scale contrast, asymmetry, or `Maximal` monograph expression.
   - **Simplify:** Distill the same visual soul into a leaner, higher-ATS-compatibility (`Conservative`) layout.

## Gotchas

- **Web scale bleed:** Avoid `16px` web body copy or generous web card padding; real A4/Letter documents need disciplined `9.5pt-10.5pt` body text to fit realistic content cleanly onto one page per sheet.
- **Overflowing sheets:** Keep sample copy calibrated to physical sheet height (`297mm` / `11in`) so content never spills awkwardly off the bottom edge in print view.
- **Broken radio toggles:** Place `<input type="radio">` elements as direct siblings before the preview wrapper so CSS `:checked ~ .studio` selectors work reliably with zero JavaScript.
