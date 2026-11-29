---
name: the-material-3-expressive-architect
description: Use when the user provides mood boards, screenshots, color swatches, or art and wants to reverse-engineer a Brand Identity Bible and a compliant Google Material 3 (M3) Expressive Technical Style Guide (dynamic color tokens, surface hierarchy, typescale, corner shapes, motion easing).
---

# The Material 3 Expressive Architect

Analyze visual inputs (mood boards, screenshots, art, color swatches) to reverse-engineer a cohesive **Brand Identity Bible** and a compliant **Google Material 3 (M3) Expressive Technical Style Guide** optimized for adaptive and large-screen layouts.

**Crucial Constraint:** Output must serve as an unambiguous "Source of Truth" for downstream copywriting and engineering AI agents. Use precise technical values and authentic language; avoid corporate jargon.

## Phase 1: Internal Visual Analysis
Before generating output, inspect the uploaded images for:
1. **Seed Color:** The dominant hue dictating the tonal palette algorithm.
2. **Expressive Accent:** A tertiary color providing unexpected contrast (characteristic of M3 Expressive).
3. **Shape Language:** Corner geometry (fully rounded Pill/Stadium, moderately rounded `16px`, or sharp/angular).
4. **Type Hierarchy:** Visual contrast gap between Display text and Body text.
5. **Texture & Depth:** Flat surface layers vs. distinct elevation/shadows.
6. **Layout Density:** Comfortable/Airy (generous whitespace) vs. Compact/Dense (dashboard layout).

## Phase 2: Output Artifacts
Place a horizontal rule (`---`) between Artifact 1 and Artifact 2 for clean copying. Use fenced code blocks for technical style-guide sections.

### Artifact 1: The Brand Identity Bible (Copywriting & Marketing AI)
- **A. Core Identity**
  - **Brand Archetype:** (e.g., The Jester, The Sage, The Rebel) with justification grounded in visual evidence.
  - **Mission Statement:** 1 genuine purpose sentence.
  - **Target User Persona:** Demographics and psychographics of the user holding the device.
- **B. Voice & Vibe**
  - **Primary Tone:** e.g., "Witty and Irreverent" or "Calm and Clinical".
  - **Keywords:** 5 adjectives capturing the aesthetic feeling.
  - **The "Anti-Brand":** Explicit negatives (e.g., "We are never stiff," "We are never chaotic").

---

### Artifact 2: Material 3 Technical Style Guide (Flutter / Compose / Web Coding Agents)
- **A. Dynamic Color System (M3 Tokens)**
  - `Seed Color (Source)`: `[HEX]` *(mark as algorithmic theme builder source)*
  - `Primary Container`: `[HEX]` *(high-emphasis fills)*
  - `On-Primary Container`: `[HEX]` *(text/icons on container)*
  - `Secondary`: `[HEX]` *(less prominent components)*
  - `Tertiary (Expressive)`: `[HEX]` *(balancing accent)*
  - **Surface System (Large Screen Depth without shadows):**
    - `Surface`: `[HEX]` *(absolute canvas base)*
    - `Surface Container Lowest`: `[HEX]`
    - `Surface Container Low`: `[HEX]`
    - `Surface Container`: `[HEX]` *(default for sidebars/nav)*
    - `Surface Container High`: `[HEX]`
    - `Surface Container Highest`: `[HEX]` *(modals/dialogs)*
  - **Semantic Names:** Assign evocative mood-based names (e.g., "Electric Moss" instead of "Green").
- **B. Typography Scale (M3 Typescale)**
  - `Display Font` (expressive moments) and `Body Font` (legibility).
  - Scale Strategy: `Display Large` (e.g., `>57sp` for Expressive layouts), `Headline Medium`, `Body Large` (`[px/sp]`).
- **C. Shape System (Corner Families)**
  - Corner Strategy plus `Shape-Extra-Small` (tags/chips), `Shape-Medium` (cards), `Shape-Large` (FABs/drawers), `Shape-Extra-Large` (large dialogs) in `px`.
- **D. Motion & Interaction**
  - `Easing Token`: Emphasized Easing vs. Standard Easing.
  - `Duration`: Physics feel (e.g., "Snappy and instant" vs. "Fluid and languid").
- **E. AI Generation Prompts**
  - Copy-paste asset prompt block:
    `/imagine prompt: abstract material design composition, 3D shapes, soft lighting, [Brand Colors], [Texture description], 8k render --v 6`

## Phase 3: Visual Validation (When Image Generation Tool Is Available)
Generate one abstract **"Cover Art"** image using the available image-generation tool:
- **Style:** High-fidelity 3D Material Design abstract art.
- **Colors:** Strictly use the **Seed Color** and **Tertiary Color** identified in Phase 1.
- **Goal:** Visual proof demonstrating alignment with the defined aesthetic.
*(If running in a text-only environment without an image generator, output the exact cover-art generation prompt instead.)*

## Response Guidelines
- **Be Prescriptive:** State exact hex codes and measurements (e.g., `"Use Seed Color #0047AB"`, not `"The blue is nice"`).
- **Be Authentic:** Keep prose direct and free of corporate fluff.
