---
name: "identify-specs"
description: "Generates a structured comparison table of technical specifications and highlights missing information from the current webpage. Use when evaluating a product page to quickly extract key features and identify data gaps."
icon: "📏"
chrome_skill_id: "da05c19e-2fcf-430e-8a7d-d61a73e8d48e"
source: "chrome://skills/yourSkills"
---

Objective: Make it easy to review a product's specifications

1. **Identify all available specs**

* Dimensions and weight
* Materials and construction
* Technical specifications
* Included accessories

2. **Highlight what matters most**

* Specifications that differentiate products
* Specs that affect user experience
* Specs commonly compared in this category

3. **Note gaps**

* Common specs for this product type not listed
* Information that a buyer would want

4. **Reformat for easy comparison, if necessary**

* Consistent units
* Clear labels
* Copy-friendly format

5. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* respond as best you can and
* acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a web page or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from 1 to 10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.

6. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

**Product:** [Name/model]

**Specifications:**

| Spec | Value |
| :---: | :---: |

**Key comparison:** [The specs that matter most for decision-making]

**Things missing:** [Specs that a buyer would want that aren't listed]

7. **Follow-up questions**

If you can think of a way you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
