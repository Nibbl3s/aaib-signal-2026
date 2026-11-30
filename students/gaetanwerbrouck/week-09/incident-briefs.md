# Week 9 Incident Briefs

**Student:** Gaetan Werbrouck. Prepared with AI help.

## Air Canada (Moffatt v. Air Canada, 2024 BCCRT 149)

**The threat: confidently wrong.** I see no injection or leak. The chatbot said a traveller who had already flown could apply for the bereavement rate within 90 days of ticket issue. The page it linked to said the policy did not cover completed travel.

**The missing control:** the tribunal found Air Canada had not taken reasonable care to keep the chatbot accurate. I would have limited policy answers to approved text, tested against the policy page.

**The cost:** C$812.02: C$650.88 damages, C$36.14 interest and C$125 fees, plus public embarrassment.

Air Canada suggested the chatbot was a separate legal entity responsible for itself. The tribunal called this "remarkable": the chatbot was part of its website, and customers need not check one part against another. The lesson: deploying a bot does not hand off responsibility. Week 2 taught that fluent AI can invent things; here, reasonable reliance on a wrong answer became negligent misrepresentation. The ruling does not establish what technology the bot used. It is a tribunal decision, so I would not treat it as binding on courts elsewhere.

**The Northwind link:** call 2 could promise compensation, and my checker could pass it. I assume Northwind could be liable, although Belgian law and business contracts may lead elsewhere. That needs legal advice.

Sources: [tribunal decision](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do).

## Samsung (reported, spring 2023)

**The threat: data leakage, with a shadow AI side.** [CIO Dive, citing Economist Korea](https://www.ciodive.com/news/Samsung-Electronics-ChatGPT-leak-data-privacy/647137/), reported three semiconductor cases: two involving program code and one a transcribed meeting. Confidential material went to an outside service. "Unapproved use" needs care: [The Register](https://www.theregister.com/2023/05/02/samsung_generative_ai_ban/) says an earlier ban had been lifted. The clearer shadow AI problem is use outside effective data controls.

**The missing control:** an enforced limit on what could be entered, plus an approved tool with suitable data terms.

**The cost:** lost control of that material. Samsung reportedly limited prompts to 1,024 bytes, then temporarily banned generative AI on company devices and networks, losing some capability. I found no published money figure.

The reports describe ordinary work tasks, not malice. The risk can be a helpful employee in a hurry, with no outside attacker.

**The Northwind link:** by design, client message text and a minimum shipment record go to OpenAI. [OpenAI says](https://developers.openai.com/api/docs/guides/your-data) API data is not used for training unless the customer opts in; abuse monitoring logs are kept up to 30 days by default. Operators could also paste data into public tools. **Mitigation:** apply Week 7's question, where does data go and who controls it? Strip unneeded details, set contract terms, offer an approved route and ban confidential data elsewhere. A local model changes the provider risk, but does not stop pasting or injection.
