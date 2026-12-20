---
week: 11
title: "A Hotel Chatbot and My Fact-Checker Fail the Same Way. Only One of Them Has a Partner Who Signs"
author: "Kirill Kyryllov"
beat: "The Fake Analyst: When AI-Generated Business Reports Get It Wrong"
skill: "Cross-domain transfer"
date: 2026-12-20
---

Ask a hotel chatbot whether you can bring your dog to the Bruges property, and the honest answer
is often "nobody wrote that down", which is my beat's problem in another building. I ran my ten
evaluation questions on the course's hotel scenario (40 properties, 6,000 guest messages a day),
then turned them back on the accounting firm I have studied for ten weeks. The questions
travelled; half the answers did not.

## The Framework Application

**What stayed the same.** Tokens are a rounding error in both places. My claim check costs
€0.000142 per claim (measured, Week 8); the hotel's replies would cost about €1,460 a year,
roughly 1.6% of a €90,000 budget (my estimate). In both, the error rate decides the case: my
mistakes cost about 3,900 times my token bill (Week 6).

Vendors also behave the same. HiJiffy, a guest-messaging platform, advertises that its AI
handles "up to 90%" of conversations, and in a later article calls 90% the "average". Its case studies give KING's Hotels 88.4% automation and
GHT Hotels 89%. Competitors sell "80% of requests" (Quicktext) and "23x ROI" (Asksuite). None says how
many automated answers were wrong. Dataiku did the same with
"up to 99%" in Week 3. The number a buyer needs is the one left out.

The design transferred almost one to one. My checker has three labels: Needs verification, Safe
to trust, Insufficient context. A sensible hotel bot has three routes: answer from the
property's policies, hand anything about money, allergies or accessibility to staff, and say "I'll
check with the front desk" when nothing is written down. HiJiffy claims its AI "does not guess"
outside verified knowledge. That is my third label, sold as a feature. The regulatory tier
matched too: both are low-risk with transparency duties under the AI Act.

**What changed.** Who reads the output first. My tool's misses, risky claims marked "Safe to
trust", still pass a consultant and a partner. The hotel bot writes straight to the guest, and
in *Moffatt v. Air Canada* (2024) a Canadian tribunal held the airline liable for its chatbot's
wrong answer. Who controls customers
changed as well: in Week 5 an AI assistant invented a Ghent firm's rating, while hotels are gated
by booking platforms that rank on response time. Lock-in reversed: my tool scores 5/15 and can
switch models in one line (Week 7); a hotel's knowledge base and five channel integrations sit
with the vendor (10/15, my estimate). The law also adds load: an allergy request is health data
under GDPR Article 9, and allergen and consumer rules apply on top of the AI Act.

## Sector-Specific Risks

What would a hotel expert miss in my beat? Each of these sits in the transfer brief, and none
of them showed up in the hotel at all.

1. **The signature.** A partner signs the report, so an AI error becomes the firm's professional
   advice. A hotel pays a refund; an accounting firm can pay with a client's fine and its
   insurance terms. The course's accounting scenario notes that the insurer already asks how
   advice is generated.
2. **Claims without numbers.** My checker flags figures, names and citations. "The client
   qualifies for the reduced regime" has none, so it passes as "Safe to trust" (Week 9). In
   accounting the conclusion sentence is often the riskiest line in the report.
3. **Deadline peaks.** Hotels peak every evening and can staff for it. Accounting firms peak
   before filing deadlines: the course's accounting scenario goes from 1,200 to 4,000 emails a
   day. That is exactly when tired consultants initial flags without reading them.

## The Insight

The universal part is the shape of the problem: price the error, distrust the automation rate,
and give the AI a way to say "I don't know". The sector-specific part is everything that decides
the answer: who reads the output, who pays for a mistake, and when people are too busy to check.
To advise a hotel chain I would have to learn how local policies are captured and kept current,
and what a front-office manager decides case by case. I suspect many "missing" policies are
judgement calls, not facts, which no knowledge base fixes. The framework told me what to ask. It
did not give me a single answer for free.

## The Question

My capstone asks whether Vandermeer should require an automated check before sign-off, but the
hotel made me ask what that check should do at 4,000 emails a day. How do I size a control for the
busiest week of the year rather than the average one?

---

**Sources** (all vendor pages are vendor-published, not independently audited):
HiJiffy [homepage](https://www.hijiffy.com/) (27 Jan 2026) and
[article](https://www.hijiffy.com/resources/articles/10-ways-hijiffy-ai-supports-hotel-teams) (3 Sep 2026) ·
[KING's Hotels case study](https://www.hospitalitynet.org/casestudy/4129511/kings-hotels-improve-guest-communications-with-hijiffy-reaching-91-whatsapp-automation)
(Hospitality Net, 30 Oct 2025, data Jan–May 2025) ·
[GHT Hotels success story](https://www.hijiffy.com/success-stories/ght-hotels) (HiJiffy, 3 Jul 2025, data 2024) ·
[Asksuite](https://www.asksuite.com) · [Quicktext via Mews](https://www.mews.com/en/blog/quicktext) ·
Moffatt v. Air Canada, 2024 BCCRT 149 ([CBC, Feb 2024](https://www.cbc.ca/news/canada/british-columbia/air-canada-chatbot-lawsuit-1.7116416))

*Evidence: [sector lab](../evidence/week-11-sector-lab.md) ·
[transfer brief](../evidence/week-11-transfer-brief.md) ·
[Week 11 evidence](../evidence/week-11-evidence.md)*
