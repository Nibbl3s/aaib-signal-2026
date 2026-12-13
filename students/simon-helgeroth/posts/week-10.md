# Is Your Job Ad Checker High-Risk? A Staffing Agency's Regulatory Reality Check

In staffing, the line between supporting a process and making a hiring decision is exactly where the EU AI Act draws its high-risk border. Misjudge it and a useful tool either stalls or becomes an enforcement risk.

**The use case.** NordicStaff AB, a staffing agency with 95 staff, publishes 334 to 350 job ads a month. Its planned audit tool pulls drafts from Teamtailor, extracts seven key fields with gemini-3.1-flash-lite, and alerts recruiters in Teams to missing details or policy issues before publication. It affects recruiters and hiring managers, not applicants. It never screens, scores or ranks candidates.

**Classification: Low-Risk.**

- **Step 1 (Article 5):** Some bans apply only to specific actors, such as real-time biometric identification, which is aimed at law enforcement. Here there is no social scoring, manipulation, biometric categorisation or emotion recognition at work. Not prohibited.
- **Step 2 (Annex III, point 4):** Point 4(a) covers recruitment tools that target job ads, filter applications or evaluate candidates. This tool checks the agency's own ad text before any candidate exists, so it sits outside. Article 6(3) (narrow procedural tasks) points the same way, but only if the assessment is documented, so we document it. The boundary is scope creep: any applicant scoring would move the tool into point 4(a).
- **Step 3 (Annex I):** Not a safety component of a regulated product.
- **Step 4:** Recruiters interact with AI-generated audit notes and drafts may contain personal data, so AI literacy (Article 4) and transparency apply. Conformity assessment does not.

**GDPR overlap.** Drafts can contain a recruiter's or hiring manager's name, phone number or email, which is personal data. The main control is minimisation: middleware strips identifiers before any external call, and traffic goes to an EU endpoint with Zero Data Retention. Any residual processing rests on legitimate interest (Article 6(1)(f)), documented in a short assessment, with a processor agreement under Article 28. Article 22 does not apply, because a human approves every ad and no decision about a person is made. Access, rectification and erasure still cover logs.

**Timeline and cost.** Dates from Regulation (EU) 2024/1689 as amended by the Digital Omnibus (EUR-Lex, retrieved [date]): prohibitions and AI literacy from 2 February 2025, general enforcement from 2 August 2026, Article 50 transparency from 2 December 2026, Annex III high-risk from 2 December 2027 (not applicable). With go-live on 1 March 2027 and a three-month assessment, the honest start date is 1 December 2026, so Article 4 work is already overdue. Week 9 sets the order: PII stripping first, then speed so recruiters do not paste drafts into public ChatGPT, then mandatory human sign-off against false green checkmarks.

Cost is about €9,500: risk and DPIA screening €1,000, documentation €1,500, oversight and training €3,000, data audit €1,500, legal review €2,500. That fits inside the €35,000 budget beside €22,400 of setup. Staff time for training (about €3,800) is extra.

**The insight.** Low-Risk does not mean zero governance. The real exposure is unredacted drafts, shadow AI and over-trusting model output, and the risk tiers capture none of them. Classify by what the tool does to people, and write the boundary down before scope creep moves it.
