| **Field** | **Details** |
|---|---|
| Week | 10 |
| Title | Minimal Risk, Real Work: My AI Risk Detector Under the EU AI Act |
| Author | Subhan Naeem |
| Beat | AI in Business Consulting |
| Skill | Regulatory reasoning |
| Date | 2026-12-13 |

# Minimal Risk, Real Work: My AI Risk Detector Under the EU AI Act

## Hook

My Risk Detector sits in the lowest tier of the EU AI Act: minimal risk. I expected that to mean nothing to do. Then I priced what my consultancy would still have to do, and it came to almost four times the pilot budget.

## Use Case

Meridian Market Advisory is the composite 25-person consultancy in Ghent from my last two posts. It advises Belgian manufacturers on entering export markets. Consultants paste published text into `classify()`, and the Risk Detector returns a main and a secondary risk with reasons. The consultant decides, a second reviewer checks 20% of items plus every "No Major Risk", and every call is logged in SharePoint.

## Classification

**Step 1: is it a prohibited practice?** No. It does not score people on their behaviour, read emotions, manipulate anyone or use biometrics. It classifies text about countries and markets.

**Step 2: is it used in an Annex III area?** No. Annex III lists areas where AI decides about people: jobs (point 4), education (point 3), credit and essential services (point 5). My tool's subject is a market, and Meridian's clients are companies.

**Step 3: is it a safety component of a regulated product (Annex I)?** No.

**Step 4: does it interact with people, generate content or process personal data?** It generates text, but only for trained consultants who know it is AI, and nothing goes out to the public. So: **minimal risk, settled at Step 4.**

Then I checked my Week 9 findings against the tier. A pasted client memo [DL] and a free chatbot during an API outage [SA] do not change the AI Act answer. One thing could: if a consultant pastes a profile of a client's local partner and asks "is this person a risk?", the tool is judging a person, and I would have to walk the tree again.

## GDPR Overlap

By design, the tool processes no personal data: published market text only. In practice, a little gets in. Some of my real test snippets name politicians, and a named person is personal data even in a public article. The lawful basis for that is legitimate interest: published reporting about public roles, with nothing added. The bigger risk is the one from Week 9: a consultant in a hurry pastes a client memo with names and deal terms, and the SharePoint log keeps it. Article 22 is not in play, because no decision is made about a person and a consultant reviews every answer.

## Timeline and Cost

AI literacy (Art. 4) has applied to every company using AI since 2 February 2025, so Meridian is already late. The transparency rules (Art. 50) applied from 2 August 2026, but create no duty here. The high-risk rules now apply from 2 December 2027, moved by the Digital Omnibus, and only matter if the tool ever judges people. Honest start date: now.

The one-off cost, at €57.75 an hour: a one-hour AI literacy session for 25 people (€1,444), a written AI-use rule (€462), a classification record (€231), a GDPR check of the ChatGPT Business terms (€462) and an external legal review (€450). Total: €3,049, almost four times the €785 pilot.

## Insight

The tier did not tell me how much work there is. It told me which law to look at. For a minimal-risk tool, the AI Act asks for almost nothing, and GDPR and confidentiality ask for most of the work. The real risk is not the dates. It is scope creep: the day the tool judges a person instead of a market. Would you write that boundary into a policy, or into the code?

*Sources for dates: artificialintelligenceact.eu implementation timeline; Regulation (EU) 2026/1744 (Digital Omnibus on AI). Read 13 December 2026.*

---

*AI use: Claude was used to help to structure this post from my Week 10 Lab B and evidence. The classification decisions and the final choices are my own.*
