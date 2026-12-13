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
