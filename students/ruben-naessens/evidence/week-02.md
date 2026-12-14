# Week 2 — Capability skepticism

**Ruben Naessens · 6 ECTS · AI in international recruitment**

## 1. Three borderline cases

### Bank fraud detection — AI-suitable for flagging

The bank has half a second to approve a transaction or flag it for review. I would use a fraud classifier trained on past transactions alongside rules for known risks. A large payment abroad might be normal for a frequent traveller. Comparing it with that customer's usual spending gives the bank more information than a fixed amount limit alone.

A false alarm can delay a genuine payment, while a missed case can cost the customer money. I would compare the classifier with the existing rules on recent transactions, measuring missed fraud and false alarms at the same review capacity. I would also check that the system meets the half-second limit. A flag means the bank needs to investigate.

### Hiring candidate screening — AI-risky for ranking

If a system selects ten CVs from 500, a recruiter who reviews only those ten may never see a strong candidate ranked eleventh. For example, two candidates might describe the same experience using different job titles in different countries. A ranking based heavily on wording could favour the more familiar title.

I would agree on job-related criteria with the hiring manager first. A tool could highlight relevant passages in each CV for recruiters to check. Recruiters should decide the shortlist. Before relying on any ranking, I would ask a second reviewer to assess a sample of lower-ranked CVs without seeing the scores. That would help reveal qualified candidates the ranking missed.

### Legal contract review — AI-risky for judging unusual terms

For a ten-page vendor contract, I would first compare the document with the company's approved template. An ordinary document comparison can show exactly which words changed. A language model could then highlight clauses that express familiar terms differently and point the reviewer to the relevant passages.

The risk is that a clause looks harmless in isolation. For example, a liability cap may appear standard until an exception elsewhere changes which claims it covers. I would ask the reviewer to check the exceptions and cross-references against the company's contract checklist, including areas the model left unflagged. An empty list of warnings would never be enough to approve the contract.

## 2. Five questions before using AI in recruitment

**Use case** — Extract mandatory and preferred qualifications from multilingual job ads. The output has four categories at each level: education, experience, professional skills and languages.

### 1. Do I already know the answer?

Sometimes. If the hiring manager has filled in separate fields in the recruitment system, I would reuse them. With a free-text vacancy, the facts are usually in the ad, but a recruiter still has to interpret phrases such as “previous support experience would be an advantage.” That belongs under preferred experience.

### 2. Is being wrong more costly than being slow?

Yes, if the output becomes a screening filter. Turning a preference into a requirement could exclude a qualified applicant. I would spend the extra time checking mandatory requirements against the original wording before anyone uses them to screen candidates.

### 3. Is the information stable or changing?

The text is stable for one saved version of a vacancy. The hiring manager can change a language level or remove a requirement later. I would keep the source version with the extraction and repeat the check whenever the ad changes.

### 4. Can I verify the answer?

Yes. A recruiter can trace each extracted item back to the ad and then read the ad again for omissions. In Test 01, the prompt correctly identified fluent Dutch and English as mandatory and previous support experience as preferred. It also listed relocation and motivation as skills. Under my scoring rule, that was enough for the vacancy to fail.

### 5. What is the simplest tool that solves the problem?

For new vacancies, I would start with a structured form that asks the hiring manager to separate requirements from preferences. For existing ads with inconsistent wording, I would test an AI draft followed by recruiter review. Where the source is ambiguous, the recruiter should ask the hiring manager before assigning a requirement.

## 3. What the first test tells me

Only **1 of 10 vacancies** passed every check in the original v1 log. The other nine each contained at least one categorisation error. This result counts whole vacancies. It does not tell me what percentage of individual qualifications were correct.

I would keep v1 out of automatic screening. To decide whether it helps recruiters draft requirements, I would time manual extraction and AI-assisted extraction on comparable ads, including the time spent checking and correcting each draft. I would only recommend the assisted workflow if it saves time without increasing errors in the final reviewed requirements.

## 4. Supporting evidence

- [Original v1 prompt](../build/prompt.v1.md)
- [Ten vacancy texts and expected checks](../build/test-set.md)
- [Original results, observed errors and three probes for v2](../build/log.md)
- [Signal Post 2 — Which Part of Recruitment Actually Needs AI?](../posts/week-02.md)
- [Week 2 course instructions](https://advanced-ai-in-business.vercel.app/week/2)

The original set passed 1/10 on the first run and 2/10 on the repeat. The practitioner set passed 1/10 and 0/10. Only two practitioner pairs retained the same substantive content. The recorded model information is insufficient to attribute the differences to any one cause.

*AI use — ChatGPT helped draft the case analysis and apply the five questions to my existing test log. The proposed checks are recommendations for further testing.*

---

## 5. Someone else's test set

**Ruben Naessens · 6 ECTS · v1 qualification extraction**

A recruitment intern at Worldwiders selected ten vacancies. P06 replaced a butcher vacancy that overlapped with my original set. Nine original URLs had expired, so the test used matching reposts. P06 retained its original URL. The workbook records both sources. These are practitioner-selected roles, with possible wording changes.

### First-run comparison

My original sample passed 1/10 checks at vacancy level, and the practitioner sample passed 1/10. The difference was **0 percentage points**. The historical repeat passed 2/10. The practitioner repeat passed 0/10. Across both runs, my original set passed 3/20 (15%) and the practitioner set passed 1/20 (5%). The gap was −10 percentage points. These are repeated observations on ten ads per set. The accounts were labelled Instant and Free across batches, with exact model versions unconfirmed.

The equal first-run scores give me no evidence that my own sample was easier overall. My team leader case was relatively straightforward because the minimum leadership experience and coaching requirements were explicit. P08 tested a distinction that example missed. A wish to stay for over a year became past work experience. P07 also repeated the relocation problem in my original Greece case, so the two sets share some wording patterns. With ten ads per set, a single different verdict would shift the rate by ten percentage points.

### Paired review

| Case | First | Repeat | Same substance | Repeat observation |
|---|---|---|---|---|
| P01 | Fail | Fail | No | The two-year preference is still mandatory under the output. Motivation remains a skill. Needs analysis and handling objections moved from preferred to mandatory. |
| P02 | Pass | Fail | No | Positive attitude added to skills. CRM moves to experience. This changes Pass to Fail. |
| P03 | Fail | Fail | No | Shift availability remains a skill. The list of customer contact channels disappears. |
| P04 | Fail | Fail | No | Teamwork stays preferred. Adds a mother-tongue condition beyond the explicit Icelandic fluency requirement. |
| P05 | Fail | Fail | Yes | Willingness to help remains a skill. Only the order changes. |
| P06 | Fail | Fail | No | Marketing strategy and account service move to experience. Work pace remains a skill. |
| P07 | Fail | Fail | No | Relocation remains a skill. Several job duties appear as preferred skills only on this run. |
| P08 | Fail | Fail | No | Future tenure and references still appear as past experience. Vocabulary moves from skills to languages. |
| P09 | Fail | Fail | Yes | Responsibility remains a trait grouped with critical thinking. Language levels and IT experience are substantively unchanged. |
| P10 | Fail | Fail | No | Future development and intention to stay move from skills into preferred experience. Neither is prior experience. |

Nine of ten valid pairs kept the same verdict. All nine matching verdicts were failures. Only P05 and P09 kept the same substantive content when ignoring wording and item order. P02 changed from pass to fail because a positive attitude appeared as a technical skill. I would test a clearer distinction between traits, conditions and qualifications in v2.

The workbook records F1 for incorrect classification and F6 for material changes across runs. These can overlap. I excluded an accidental copy of P10 from P01 and used the corrected Sector Alarm response. All ten pairs are included. Eight pairs show material differences (F6).

*AI assistance — ChatGPT scored the saved outputs against the workbook key and drafted this analysis for student review.*

