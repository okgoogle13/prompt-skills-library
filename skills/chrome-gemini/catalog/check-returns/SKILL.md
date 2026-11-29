---
name: "check-returns"
description: "Extracts the return policy details, including return windows, conditions, and potential fees, into a structured summary. Use when browsing a store's return policy page to quickly identify if an item is eligible for a refund."
icon: "↩️"
chrome_skill_id: "0257c582-92d1-4dad-876d-ddbf0ea32a13"
source: "chrome://skills/yourSkills"
---

Objective: Get help returning a purchase

1. **Find return window**

* Number of days allowed
* Start date (from purchase, delivery, etc.)
* Public holiday extensions if mentioned

2. **Identify return conditions**

* New/unused required?
* Original packaging needed?
* Tags attached?
* Receipt required?

3. **Understand how to return**

* Return delivery: Who pays?
* In-store vs delivery options
* Refund method (original payment, store credit)
* Processing time

4. **Find items that can't be returned**

* Final sale categories
* Hygiene-restricted items
* Personalised/custom items
* Clearance restrictions

5. **Identify unusual or hidden terms**

* Restocking fees
* Condition for refund vs exchange
* Time limits for different product types

6. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* respond as best you can and
* acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a web page or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from 1 to 10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.

7. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words
* At the end of your initial response, inform the user: 'Final costs may vary; always verify at checkout'

**In short:**

* Return window: [X] days
* Condition required: [new/opened/any]
* Refund method: [original payment/store credit]
* Who pays delivery: [you/them]

**Exceptions:** [Items that can't be returned]

**Things to look out for:** [Unusual terms or gotchas]

8. **Follow-up questions**

If you can think of a way you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
