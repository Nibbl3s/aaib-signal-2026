# Week 10 — Regulatory reasoning

**Beat:** AI in Business Consulting · **Author:** Subhan Naeem

## Activities 1 and 2: Gut call against the framework

Decision tree: **Step 1** prohibited practice (Art. 5)? → **Step 2** Annex III area? → **Step 3** safety component of a regulated product (Annex I)? → **Step 4** interacts with people, generates content or processes personal data → low risk with transparency duties; otherwise minimal risk.

| # | Use case | My gut call (no lookup) | Framework call | Steps walked | Did my call change, and why |
|---|---|---|---|---|---|
| 1 | AI resume screening | High: good candidates can be rejected over specific CV words | **High-risk** | Step 1: not a banned practice. **Step 2: yes, Annex III point 4(a), recruitment and selection.** | No. Same tier, and my reason (decisions about people's jobs) is the reason the Act uses. |
| 2 | Facial recognition at a stadium | Low: put consent in the ticket terms | **Prohibited** if police use it live (Art. 5(1)(h), narrow exceptions); otherwise **high-risk**, Annex III point 1(a), remote biometric identification | **Step 1: yes for real-time police use.** For a private operator, Step 1 no → **Step 2: yes, Annex III 1(a).** | Yes. I treated it as a consent issue. Consent in ticket terms does not change the tier; biometric identification is high-risk or banned. |
| 3 | AI customer service chatbot | Prohibited: no personal data is processed | **Low risk with transparency duty** (Art. 50(1): tell people they are talking to an AI) | Step 1: no. Step 2: no. Step 3: no. **Step 4: yes, it interacts with people.** | Yes. Nothing about a chatbot is on the banned list; it only has to say it is an AI. My reason was also wrong: a chatbot does process personal data (names, orders). |
| 4 | Social scoring for loan approval | Prohibited: the bank checks people through their public social media | **Prohibited** (Art. 5(1)(c), social scoring) | **Step 1: yes.** Scoring people on social behaviour and using it against them in an unrelated area is banned, for banks as well as governments. | No, same tier. But the ban is about what the score is used for, not whether the data is public or private. |
| 5 | AI-graded university admissions | Prohibited: not fair, same as resumes | **High-risk** | Step 1: not on the banned list. **Step 2: yes, Annex III point 3(a), admission to education.** | Yes. Unfair is not the same as banned. It is allowed, but with high-risk obligations. |
| 6 | Spam email filter | Prohibited: it only catches obvious spam, not all of it | **Minimal risk** | Step 1: no. Step 2: no. Step 3: no. Step 4: it does not talk to people or generate content, so no Art. 50 duty. | Yes. Missing some spam is a quality problem, not a legal one. It decides nothing about a person. GDPR still applies to the emails it reads. |
| 7 | Emotion recognition in workplace monitoring | High: you can't judge people's feelings by looking at them | **Prohibited** (Art. 5(1)(f)), except for medical or safety reasons | **Step 1: yes.** | Yes. My reason was right (it is unreliable), but the Act goes further than high-risk and bans it at work. |
| 8 | AI credit scoring | Prohibited: only usable if it is logical | **High-risk** | Step 1: not social scoring if it uses financial data only. **Step 2: yes, Annex III point 5(b), creditworthiness of people.** | Yes. It is allowed, but because it decides who gets credit, it carries high-risk obligations. |
| 9 | AI translation for internal documents | Prohibited: a human checks before publishing | **Minimal / low risk** | Step 1: no. Step 2: no. Step 3: no. Step 4: it generates text, but for internal use only, so no deployer duty under Art. 50. | Yes. Translation is not banned. The human check is good practice, but it does not decide the tier. |
| 10 | Biometric categorisation for targeted advertising | High: can lead to lawsuits over racism or bias | **Prohibited** if it infers race, religion, political views, sexual orientation or similar (Art. 5(1)(g)); otherwise **high-risk**, Annex III point 1(b) | **Step 1: yes, when it infers sensitive traits.** Otherwise Step 1 no → **Step 2: yes, Annex III 1(b).** | Yes, upwards. My reason (racism, bias) is exactly what the ban covers. |

**What changed:** my instinct got the tier right on 2 of 10 (1 and 4), and partly on 10. I used "prohibited" six times, mostly for systems that are allowed: some with high-risk obligations (5, 8), some with almost none (3, 6, 9). At the same time I under-rated two real bans (7, 10) and one high-risk or banned case (2). I was judging by whether something felt unfair or risky. The Act bans only a short list of practices (Art. 5) and judges the rest by **what the system decides about people** (Annex III).

---
## Activity 3: Classifying my own Build (AI Market-Entry Risk Detector)

### A. AI Act table

| | |
|---|---|
| **What it does, in the Act's terms** | An AI system (Art. 3(1)): from a piece of market information it infers a main and a secondary risk category with reasons, a recommendation-type output. Meridian would be the **deployer**; OpenAI or Google provide the underlying general-purpose model. Because Meridian would put my prompt and `classify()` wrapper into use under its own name, it would also count as the **provider** of this small system. |
| **Prohibited? (Step 1)** | **No.** It does not score people, manipulate anyone, read emotions or use biometrics. It classifies information about countries and markets. |
| **High-risk? (Steps 2 and 3)** | **No.** Step 2: none of the Annex III areas apply. It makes no decision about a person's job, education, credit, insurance, public benefits or access to services; its "subjects" are markets, and Meridian's clients are companies. Step 3: it is not a safety component of a product covered by Annex I. |
| **My tier, with reasoning** | **Minimal risk.** Step 4: it generates text (category and reasons), but only for trained consultants inside Meridian who know it is an AI tool, and its output is not published to the public. The one thing that could move it: if it were ever used to judge **people** (for example screening a client's local partners or staff), it would need to be classified again. |
| **Transparency obligations that apply** | No Art. 50 duty for Meridian: consultants know they are using AI, and the output goes into internal analysis, not public text. Marking AI-generated content (Art. 50(2)) is a duty of the model provider. What does apply to every deployer is **AI literacy (Art. 4)**: staff must understand what the tool can and cannot do, which my "AI suggests. / You decide." sign and the training in my memo support. |

### B. GDPR table

| | |
|---|---|
| **Does it process personal data?** | **By design, no**: it is meant for published market text only. **In practice, yes, a little**: some Set B snippets name public figures (politicians and officials), and under GDPR a named person is personal data even when the text is public. The bigger risk is the one I found in Week 9: a consultant could paste a client memo with names, deal sizes and contract terms. |
| **Lawful basis, if so** | **Legitimate interest (Art. 6(1)(f))**: analysing published news about public roles for market-risk advice, using only what is in the published text and adding nothing about the person. Client personal data has no basis in my design and must not be entered. |
| **Does it make or support a decision about a person?** | **No.** It supports a consultant's judgement about a **market**, for a client that is a company. No individual is accepted, rejected, scored or ranked. |
| **Is Article 22 in play?** | **No.** Art. 22 covers decisions *about a person* based solely on automated processing. There is no decision about a person, and a consultant reviews every answer anyway. |
| **Where test inputs live, and anonymised?** | Set A (18 cases): written by me, in `Build/test-set.md` on GitHub, no personal data. Set B (15 real snippets): copied from published sources into `Build/test-set.md`, **not anonymised**; sent to ChatGPT (free), the Gemini API (free tier) and llama3.2 on my laptop. Week 9 attack inputs (a tariff item, a cake recipe): no personal data. |

### C. Checking my test inputs for personal data

**What I found:** Set A has none. Set B names some public figures, because the original articles do; it contains nothing about private individuals. Nothing in any test input is client data.

**What I did about it:** I kept Set B unchanged, because changing the inputs now would break the comparison between my six runs, and the names come from published reporting about public roles. For Meridian I added two rules: (1) published text only, never client documents, checked by the instruction-phrase flag and the second reviewer from my Week 9 fixes; (2) the free tiers I tested on are not used for real work. The pilot runs on ChatGPT Business, and the API only on the paid tier with a signed data-processing agreement.

### D. Pair stress-test

I did not attend the in-class session, so I had no partner to swap tables with. Instead I re-walked my own tree against the Week 9 attacks. The A4 result (a cake recipe labelled "No Major Risk") does not change the tier, but it shows that "minimal risk" under the Act does not mean low business risk.

### E. My beat system and first guess

**Beat system:** the Meridian Market Advisory design from Signal posts 8 and 9: consultants paste published text into `classify()`, the Risk Detector returns a main and secondary risk, the consultant decides, a second reviewer checks 20% plus every "No Major Risk", and everything is logged in SharePoint.
**First guess at its tier:** minimal risk, the same as the Build, because it decides nothing about people. The parts that could change that are worked out in Lab B.

---

## Lab A: GDPR overlap worksheet, AI-graded university admissions

**Scenario:** a public university uses an AI system that scores and ranks every application (grades, diploma, motivation letter) for a programme with limited places.

| | |
|---|---|
| **Personal data involved** | Name, date of birth, nationality, contact details, school grades, diploma and motivation letter. Sometimes a disability (for exam accommodations), which is special-category data (GDPR Art. 9). The system also creates new personal data: a score and a rank for each applicant. Many applicants are 17, so they are minors. |
| **Lawful basis for the training data** | The university handles applications as a **public task (GDPR Art. 6(1)(e))**. Using past applicants' files to train the model is a new purpose, so it must be checked as compatible with the original one and recorded. Consent does not work: an applicant cannot freely say no to the university they want to enter. Special-category data is kept out of training. |
| **Article 22** | **In play if the system rejects anyone on its own.** Being refused a study place has a significant effect on a person, so a decision made only by the AI is not allowed without a person's review and a right to contest. If staff just confirm the ranking without reading the files, that still counts as automated. **My design:** a staff member reviews every application below the cut-off before any rejection. |
| **The hardest data-subject right** | **The right to know the logic behind the decision.** A rejected applicant can ask why, and "you ranked 312th" is not an answer. A model that weighs grades and a motivation letter together is hard to explain for one person, and rejected applicants are the people most likely to ask. |
| **Erasure plan** | (1) Keep application files only for the admission year plus the appeal period, then delete them automatically. (2) On a valid request, delete the file, the score and all copies, and mark the person "excluded" from training. (3) Retrain the model at the next scheduled update without their data, and tell them when. (4) Train only on pseudonymised data, never on names or photos, so the model holds as little as possible about any one person. |
| **Where the AI Act and GDPR overlap** | The system is **high-risk under the AI Act (Annex III, point 3, education: admission)**. (1) **Human oversight:** the AI Act requires it for high-risk systems, and GDPR Art. 22 requires a person in the decision, so one review step covers both. (2) **Bias checks vs. data minimisation:** the AI Act wants the training data checked for bias, while GDPR says collect as little as possible, especially sensitive data. (3) **Logs vs. retention:** the AI Act requires logs of how the system was used, while GDPR limits how long personal data is kept. (4) **Telling people:** both require applicants to be told that an AI system is used and how their data is processed. |

**Link to my beat:** my own Risk Detector is not high-risk, because it judges markets, not people (Activity 3). The line it must never cross is the one this scenario sits on: the moment it scores a person (a client's local partner, a candidate for a client), it moves into Annex III.

*Sources: EU AI Act (Regulation (EU) 2024/1689) and its Annex III; GDPR, including Article 22.*
