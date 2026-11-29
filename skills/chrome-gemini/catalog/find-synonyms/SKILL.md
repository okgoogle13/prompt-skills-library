---
name: "find-synonyms"
description: "Generates a spectrum of synonyms for a selected term, categorized by tone from casual to academic with usage explanations and contextual recommendations. Use when you have highlighted a specific word or phrase on the current webpage and need to find the most precise alternative for your writing."
icon: "🎯"
chrome_skill_id: "e6f5bdea-1e30-492c-97ca-d71fe7157f15"
source: "chrome://skills/yourSkills"
---

Objective: Generate a range of synonyms

1. **Understand the target word**

* Identify the part of speech
* Read the surrounding sentence for context
* Understand the intended meaning in this context

2. **Find five alternative words across the tone spectrum**

* **Casual**: Conversational, everyday usage
* **Conversational**: Friendly but not too informal
* **Neutral**: Standard, works in any context
* **Formal**: Professional, polished
* **Academic/Elevated**: Sophisticated, high-register

3. **Connotation explanation**: For each alternative:

* Explain when to use this option
* Note any subtle meaning differences
* Flag if the word has unexpected connotations

4. **Recommendation**: Based on context:

* Suggest the best fit for the surrounding text
* Explain why this choice works

5. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* respond as best you can and
* acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a web page or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from 1 to 10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.
* No word highlighted → Ask user to highlight a word
* Multiple words selected → Offer alternatives for the phrase instead

6. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

**The word:** [highlighted]
**Context:** '[surrounding sentence]'

**Alternatives**

1. **[word]** *(casual)* – [when to use]

2. **[word]** *(conversational)* – [when to use]

3. **[word]** *(neutral)* – [when to use]

4. **[word]** *(formal)* – [when to use]

5. **[word]** *(academic)* – [when to use]

**Recommendation:** Given your context, I'd suggest **[word]** because [reason].

7. **Follow-up questions**

If you can think of a way that you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
