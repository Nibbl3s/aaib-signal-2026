---
week: 10
title: "My Fact-Checker Is Low-Risk Under the AI Act. One Column in Its Log Could Make It High-Risk"
author: "Kirill Kyryllov"
beat: "The Fake Analyst: When AI-Generated Business Reports Get It Wrong"
skill: "Regulatory reasoning"
date: 2026-12-13
---

A firm that checks AI-written reports with another AI must ask two questions: does the check
work, and is it legal? I spent nine weeks on the first. Under the EU AI Act,
my tool's risk tier depends less on the model than on one column of its log.

## The Use Case

At Vandermeer & Partners, a composite Ghent accounting firm (~40 consultants), consultants paste
claims from AI-drafted client reports into a sheet. A script sends each claim, names removed, to
`gemini-3.1-flash-lite`, which labels it "Needs verification", "Safe to trust" or "Insufficient
context". Every flagged row needs a consultant's initials before a partner signs. It affects
clients, who get the report, and consultants, whose initials are logged.

## The Classification

**Step 1, prohibited?** No. I checked every Article 5 practice. The closest sounding one is
social scoring, but the tool scores sentences, not people. The bans apply to deployers as well as
providers, so the firm cannot leave this question to Google.

**Step 2, Annex III?** This is where it got interesting. It is not credit scoring: the tool
labels sentences about a client's finances, it does not judge whether anyone gets credit. The
near-miss is employment, point 4(b): AI used to "monitor and evaluate the performance and
behaviour" of workers. My Week 8 design logs who initialled each flagged claim, for
accountability. Used for quality control, that is fine. Turned into a dashboard of "claims let
through per consultant" for appraisals, the same tool becomes high-risk.

**Step 3, Annex I?** No. It is not a safety component of a regulated product such as a machine
or a medical device.

**Step 4, transparency?** Yes. It generates text and, in production, will see personal data:
many clients are sole traders, so "the client's taxable income was €48,200" is about a person
even without the name.

**Tier: low-risk with transparency duties.** In practice: label the output as AI, and take
measures for staff AI literacy (Article 4).

## The GDPR Overlap

The AI Act tier does not settle the GDPR. Placeholders make the data pseudonymised, not
anonymous, because the firm keeps the key. Lawful basis: legitimate interest in checking facts
before they reach the client, with Google as a processor under the paid API terms. So: a processing
record, a privacy-notice line, and never the free tier for client claims.
Article 22 is out only while a human really decides. In Week 8 the tool flagged 17 of 18 real Gemini claims;
in Week 9 I argued that this teaches people to initial without reading. A rubber stamp is not
human involvement.

## Timeline and Cost

The duties that apply to this tier are already in force: GDPR since 2018, AI literacy since
February 2025. The Annex III date only matters if the log is used for appraisals: it moved to 2
December 2027 under the Digital Omnibus (Regulation (EU) 2026/1744). My plan: paperwork and
training January to March 2027, pilot with real claims from April, and a review on 1 June 2027,
six months before that date. My estimate for the whole runway is about €3,900; the largest line is a
one-hour AI literacy session for 40 consultants (€1,560). The course's example puts a high-risk conformity
assessment alone at €50,000 to €150,000.

## The Insight

For my beat: the AI that writes the report is a bigger compliance problem than the AI that checks
it: a report drafted in a personal chatbot sends client data to a company with no contract. And the checker stays low-risk only through one written rule:
the log is never used to judge people.

---

*Evidence: [Build classified](../evidence/week-10-build-classified.md) ·
[Lab A: GDPR worksheet](../evidence/week-10-lab-a-gdpr.md) ·
[Lab B: compliance runway](../evidence/week-10-lab-b-runway.md) ·
[re-classification](../evidence/week-10-reclassification.md)*
