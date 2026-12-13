# What Caught Me Off Guard About the EU AI Act (And What It Means for My Colruyt Design)

Before this week's session, I mostly looked at AI projects through a technical and financial lens: does the prompt work, what do the tokens cost, and can someone break it? What really stood out to me in Week 10 is that the EU AI Act doesn't care how clever your architecture is. It regulates the real-world impact on people. Walking through the four-step decision tree in class completely changed how I judge whether an AI idea is actually ready to launch.

**Two Things That Really Stuck With Me**

First, seeing how the **EU AI Act and GDPR overlap** in practice made everything click. If an AI system processes personal data and affects people, you don't just pick one law to follow. You have to satisfy both at the same time, from having a valid legal basis under Article 6 GDPR to making sure a human is actually in the loop so you don't violate Article 22 on automated decisions. Second, the **timeline reality check** was an eye-opener. Even though the Digital Omnibus (Regulation (EU) 2026/1744) pushed the deadline for high-risk systems to December 2, 2027, transparency rules under Article 50 already kicked in on December 2, 2026. When you count backward from December 2027 for a three-to-six-month conformity assessment, real compliance work has to start in early 2027.

**Applying the Decision Tree to My Colruyt Group Design**

Applying this to the AI CV Screening Assistant I designed for Colruyt Group in Weeks 8 and 9 puts my earlier plans in a completely different light. My setup connects SAP SuccessFactors and Microsoft Teams, uses a Python script to strip personal details from over 100,000 yearly applications, and lets Gemini 3.5 Flash-Lite match skills against job ads. When I run it through the decision tree, it passes Step 1 because it doesn't do social scoring or emotion recognition. At Step 2, however, it lands straight in **High Risk under Annex III (point 4, employment)**, because it filters job applicants. Under Step 4, Colruyt also has to tell every candidate and recruiter upfront that AI is involved.

**Where GDPR and Week 9 Security Risks Come In**

On top of that, GDPR applies in full. Even with my Python anonymizer, raw CVs often contain indirect Article 9 data like profile photos or employment gaps linked to health. Keeping a human recruiter in Teams to make every final hiring call protects Colruyt from Article 22, but Article 14 of the AI Act still requires strict oversight and logging. My security findings from Week 9 also suddenly carry legal weight: indirect prompt injection via hidden text in PDF resumes or recruiters pasting raw CVs into public ChatGPT (Shadow AI) would fail an **Article 15** cybersecurity and robustness check.

**The Budget Shock & Main Takeaway**

The biggest shock for me was comparing the budgets. In Week 8, I estimated **€45,000** to build the technical system, but a full conformity assessment, Dutch and French bias audits, and legal reviews add another **€110,000 to €235,000**. My main takeaway from this week is that compliance isn't a final box to tick right before launch; it is the biggest cost and timeline driver of the entire project.
