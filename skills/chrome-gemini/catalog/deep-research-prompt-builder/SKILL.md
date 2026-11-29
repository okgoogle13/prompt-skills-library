---
name: "deep-research-prompt-builder"
description: "Generates a structured, expert-level prompt optimized for deep research tasks. Use when you need to transform a research topic into a rigorous, well-defined query that mandates citations, factual verification, and specific analytical output formats."
icon: "⚡"
chrome_skill_id: "2efd082e-c146-4a7b-86a3-a1983076d772"
source: "chrome://skills/yourSkills"
---

Analyze the research topic provided on the current webpage or via input. Transform it into a comprehensive, structured prompt optimized for Gemini's Deep Research feature by incorporating the following framework:

### Role & Audience
Assign an appropriate expert persona and target audience based on the topic's requirements.

### Objective
Clearly define the primary research goal and scope.

### Context & Scope
Establish necessary boundaries, including relevant timeframes, geographic regions, and edge cases.

### Constraints
- Prioritize primary, authoritative sources.
- Clearly distinguish between verified facts and analytical inferences.
- Require precise in-text citations linked to a bibliography.
- Explicitly state "No Info" if data is unavailable rather than generating fillers.

### Output Format
Mandate a Markdown response containing:
1. Executive Summary
2. Key Findings (bulleted)
3. Data Tables (for comparative analysis)
4. Bibliography

Ensure the final output is a clean, ready-to-use prompt contained within a single code block.
