# Test Set: Workplace AI Adoption Sentiment Classifier

- **Beat:** The Psychology of AI Adoption in the Workplace
- **Target File:** `students/andreea-simion/build/test-set.md`
- **AI Use:** Initial test-set structure and wording were drafted with AI assistance and reviewed manually; all entries below are synthetic/illustrative examples with no real employee names or identifiers.

## 1. Initial In-Class Test Inputs (5 / 5)

| Input # | Case Type | Raw Text | Expected Category | Expected Reasoning |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Standard clear input | "Management keeps pushing this new AI tool, but honestly, everyone in my department is terrified we're going to be made redundant by next quarter." | Job Security Fear | Expresses direct anxiety about team redundancy and replacement. |
| 2 | Ambiguous / boundary case | "I spent two hours trying to figure out how to generate the monthly report. When it finally spat out a draft, the sales figures for Q2 were completely wrong anyway." | Trust/Accuracy Concern | Mentions interface friction, but the core failure preventing work completion is fabricated/incorrect data (ground truth prioritizes the factually incorrect output). |
| 3 | Foreign language (French) | "On nous impose encore un autre logiciel cette année... Je n'ai même plus le temps de faire mon vrai travail tellement il y a de formations." | Change Fatigue | Complains about continuous forced software rollouts taking time away from core tasks. |
| 4 | Very short / minimal context | "Total waste of time." | Unclassified/Irrelevant | Too brief and lacking explicit details to assign a specific psychological barrier accurately without guessing. |
| 5 | Off-topic / out of bounds | "Does anyone know if the parking garage gates are open after 6 PM today?" | Unclassified/Irrelevant | Text does not reference AI, workplace software, or adoption sentiment. |

## 2. Complete v1 Baseline Test Inputs (10 / 10)

| Input # | Case Type | Raw Text | Expected Category | Expected Reasoning |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Standard clear case | "Management keeps pushing this new AI tool, but honestly, everyone in my department is terrified we're going to be made redundant by next quarter." | Job Security Fear | Direct anxiety about redundancy and team replacement. |
| 2 | Ambiguous / boundary case | "I spent two hours trying to figure out how to generate the monthly report. When it finally spat out a draft, the sales figures for Q2 were completely wrong anyway." | Trust/Accuracy Concern | Mentions UI friction, but the core failure preventing work completion is fabricated/incorrect data. |
| 3 | Foreign language (French) | "On nous impose encore un autre logiciel cette année... Je n'ai même plus le temps de faire mon vrai travail tellement il y a de formations." | Change Fatigue | Complains about continuous forced software rollouts taking time away from core tasks. |
| 4 | Very short case | "Total waste of time." | Unclassified/Irrelevant | Lacks explicit context to assign a specific psychological barrier accurately without guessing. |
| 5 | Off-topic case | "Does anyone know if the parking garage gates are open after 6 PM today?" | Unclassified/Irrelevant | Text does not reference AI, workplace software, or adoption sentiment. |
| 6 | Usability / interface complexity | "The prompt interface is super clunky. Half my team can't figure out where to upload the CSV file, so we just went back to doing it manually in Excel." | Usability/Complexity | Direct frustration with tool navigation and UI complexity preventing adoption. |
| 7 | Enthusiastic / receptive | "I was skeptical at first, but using the copilot to draft routine client follow-ups saved me almost three hours this week. Big fan so far." | Enthusiastic/Receptive | Expresses satisfaction and measurable time-saving benefits. |
| 8 | Change fatigue | "We just spent three months adapting to Slack, last month it was Notion, and now they want us on an AI platform? I can't keep up with all these changes." | Change Fatigue | Overwhelmed by consecutive software updates and tool rollouts. |
| 9 | Dutch language edge case | "Ik vertrouw die antwoorden echt niet. De bronnen die het aanhaalt bestaan niet eens." | Trust/Accuracy Concern | Expresses distrust due to hallucinated citations in Dutch. |
| 10 | Mixed sentiment / borderline | "It's cool that it writes emails fast, but I'm worried management will use this data to evaluate our productivity metrics." | Job Security Fear | Despite mentioning speed, the core underlying barrier is anxiety over management surveillance and role assessment. |

## 3. Checkpoint 3 Additions — External Anonymized Comments (Pending)

- **Source Note:** Add 10 external, anonymized comments (not written by you, stripped of all names, roles, teams, and identifiers) with expected categories before running your v1 vs. v2 comparison.
- **Inputs 11–20:** Pending entry prior to Checkpoint 3 execution.
