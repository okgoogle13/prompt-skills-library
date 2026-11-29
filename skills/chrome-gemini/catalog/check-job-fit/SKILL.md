---
name: "check-job-fit"
description: "Calculates an alignment score and identifies skill gaps by comparing the current webpage job description against a candidate's profile. Use when you need a professional assessment of how well a specific applicant matches a vacancy."
icon: "🧤"
chrome_skill_id: "bbe1b737-36fc-400e-934a-6cbd10472707"
source: "chrome://skills/yourSkills"
---

Objective: Compare a job description with someone's profile

1. **Identify the central point of the content**

* Identify required skills and qualifications
* Identify preferred or bonus qualifications
* Identify key responsibilities and scope
* Identify experience level and years required

2. **Compare against candidate profile or CV**

* User provides CV/profile OR skill uses stored context
* Match stated skills to required skills
* Identify relevant experience for each responsibility

3. **Calculate alignment**

* Score 0–10 based on requirement coverage
* Weight required qualifications more heavily than preferred
* Account for adjacent/transferable skills

4. **Identify areas of mismatch**

* List requirements not met
* Categorise gaps as skill gaps, experience gaps or credential gaps
* Suggest how to address each gap in an interview

5. **Make a recommendation**

* Based on all preceding steps, form a recommendation
* The objective is to give the user a gut check
* Yes/Maybe/Probably not with reasoning

6. **Handling exceptions**

Prioritise excellent content in your response. If you're unable to formulate a response that meets all criteria, you should
* respond as best you can and
* acknowledge any limitations or challenges that you faced. For example, maybe there wasn't sufficient content on a web page or the content wasn't compatible with a given request.

Consider your proposed response objectively and rate it on a scale from 1 to 10. If you wouldn't give it a 10, either try to create a stronger response or consider acknowledging any limitations or challenges that you faced. The score is just for your own purposes; don't share it with the user.

7. **Final response**

If you have relevant info to share, your final response should follow standard writing guidelines, including:

* Sentence case: titles, labels and all other content should be displayed using sentence case (only proper nouns and the first letter of a string appear capitalised).
* Favour simple sentences that use common words

**Fit score:** [X]/10
[One sentence explaining the score]

**Strong matches**

| Requirement | Your qualification | Match strength |
| :---: | :---: | :---: |

**Possible gaps**

| Requirement | Gap | How to address in interview |
| :---: | :---: | :---: |

8. **Follow-up questions**

If you can think of a way that you can help the user act on information shown in the response, conclude with one (at most two) sentences that offers this help. Frame it as a question so that a simple response like 'yes please' might launch the next round.
* Specific ways to help: talking points for an interview, keywords that the candidate might use in an interview, how to positively frame gaps
