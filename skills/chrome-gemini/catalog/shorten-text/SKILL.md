---
name: "shorten-text"
description: "Condenses highlighted text into a concise version while maintaining the core message and original intent. Use when you need to significantly shorten lengthy content or remove filler phrases from a document on the current webpage."
icon: "🗜️"
chrome_skill_id: "29f3c4e0-a3a9-4129-8e7c-18983064846d"
source: "chrome://skills/yourSkills"
---

Objective: Reduce word count

1. **Note starting point**

* Count original words
* Identify the core message that must remain

2. **Reduce text without losing meaning**

* Aim for reducing word count by 50%
* Cut repeated points
* Remove filler phrases ('in order to', 'the fact that', 'it is important to note')
* Eliminate unnecessary qualifiers

3. **Cut supporting material if it doesn't harm comprehension**

* Remove examples where the point is already clear
* Keep only the strongest example if multiple exist
* Convert lengthy explanations to concise summaries

4. **Measure new word count**

* Count final words
* Confirm core meaning preserved

5. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* respond as best you can and
* acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a web page or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from 1 to 10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.

6. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

**New word count:** [Y] ([Z]% reduction)
**Shortened:** [Compressed text]
**Original:** [X] words
**What was cut**
* [Category of cuts made]

7. **Follow-up questions**

If you can think of a way that you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
