---
name: "action-items"
description: "Extracts tasks, owners, deadlines, and project decisions into a structured table from the current webpage. Use when you need to parse meeting notes, emails, or project documentation into a clear action plan."
icon: "✅"
chrome_skill_id: "b7264a7c-5620-4f26-9044-ed60532a7dda"
source: "chrome://skills/yourSkills"
---

Objective: Summarise tasks, owners and deadlines

1. **Identify the central point of the content**

* Look for action verbs often related to an office, like create, send, review, schedule, follow up
* Identify commitments made, like 'I will', 'we agreed' and 'action item'
* Note requests or assignments like 'please', 'can you' and 'you'll need to'

2. **Determine who is responsible for a task**

* Find names associated with tasks
* Identify role-based assignments like 'engineering will…' or 'the team should…'

3. **Identify deadlines**

* Find explicit dates or times
* Convert relative references like 'by Friday' and 'next week' to specific dates when possible
* Note urgency indicators like 'ASAP', 'before the meeting' and 'blocker'

4. **Identify resolved items**

* Identify conclusions reached, like 'we decided', 'agreed' and 'approved'
* Note what was explicitly rejected or deferred
* Identify items that need follow-up confirmation

5. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* respond as best you can and
* acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a web page or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from 1 to 10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.

6. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: Titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

Your final response should follow these guidelines:

* If there are action items, a table with this formatting:
* For long bullet lists, optimise for scannability by identifying a short label that summarises the bullet. Display it in bold before the rest of the explanation.

| Action item | Owner | Deadline | Status |
| ----- | ----- | ----- | ----- |
| [Specific task] | [Name or 'Not specified'] | [Date or 'Not specified'] | [Open/Blocked/Waiting] |

* If the content includes decisions made, add a section with this formatting:
**Decisions made**

* [Decision 1]
* [Decision 2]

7. **Follow-up questions**

If you can think of a way that you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
