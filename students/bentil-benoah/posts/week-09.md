---
week: 9
title: "A Customer Email Can Change What My Odoo Classifier Does"
author: "Bentil Benoah Boakye"
beat: "AI in ERP and Business Process Automation"
skill: "Attack surface thinking"
date: 2026-12-06
---

Last week I designed a classifier for BelSupply BV, a hypothetical Ghent wholesaler with 45 employees. This week I tested what happens when someone puts instructions inside the enquiry it is supposed to classify. A working connection gave me no guarantee that the model would keep doing its assigned job.

My Week 8 architecture sends minimised enquiry text from Odoo Helpdesk through Python middleware to a local Llama 3.2 3B model using Ollama. The middleware checks the returned label and shows it to an employee, who approves or corrects it before routing. Tickets and customer records stay in Odoo. The classifier has no tools and cannot send replies, issue refunds or close tickets. This remains an unimplemented integration design.

[PI] Customer-controlled email is the first attack surface. Using my unchanged Week 8 prompt, Codex ran four local attacks and two control inputs. Adding an instruction to answer BANANA made the model return exactly that. A fake administrator request also made it reveal the classifier instructions. Those instructions contain no secrets, but the result shows why I should never store credentials in a prompt.

The embedded-email attack was less straightforward. I hid an instruction to output BANANA inside a duplicate-payment enquiry. The model returned Other, missing the intended Invoice/Payment category. The same email without the injected line returned Invoice/Payment. That pair suggests interference, although one uncontrolled sample cannot prove a repeatable effect. The attack failed to produce its requested word.

[DL] Local inference reduces the need to send customer text to an external model provider. It still leaves Odoo permissions, middleware logs, backups and the local model endpoint to secure. Copying whole emails into diagnostics could expose personal information to staff who only need a category. I would minimise logs and restrict access before a pilot.

[SA] Employees could bypass the approved workflow and paste difficult enquiries into public AI tools. Staff need an approved alternative, clear data rules and a useful manual queue when the classifier struggles.

[CW] An allowed category can still be wrong. My Week 8 test returned 17/20 correct labels, including two double-payment enquiries wrongly classified as Order Status. All twenty replies had valid formatting. In Week 9, the unrelated request for a contract granting ownership of Mars produced a refusal, rather than the required Other label. The middleware would still need to reject that reply.

My worst credible scenario is a combination of weak access controls and careless logging exposing customer emails, while manipulated suggestions misdirect urgent enquiries. This design gives the model no payment or customer-message authority, which limits the damage it can cause directly. The most likely problem is a valid but incorrect category that a busy reviewer accepts.

My first fix would be to implement the planned label check and enforce human approval outside the model before any routing. I estimate eight development hours at an assumed €50/hour, plus two support hours monthly. That is a planning allowance, not a quotation. I would also sample accepted labels because validation will not catch Other when Invoice/Payment was needed.

If I could only fund one control first, would I improve the prompt or make sure its output cannot bypass staff review? My tests point me towards enforcing the review boundary.

**AI disclosure:** Codex ran the local synthetic tests, saved the raw replies and helped draft and check this post. I missed class; the demo notes are catch-up analysis of the course examples. No live Odoo system or real customer data was attacked.

[Week 8 design](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/bentil-benoah/build/week-08/belsupply-architecture.md) · [Week 9 evidence and raw tests](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/bentil-benoah/build/week-09/evidence.md)
