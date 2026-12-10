# Week 9 — Attack surface thinking

**Beat:** AI in Business Consulting · **Author:** Subhan Naeem

## Incident briefs

### Air Canada: the chatbot that invented a refund rule (Moffatt v. Air Canada, 2024 BCCRT 149)

**The threat: [CW] confidently-wrong output.** In November 2022, Jake Moffatt asked Air Canada's website chatbot about bereavement fares after his grandmother died. It told him he could book at full price and apply for the reduced fare afterwards, within 90 days. The real policy required the request before travel. Nobody attacked the bot; it invented a policy and said it with confidence.

**The missing control:** nothing checked the chatbot's policy answers against the official bereavement page, and no person reviewed answers about money or eligibility before the customer relied on them.

**The cost:** the tribunal ordered Air Canada to pay CAD 812.02 in damages and fees, and rejected its argument that the chatbot was responsible for its own words. The money is small; the precedent is not: a company is liable for what its chatbot says.

**The Northwind link:** my status-reply drafts could do the same: promise a delivery date, a refund or compensation that no policy allows. My design inserts the ETA by code, but the free text around it is still written by the model, and my exit rule would auto-send low-edit message types after 3 months. That auto-send step is exactly where an Air Canada answer would reach a client without a person.

### Samsung: engineers pasting source code into ChatGPT (2023)

**The threat: [DL] data leakage, enabled by [SA] shadow AI.** In March 2023, weeks after Samsung's semiconductor division allowed ChatGPT, engineers pasted confidential source code, internal meeting notes and a meeting transcript into it, in at least three separate cases. The tool was allowed, but its use was not governed: no rules on what data could go in.

**The missing control:** no data classification or filter stopping confidential material from leaving the company, and no approved internal tool with contract terms on retention and training.

**The cost:** the data sat on OpenAI's servers and could not be retrieved. Samsung first capped prompts at 1,024 bytes, then banned generative AI tools on company devices, losing a capability its engineers wanted. It never published a full account.

**The Northwind link:** my design sends only status fields to the model, but the client's own message also goes in, and clients write prices, contract terms and names into emails. And if the approved tool is slow, staff will paste the same email into a public chatbot on their phone, which is shadow AI with no log at all.

*Sources: Moffatt v. Air Canada, 2024 BCCRT 149 (BC Civil Resolution Tribunal, 14 February 2024); news coverage of the Samsung incidents (The Register, 6 April and 2 May 2023; TechRadar; Gizmodo), all read 10 December 2026.*
