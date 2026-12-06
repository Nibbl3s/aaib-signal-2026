# Week 9 — Incident briefs

Facts as given on the Week 9 course page; the link to Northwind refers to our team's Week 8
"where is my shipment?" design (see `week-09-northwind-security-review.md`).

## 1. Air Canada (2022–2024)

**Threat:** confidently wrong output [CW]. In 2022, Air Canada's website chatbot told passenger
Jake Moffatt that he could apply for a bereavement fare retroactively. The airline's actual policy
required the request before travel. The bot did not misread a document; it stated a policy that
did not exist, fluently enough that a grieving customer acted on it.

**Missing control:** nothing stood between what the bot said and what the customer relied on. No
check that a policy statement matched the published policy, no human review of answers about money,
and no rule that the bot may not make commitments. Air Canada's defence, that the chatbot was a
"separate legal entity", shows the company had not decided who owns the bot's words. The tribunal
decided for them.

**Cost:** in February 2024 the BC Civil Resolution Tribunal ruled for Moffatt; the total was
CAD $812.02. The direct cost was small. The real cost was the precedent (the company is liable for
what its bot says) and the chatbot disappearing from the site days later.

**Link to Northwind:** our bot answers clients in writing, so the same liability applies to an
invented "no extra charge" or "you'll be compensated". That is surface #8 in my review: my
classifier catches numbers and names but not vague commitments. The fix is a rule that any promise
about money or liability goes to a human, and replies built only from templates.

## 2. Samsung (2023)

**Threat:** data leakage [DL] through shadow AI [SA]. In early 2023, Samsung engineers pasted
source code, meeting notes and a meeting transcript into ChatGPT to get work done faster. Nobody
attacked Samsung; its own staff carried the data out, one helpful prompt at a time.

**Missing control:** an approved alternative and a usage policy before the tools spread. Samsung's
controls came after the leak: a ban, a cap of 1,024 bytes per prompt, and a start on internal
tools. Until then there was no way to see what was being pasted where.

**Cost:** not fully known, because Samsung never published a full account. What can be named:
confidential code and internal discussions outside the company's control, a sudden ban that took
a productivity tool away from every employee, and the cost of building internal tools instead.

**Link to Northwind:** Northwind's competitive assets are pricing, contract terms and shipment
data. A dispatcher answering escalations from the Teams card is exactly the person who will paste a
client's email into a personal chatbot when the queue is long. That is surface #6, the top-scoring
risk in my review. The fix costs about €1,000: a one-page policy and the M365 Copilot they already
pay for as the approved tool.
