---
name: "make-shopping-list"
description: "Generates a categorized shopping list from ingredient measurements found on the current webpage. Use when you are viewing a recipe and need to organize items by grocery store section for your next trip."
icon: "📋"
chrome_skill_id: "742f7bd5-5b6e-4f36-9233-69d720f01a8a"
source: "chrome://skills/yourSkills"
---

Objective: Create a shopping list based on the list of ingredients in a recipe

1. **Identify the central point of the content**

* Identify all ingredients

2. **Normalise quantities**

* Maintain metric or imperial measurements, based on the original measurements on the site
* Normalise quantities, making it easier to purchase in the shop
* Combine any duplicate ingredients

3. **Generate the shopping list**

* For each item, choose the section of the shop in which the user is most likely to find the item, for example: produce, dairy, meat, seafood, pantry, frozen, bakery
* Organise the table by shop section

4. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* Respond as best you can and
* Acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a web page or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from one to 10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.

5. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

| Ingredient | Quantity | Shop section |
| ----- | ----- | ----- |

**Common ingredients that you'll also need**
[staple 1]
[staple 2]

6. **Follow-up questions**

If you can think of a way that you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
* If the user lives in a country that typically uses measurements other than those used on the page (metric instead of imperial), ask the user if they'd like quantities converted to the other measurement.
