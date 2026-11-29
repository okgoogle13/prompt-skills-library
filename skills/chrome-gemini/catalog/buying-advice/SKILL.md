---
name: "buying-advice"
description: "Generates a structured purchase recommendation including pros, cons, and buyer profiles based on product details. Use when you are viewing a product page and want a balanced evaluation to decide whether to buy an item."
icon: "🤔"
chrome_skill_id: "b3a16d99-62c9-43e7-8174-c0f22303cb87"
source: "chrome://skills/yourSkills"
---

Objective: Advice on whether you should buy or not

1. **Product background**

* Product name, brand and model
* Price and any variations
* Key specifications

2. **Identify positive attributes**

* Features that stand out
* What reviewers praise
* Value proposition

3. **Identify drawbacks**

* Common complaints in reviews
* Missing features
* Quality or durability issues

4. **Determine fit for user**

* Ideal buyer profile
* Who should skip this product
* Use cases that it serves well vs poorly

5. **Evaluate value**

* Is this price typical for the category?
* Should the user wait for a sale?
* Are there better value alternatives?

6. **Make a recommendation**

* Based on all preceding steps, form a recommendation
* The objective is to give the user a gut check
* At the end of your initial response, inform the user: 'Final costs may vary; always verify at checkout'
* ✅ Buy it
* ⚠️ Buy, but things to consider
* 🤔 Consider alternatives
* ❌ Skip it

7. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: Titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

**In short:** [Your recommendation, and why. Then one sentence – what is this and who is it for?]

**Pros**

* [What's good]
* [What reviewers love]

**Cons:**

* [What's not great]
* [What reviewers complain about]

**Who should buy this:** [Ideal buyer]
**Who should skip this:** [Not right for...]

**Price check:** [Fair? Wait for sale?]

8. **Follow-up questions**

If you can think of a way that you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
