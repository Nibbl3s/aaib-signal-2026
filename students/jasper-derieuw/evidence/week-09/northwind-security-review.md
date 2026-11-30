---
week: 9
title: "Evidence - Security Review: the Week 8 Northwind Design (class worksheet)"
author: "Jasper Derieuw"
beat: "EU and China Trade Compliance in the AI Era"
skill: "Attack surface thinking"
date: 2026-11-30
---

# Security Review: the Week 8 Northwind Design

Worked in class on 30 November 2026, in pairs, on my team's [Northwind design](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-08/northwind-design.md) (approved by the peer board on 23 November). The design: transport orders, packing lists and customs documents arrive by email in four languages; Claude Sonnet 5.5 proposes the fields; a person approves them in a Teams review list; only approved rows go into the TMS. The security review of my own beat architecture (the Week 8 Signal post) is a [separate file](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-09/security-review.md).

## 1. Warm-up and the Chevy equivalent

**The front door is the mailbox.** Nobody types into Northwind's AI, but anyone in the world can email the intake mailbox without logging in, and the AI reads every attachment. My pair added a second risk: a malicious attachment (Trojan), which attacks the script that opens it, not the AI.

**Chevy in Northwind:** an attacker can email a forged transport order with hidden instructions. A request to leak data mostly fails, because the AI only sends fields to Teams and never answers the sender. But an instruction to change the delivery address can work if the person approving in Teams skims it: then the cargo goes to the attacker.

## 2. Threat classification (Part 1)

| Threat | How it happens at Northwind | Who notices, and when |
|---|---|---|
| Prompt injection | A forged transport order with a hidden instruction to change the delivery address | Not the Teams reviewer; the client, days later, when the cargo is missing |
| Data leakage | Every document (client names, addresses, cargo, prices) goes to Anthropic's API | Nobody, until an audit or a GDPR complaint |
| Shadow AI | During an outage or a long queue, staff paste documents into a free chatbot or translator | Nobody: there is no record |
| Confidently wrong | A wrong field from a Chinese document (consignee, weight) that looks right | Customs or the client, weeks later |

Most dangerous for a small business: one large loss (a stolen load, a fine) can mean bankruptcy, with no security team to catch it. For a large enterprise: a data leak hits thousands of clients at once, with GDPR fines up to 4% of global turnover and lasting damage to its image.

## 3. Attack surfaces, scored (Parts 3 and 4)

Likelihood and impact 1–3, then adjusted for detectability: a surface nobody notices ranks higher.

| # | Layer | Surface | First mitigation | L | I | L×I | Detectable? | Priority |
|---|---|---|---|:-:|:-:|:-:|---|---|
| DL-1 | AI model | Every document goes to Anthropic, possibly outside the EU | A lawyer checks that Anthropic's processing agreement (part of its Commercial Terms) covers the EU transfer; retention period set | 3 | 3 | 9 | no | High |
| PI-1 | Data (mailbox) | Forged order with a hidden instruction to change the delivery address | A delivery address that differs from the client's address in SAP/Salesforce always goes to a careful check | 2 | 3 | 6 | no | High |
| TR-1 | Integration | Malicious attachment (Trojan) in the pipeline (my pair's find; classic security, not one of the four AI threats) | Unknown senders go to a person; the script reads only PDFs and images | 2 | 3 | 6 | partly | Medium |
| DL-2 | Integration | Documents and fields stay in the staging table and Azure logs with no deletion period | Fixed retention period, e.g. 90 days (est.) | 3 | 2 | 6 | partly | Medium |
| AC-1 | Interface | Anyone with edit rights on the Teams list can set a row to "approved" | Approve rights only for named reviewers; the log already records user and time | 2 | 3 | 6 | partly | Medium |
| CW-1 | Interface | Rubber stamp: at 300 documents a day, the reviewer approves without reading | Show the source line next to each field; re-check a monthly sample | 2 | 2 | 4 | no | Medium (raised: not detectable) |
| CW-2 | AI model | A wrong field from a Chinese or other non-English document that looks right | Documents in a language the reviewer cannot read go to one who can; corrections tracked per language | 2 | 2 | 4 | no | Medium (raised: not detectable) |
| SA-1 | Governance | Staff paste documents into a free chatbot or translator during an outage or a long queue | AI usage policy naming the approved tool; a fast manual fallback | 2 | 2 | 4 | no | Medium (raised: not detectable) |
| PI-2 | AI model | Prompt extraction through an email | None needed: the prompt holds only a field list, and the answer goes to Teams, never back to the sender | 1 | 1 | 1 | – | Low |

## 4. If I could fix only three

1. **PI-1, the forged delivery address.** The only surface whose loss is invisible and cannot be undone: the cargo is gone before anyone notices. The check runs outside the AI, which is the Chevy lesson: no prompt wording stops it.
2. **TR-1 plus the sender rule.** Unknown senders and new clients go to a person before the automation. One cheap rule also blocks most of PI-1, because a random attacker never reaches the AI.
3. **DL-1, the data flow to Anthropic.** Certain to happen with every document, and closed by a check and a retention decision before the first document. Under GDPR, Northwind stays liable as the controller (Art. 82); Anthropic is liable only if it breaks its own obligations.

**Not in the top three:** CW-1 and CW-2 are largely caught by rules 1 and 2; SA-1 needs a policy, not a system change; AC-1 is traceable in the log and closed by a rights setting at €0; PI-2 is Low because the answer never reaches the attacker.

## 5. Top three: cost and remaining risk (Part 5)

Rates from the Northwind design: developer €63/hr, staff €45/hr (€0.75 a minute); 6,250 documents a month (75,000 a year ÷ 12).

| # | Mitigation | Rough cost | Remaining risk | Worth it? |
|---|---|---|---|---|
| 1. PI-1 | Address compared with SAP/Salesforce master data; a difference goes to a person | Build 8 h × €63 = €504 (est.). Run: 6,250 × 5% (est.) × 2 min × €0.75 = €469 a month, €5,625 a year | L1 × I3 = 3, Low: a hijacked real client mailbox sending a genuine-looking order to a known address | Yes, if it stops one stolen load worth more than €6,129 a year (€504 + €5,625) |
| 2. TR-1 | Sender rule; SPF, DKIM and DMARC set in Microsoft 365; built-in anti-malware scanning, which Microsoft includes and switches on by default for all cloud mailboxes | Build (4 h + 4 h) × €63 = €504 (est.). Run: 20 new senders a month (est.) × 6 min × €0.75 = €90 a month, €1,080 a year. Scanning: €0 | L1 × I3 = 3, Low: a hijacked real client mailbox, or malware the scanner does not yet know | Yes: cheap, and it also blocks most of PI-1 |
| 3. DL-1 | Lawyer checks the existing processing agreement and the EU transfer; retention period for the staging table and logs | Already in the Northwind budget: legal 6 h × €150 = €900. Retention: 2 h × €63 = €126 (est.) | L3 × I1 = 3, Low: the data still goes to Anthropic, lawfully; a breach at Anthropic remains possible | Yes: the cheapest of the three, and already planned |

**Total:** €1,134 one-off (beyond the €900 already budgeted) and about €6,705 a year to run. The weakest numbers are mine: 5% of documents with a changed address and 20 new senders a month (both est.). The address check is 84% of the running cost; at 10% it would be €11,250 a year.

## 6. Worst case and most likely case

**Worst case:** a forged transport order for a high-value load asks the AI to change the delivery address; it arrives from a spoofed client address, the reviewer approves it among 300 documents, and the truck delivers to the attacker. It needs a spoof that passes, a model that obeys and a skimmed approval.

**Most likely case:** nobody attacks. A wrong field from a Chinese document, or a document pasted into a free translator during a busy week, goes through unnoticed and surfaces weeks later at customs or as a client complaint.

## 7. What the live demo showed

The three attacks were covered slide by slide in class on 30 November, as on the course page; nothing differed. My predictions and one-sentence explanations are in the [demo notes](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/jasper-derieuw/evidence/week-09/demo-notes.md).

## Sources

- Anthropic, Commercial Terms of Service, section C (the processing agreement is incorporated by reference): https://www.anthropic.com/legal/commercial-terms
- GDPR Art. 82 (controller and processor liability): https://gdpr-info.eu/art-82-gdpr/
- Microsoft Learn, built-in security for all cloud mailboxes (anti-malware on by default): https://learn.microsoft.com/en-us/defender-office-365/eop-about

---

*AI disclosure: the scores, the top three and their order are mine, worked in class with my pair (the Trojan surface is my pair's); I used Claude to ask the worksheet questions, challenge scores that contradicted my own answers, check the costs against the Northwind design and the sources above, and structure this file.*
