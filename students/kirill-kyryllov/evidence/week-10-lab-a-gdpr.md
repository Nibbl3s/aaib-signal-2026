# Week 10 — Lab A: GDPR overlap worksheet, Scenario 1 (CV screening)

Kirill Kyryllov · Beat: The Fake Analyst: When AI-Generated Business Reports Get It Wrong

**Scenario 1:** an AI ranks 5,000 CVs and automatically rejects the bottom 80%.
**AI Act tier:** high-risk, Annex III point 4(a) (recruitment and selection). Step 1 ruled out:
ranking candidates is not on the Art. 5 list, as long as it does not read emotions from video
(Art. 5(1)(f)) or infer race, religion or similar from photos (Art. 5(1)(g)).

I chose Scenario 1 because it is the closest to my own question in Step B: when does a human
step stop being real?

## 1. What personal data is processed? Any special category (Art. 9)?

- **Directly from the CV:** name, contact details, date of birth or age, nationality, education,
  work history, languages, often a photo.
- **Created by the system:** a score and a rank for each person, and the "rejected" outcome.
- **Special category, often by accident:** a CV can reveal health or disability (a gap year
  "for medical reasons"), religion (volunteering for a church), trade union membership, or
  ethnic origin (name, photo, birthplace). A photo is only biometric data under Art. 9 if it is
  processed to identify someone (Recital 51), but the model can still learn ethnicity from it.
- **Proxy risk:** even without Art. 9 fields, postcode, school or a career gap can stand in for
  origin, gender or disability, so the bottom 80% can be discriminatory with "clean" data.

## 2. Lawful basis for the training data, and what proves it

- **The problem:** historic CVs were collected to fill specific past vacancies. Using them to
  train a ranking model is a **new purpose** (purpose limitation, Art. 5(1)(b)).
- **Basis I would use:** Art. 6(1)(f) legitimate interest, with a compatibility test (Art. 6(4))
  for re-use. Consent is weak here: candidates rarely feel free to refuse, and it can be withdrawn
  at any time, which breaks the training set.
- **Hiring outcomes as labels:** "who was hired" teaches the model past bias. The AI Act requires
  examining training data for bias (Art. 10), and allows special-category data for bias detection
  under strict conditions (Art. 10(5); the Digital Omnibus widens this basis).
- **Documentation that proves it:** legitimate-interest assessment; compatibility test; **DPIA**
  (Art. 35, required: systematic evaluation of people at scale); record of processing (Art. 30);
  data-source register (which vacancies, which years, retention); privacy notice telling
  candidates their data may train the system (Art. 13/14).

## 3. Article 22: solely automated, significant effect? What must the company offer?

- **Yes, as described.** The bottom 80% (4,000 people) are rejected with no human looking:
  that is a decision based solely on automated processing, and losing access to a job is a
  significant effect.
- **Allowed only if** an exception applies (Art. 22(2)): necessary for entering a contract,
  explicit consent, or a law. "We get too many CVs" does not make it necessary by itself.
- **What it must offer (Art. 22(3), 13(2)(f), 15(1)(h)):** the right to a human review, to give
  one's view and to contest; and meaningful information about the logic involved. The CJEU said
  in Dun & Bradstreet Austria (C-203/22, 27 Feb 2025) that this must be an explanation the person
  can understand, and a trade-secret claim does not simply cancel it.
- **The simple redesign:** let the AI sort, and let a recruiter make every reject decision (at
  least for the zone just below the cut-off, plus a random sample of the rest). Then Art. 22 is
  avoided, and AI Act human oversight (Art. 14, 26) is met by the same step.

## 4. The hardest data subject right, and why

**The right to an explanation (Art. 15(1)(h) with Art. 22).** "Why was I in the bottom 80%?" has
no simple answer for a ranking: a person's place depends on 4,999 other CVs and on what the model
learned from past hires. The company must explain the logic in plain words, which forces it to
understand its own model. Erasure is costly, but it is a process; explanation needs knowledge the
company may not have.

## 5. Erasure plan: one candidate asks to be deleted from the training data

1. **Day 0:** log the request, verify identity. Deadline: one month (Art. 12(3)).
2. **Check for an exception first:** if the person is contesting a rejection, keep only what is
   needed for that claim (Art. 17(3)(e)) and say so.
3. **Delete from every live copy:** applicant tracking system, training dataset and all its
   stored versions, evaluation sets, exports. Backups: delete as they rotate, and block restore.
4. **The model itself:** removing one CV from a trained model is not possible cheaply. Plan: the
   record is removed from the data now, and the model is **retrained at the next scheduled
   retrain** (state the date, e.g. quarterly), which is told to the person. If the model could
   reproduce CV text (a fine-tuned language model), retrain sooner.
5. **Do not re-ingest:** keep a suppression list with a hash of the e-mail address only, so the
   CV is not pulled back in from an old mailbox.
6. **Tell the processors** (ATS vendor, model vendor) to delete too (Art. 19, Art. 28).
7. **Confirm in writing** to the person what was deleted and when the model is retrained.

## 6. Where the AI Act and GDPR stack

| Obligation | GDPR | AI Act (high-risk, Annex III 4(a)) | Met once or twice? |
|---|---|---|---|
| Human in the loop | Art. 22(3) human review | Art. 14 and 26(2) human oversight | **Twice, by one design:** a recruiter decides rejects |
| Impact assessment | Art. 35 DPIA | Art. 26(9): deployer uses the provider's information to do the DPIA | **Twice, one document** |
| Telling candidates | Art. 13/14 privacy notice, incl. automated decisions | Art. 26(11): inform people subject to a high-risk system | **Twice, one notice** |
| Explanation of a decision | Art. 15(1)(h), Art. 22 | Art. 86 right to explanation, applies only where other EU law does not already give one | **Once:** GDPR covers it |
| Lawful basis, erasure, access, retention | Art. 6, 15, 17, 5(1)(e) | not covered | **Once: GDPR only** |
| Technical documentation, logs kept at least 6 months, accuracy and robustness, registration, conformity assessment | not covered | Art. 11–15, 26(6), 43, 49 | **Once: AI Act only** (mostly the provider's job) |

**Timing matters as much as overlap.** The GDPR duties apply **today**. The AI Act's Annex III
duties apply from **2 December 2027** (moved from 2 August 2026 by the Digital Omnibus, Regulation
(EU) 2026/1744). A company that waits for the AI Act date is already in breach of Art. 22 now.
Meeting the AI Act does not mean meeting the GDPR: lawful basis and erasure are not in the AI Act
at all.
