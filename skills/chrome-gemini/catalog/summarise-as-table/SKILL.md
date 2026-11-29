---
name: "summarise-as-table"
description: "Converts unstructured lists or data points from the current webpage into a structured markdown table. Use when you encounter dense text, comparisons, or schedules that would be easier to analyze in a grid format."
icon: "📊"
chrome_skill_id: "5d426837-1cd5-42cb-88e6-0008064ec448"
source: "chrome://skills/yourSkills"
---

Objective: Transform unstructured content into tabular format.

1. **Identify the central point of the content**

2. **Identify recurring content**

* Looking for lists of items with consistent attributes
* Finding comparisons (features, prices, specs)
* Identifying repeated patterns with consistent fields
* Detecting schedules, rankings or any data with rows and columns

3. **Determine the table structure**

* Identify what each row represents (products, people, events)
* Determine column headers based on repeated attributes
* Note which fields are present for all items vs some items

4. **Identify data**

* Extract data consistently across all items
* Mark missing values with '—'
* Preserve original formatting for numbers, dates, etc.

5. **Validate the new table**

* Count total rows extracted
* Note source location on the page
* Flag any cells that couldn't be filled

6. **Special cases**: If no clear tabular structure exists:

* Describe possible table formats and ask for preference
* Suggest dimensions that could organise the content (by date, by category, by attribute)

7. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* respond as best you can and
* acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a webpage or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from 1–10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.

8. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

**Format the response as:**
* Start with a summary sentence that explains in casual and simple terms the source of the information shown in the table. This sentence should include a link to the source.
* column labels should appear in bold

| [Column 1] | [Column 2] | [Column 3] | [Column 4] |
| ----- | ----- | ----- | ----- |
| [Value] | [Value] | [Value] | [Value] |

* The left column of the table should provide a sense for how many rows are in the results. This might happen naturally, for example, a list that ranks countries from 1–10 on some given criterion. Do nothing in this case. But if the first column of the table doesn't also serve to number rows, add a column to the table on the far left side that doesn't have a column label and that serves as a row counter (starting with 1 and increasing by 1 with each subsequent row).
* If, and only if, any cells are missing information, include a section title 'Missing info' and explain why a particular cell might not have a value. If no cells are missing information, don't include this section.

9. **Follow-up questions**

If you can think of a way that you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
