# What Happened When I Took My Framework Into Healthcare (And What I'm Bringing Back to HR)

Before this week, I had only used my 10-skill framework in spaces I already understood, like HR at Colruyt Group and logistics at Northwind. Stepping into healthcare for Week 11 felt uncomfortable at first because I don't know medical rules or hospital IT systems at all. That turned out to be the biggest takeaway: the 10 questions still work in a new sector, but my old answers and risk assumptions fell apart almost right away.

**What Transferred and What Broke**

During fieldwork, I looked at two Belgian university hospitals, UZ Leuven and UZ Gent, along with Aidoc (aidoc.com/eu), a company selling radiology triage AI. Four parts of my framework transferred straight over without changes: checking how costs and human review scale up, looking for vendor lock-in, testing whether a tool handles messy real-world input, and watching for the same four attack types (input tampering, data leaks, Shadow AI, and confidently wrong answers).

Almost everything else changed. In HR, I could open a Google pricing page and calculate exact token costs per job ad or CV using gemini-3.1-flash-lite or gemini-3.5-flash-lite. Aidoc doesn't list token prices online, because hospitals buy annual B2B licenses tied to IT integration and scan volume. Market gatekeepers shifted too. Instead of job boards or search visibility, referring doctors, hospital buying committees, and RIZIV/INAMI reimbursement decide what gets used. Even vendor claims worked differently. On Aidoc's EU site, I saw the claim "AI algorithms can run on all imaging*" with an asterisk pointing to extra conditions [add 1 short line summarizing the footnote]. Checking claims like that in HR takes ten minutes with real job ads. In healthcare, you need clinical studies and proof of approval for each scan type, which I can't verify on my own.

**Looking Back at My Colruyt HR Design Through This Lens**

Viewing my Colruyt Group CV Screening Assistant through a healthcare lens showed me how two high-stakes sectors compare. My Colruyt setup already sits in the High Risk group under Annex III of the EU AI Act (employment) and touches indirect GDPR Article 9 data on CVs, with a €45,000 build budget and €110,000 to €235,000 in expected compliance costs ahead of December 2, 2027 (while Article 50 transparency rules already took effect on December 2, 2026).

In healthcare, everything goes a step further. Medical device law (EU MDR) and FAGG/AFMPS oversight stack on top of the AI Act and GDPR Article 9. Switching vendors stops being a four-hour Python wrapper swap and becomes months of clinical re-testing. And one risk from healthcare made me rethink Colruyt directly: alert fatigue. If Aidoc flags too many false emergencies, busy doctors start ignoring the alerts. At Colruyt, a similar risk shows up when recruiters rush through 100,000 yearly applications. Either they stop reading AI warnings, or they trust wrong summaries without checking the CV.

**What I Learned as an Advisor**

Comparing both sectors reminded me that you can't just copy old cost sheets or risk scores from one industry to the next. When you walk into an unfamiliar sector, you first have to check who holds the real gatekeeper power, which extra regulators apply, and what a bad output actually costs in real life before giving any advice.
