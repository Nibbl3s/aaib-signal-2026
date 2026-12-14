---
week: 10
title: "My Gut Said High-Risk. The AI Act Barely Notices Me. GDPR Already Does."
author: "Thor Tack"
beat: "AI Cost Decisions for a One-Person DJ & Events Business"
skill: "Regulatory reasoning"
date: 2026-12-13
---

**Hook:** When I asked myself whether the AI tool for my own studio was high-risk under the EU AI Act, my gut said yes. It touches clients and prices. My gut was wrong. That's not good news. The small business that relaxes because the AI Act doesn't apply has walked straight past the law that does.

**The Use Case:** The system from Signal posts 8 and 9: Thorax Studio, my one-person web and DJ studio, about 7 inquiries a month. Claude Haiku 4.5 reads each inquiry (form, e-mail, DJ booking form), extracts the booking fields and drafts a Dutch reply. Code adds the price from my own table, and the draft waits in Gmail until I press Send. It affects private clients planning a wedding or a sweet 16, and small businesses.

**The Classification:** I walked the decision tree, every step.

*Step 1, prohibited?* No. It scores events, not people, so there's no social scoring. It reads text, so there's no emotion recognition or biometric categorisation. It never talks to the client, so it can't manipulate anyone. The bans apply to every deployer; none is triggered.

*Step 2, Annex III?* No category fits. Employment (point 4): clients hire me, the tool selects no workers. Essential services (point 5): a DJ set isn't credit or insurance. Biometrics (point 1): text only.

*Step 3, Annex I?* Not a safety component of a regulated product.

*Step 4, does it interact with people?* It processes personal data and generates text, but the client never deals with the AI. They deal with a mail I've read and sent. So Article 50's "tell people it's an AI" duty doesn't apply as long as I stay in between.

**Minimal risk.** The only AI Act duty that clearly applies is AI literacy: knowing how my tool fails, which my Build measured: gear error 3/40.

**The GDPR Overlap:** This is the real work. Inquiries carry names, home addresses and family events, sometimes of minors. Answering them is lawful under GDPR Article 6(1)(b): steps at the client's request before a contract. Article 22 doesn't apply because I decide and send every quote. But three things my Week 9 security review scored "medium" are **legal duties today**: a processor contract with Anthropic, a lawful transfer to the US, and a retention limit on my log sheet. Worse: me pasting a client's WhatsApp into a free chatbot, with no contract at all. And my own "anonymised" test inputs in a public repo still held a client's billing address, and dates plus venues a neighbour could recognise. Pseudonymised, not anonymous. I've redacted what the test doesn't need.

**The Timeline and Cost:** No 2 December 2027 high-risk deadline to count back from. GDPR has applied since 2018, so my deadline is the first real inquiry through the system. I only build it at 15 inquiries a month (about June 2027), so the compliance work goes first: privacy notice, record of processing, provider contract check, stripping phone numbers before the API call, 90-day log deletion and a sanctioned path for WhatsApp. **≈ 9 hours, €540 of my time**, against €95–240K had it been high-risk. One uncertainty: whether an AI draft I send myself counts as "interacting directly". I keep a disclosure line in config, off, ready.

**The Insight:** For a one-person business the AI Act question takes an hour, and the answer is usually "minimal". The expensive mistake isn't misclassifying. It's stopping there. And my choice not to tell clients AI drafted the mail is only lawful because a human sends it. Remove me, and the tier and the duties change.

*AI use: Claude walked the decision tree with me, checked the dates against sources and drafted this post from my Week 10 evidence (`week-10/regulatory-reasoning.md`). The first guess, the test-set choice and the no-disclosure decision are mine. I reviewed it.*
