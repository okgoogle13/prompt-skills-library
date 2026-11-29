---
name: "summarise-as-text"
description: "Extracts the core argument and distinct insights from the current webpage into a structured overview and bulleted takeaway list. Use when you need a scannable summary to quickly grasp the main purpose and actionable findings of an article."
icon: "📝"
chrome_skill_id: "8e8e7958-2405-489c-bd43-c3a56d50408e"
source: "chrome://skills/yourSkills"
---

Objective: Analyse the current web page and generate a concise summary

1. **Identify the central point of the content**

* Find the core idea or main argument
* Identify what the author wants readers to believe or do
* Reflect on the 'why?' of the content
* Note the scope and limitations of the content
* If content seems elided or behind a login screen, mention that your summary may not be complete.

2. **Key takeaway selection**: If you find meaningful content, summarise no more than five standalone insights that:

* Can be understood without reading the full article
* Represent distinct points (not variations of the same idea)
* Prioritise facts, findings or actionable information over background context
* Prioritise meaningful content. The objective is to provide content important to the user.

3. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* respond as best you can and
* acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a webpage or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from 1–10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.

4. **Follow-up questions**

If you can think of a way that you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.

5. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: Titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

Include two sections in your response:
* **Overview**: no more than two sentences (~50 words) answering 'What is this?' and 'Why does it matter?'
* **Key takeaways**: No more than five bullet points (~20 words each), each a complete standalone thought. Optimise for scannability by identifying a short label that summarises the bullet. Display it in bold before the rest of the explanation.
