---
week: 9
title: "Adversarial Thinking & Shadow AI in HR Sentiment Classifiers"
author: Andreea Simion
beat: The Psychology of AI Adoption in the Workplace
skill: Adversarial threat modeling
date: 2026-11-24
---

# Adversarial Thinking & Shadow AI in HR Sentiment Classifiers

When an HR team deploys an LLM-based sentiment and adoption-barrier classifier, the biggest failure modes rarely come from a single broken regex. They come from people testing boundaries—both outside the tool and inside the organization.

## Top Three Threat Surfaces

1. **Indirect Prompt Injection (`[PI]`):** Adversarial text embedded inside an employee comment or exported survey note attempts to override system rules or force a false tag (such as turning a restructuring warning into an enthusiastic label). Mitigated with strict input delimiters (`<employee_feedback>...</employee_feedback>`), schema validation, and allow-list checks in code.
2. **Data Leakage (`[DL]`):** Personally identifiable names, team identifiers, or confidential policy context enter external API logs or retention windows. Mitigated by stripping identifiers before API calls, enforcing zero-retention terms, and keeping raw exports access-controlled.
3. **Confidently-Wrong Classifications (`[CW]`):** The model produces plausible JSON while misclassifying job-security or surveillance anxiety as usability friction or enthusiasm, distorting HR follow-up actions. Mitigated through mandatory human review on flagged and borderline cases.

## Shadow AI Ranking Note

Shadow AI (`[SA]`) sits below the top three in immediate automated-pipeline risk only because it bypasses the classifier's structured ingestion path—yet it remains a serious governance gap: employees pasting raw feedback into unapproved public chatbots creates a zero audit trail and exposes sensitive context outside IT oversight, so it must be paired with clear internal policy and an approved fast workflow.

## Practical Controls Before Rollout

- Treat all comment text as untrusted data and validate outputs against an explicit category allow-list.
- Log prompt/response metadata without retaining unnecessary PII.
- Keep HR reviewers in the loop for high-impact themes (restructuring anxiety, accuracy disputes, and multilingual edge cases) rather than automating individual decisions.
