---
week: 11
title: "Hotel AI still needs someone who knows the rules"
author: "Bentil Benoah Boakye"
beat: "AI in ERP and Business Process Automation"
skill: "Cross-domain transfer"
date: 2026-12-21
---

A guest asks if they can park at the hotel. Easy question, right?

At [Pillows Reylof in Ghent](https://www.pillowshotels.com/ghent/contact/), the hotel lists self-parking at €45 for 24 hours, subject to availability. I wouldn’t use that answer for another property, even if the guest asked exactly the same question.

I chose hospitality for my individual catch-up because I thought AI could answer most guest questions by itself. Now I’d check how much work staff still have to do and whether the system knows each hotel’s rules.

## What counts as a good answer?

[Martin’s Hotels](https://martinshotels.com/en/) lists twelve hotels across Belgium. [Pillows Reylof](https://www.pillowshotels.com/ghent/) has 156 rooms and suites in one property. I used their public information as examples. I don’t know which AI systems either company uses.

[HiJiffy](https://www.hijiffy.com/) advertises automation of up to 90% of guest conversations. I’d want to see which questions they counted. If a guest gets the wrong parking price instantly, that conversation could still count as automated.

Checking accuracy was the hardest part for me. I don’t know all the local policies. I’d let AI handle basic questions with an approved answer. Complaints, refunds and allergy requests should go to staff. Wrong allergy advice could hurt someone.

## What one minute costs

The [course case](https://advanced-ai-in-business.vercel.app/resources/week-11-sector-scenarios.md) describes 40 hotels receiving 6,000 messages a day. I estimated one minute to review an enquiry until we can test it. If staff checked everything, that would take **100 hours a day** across the chain.

Even checking one in ten would take ten hours daily. At an assumed €30 an hour, that’s €109,500 a year, already above the €90,000 operating budget. I’d ask staff how often they actually have to step in before recommending a rollout.

## Back to my Odoo project

My beat is AI in ERP and business process automation. In my proposed wholesale workflow, Odoo would show staff a suggested category for each enquiry. Here’s how I’d apply the same ten questions.

| Check | What I’d look for in Odoo |
|---|---|
| Cost | Include hardware, integration and every minute staff spend checking the label. My Week 8 model assumed 15 seconds per review. |
| Capability | The local classifier got 17/20 on ten synthetic enquiries tested twice. I’d try fresh cases in each language before trusting it. |
| Vendor claims | Ask for results on payment problems separately. A high average can hide a repeated mistake. |
| Value | Time a person and the assisted workflow on the same enquiries. Count incorrect labels in both. |
| Customer access | Hotels depend partly on booking platforms. For ERP, Odoo appeared in both of my Week 5 AI recommendation checks. Two searches tell me very little about wider visibility. |
| Scale | At ten times the volume, I’d expect checking and corrections to grow most. Local hardware might also need upgrading. |
| Lock-in | Keep the prompts, categories and tests. Price the work to reconnect a replacement to Odoo’s ticket fields. |
| Design | Run a small supervised pilot. Let staff change any label and keep refund decisions with the person in charge. |
| Security | A Week 9 email instruction disrupted my classifier. A customer’s message should never give the model access to accounting actions. |
| Regulation | Check what the tool can decide and which personal data it sees. Hotel allergy messages may also reveal [protected health information](https://www.edpb.europa.eu/sme/learn-the-basics/data-protection-basics_en). |

## Three risks I’d flag to a manager

**Payment problems can disappear into the wrong queue.** My duplicate-payment enquiry came back as Order Status both times. Someone needs to read the original message even when the suggested label looks normal.

**Customer data can travel too far.** A support ticket might include an invoice or payment reference. I’d limit which fields reach the classifier and who can open the original record.

**Staff might stop checking.** Approving a suggestion takes a second. Spotting that the customer paid twice takes attention. My local experiment tells me nothing about how often a busy employee would catch that error.

I’d use the same three checks in both sectors. Was the answer correct? Did the whole process save time? Did risky requests reach a person?

I haven’t connected the model to Odoo yet. Before expanding, I’d want to know whether the supervised pilot beats manual sorting on **both time and mistakes**.

[Week 8 cost model](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/bentil-benoah/build/week-08/belsupply-costs.md) · [Test results](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/bentil-benoah/build/week-08/checkpoint-summary.md) · [Week 9 evidence](https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/bentil-benoah/build/week-09/evidence.md)

**AI assistance** · Codex helped research sources, calculate review costs, suggest migration checks and organise and edit my reflections.
