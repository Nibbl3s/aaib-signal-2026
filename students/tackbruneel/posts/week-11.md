---
week: 11
title: "Same Inbox AI, Two Businesses: What Breaks Is Never the Model"
author: "Thor Tack"
beat: "AI Cost Decisions for a One-Person DJ & Events Business"
skill: "Cross-domain transfer"
date: 2026-12-18
---

**Hook:** The AI tool I built for my DJ business reads an inquiry, pulls out the booking details and drafts a reply I check and send. Belgian accounting firms are being sold exactly the same thing. Same model, same "human presses Send". So I ran my ten-skill framework on an accounting firm to see what survives the move. The questions all did. Almost none of the answers did.

**The Framework Application:** I used the course's sector brief (a mid-sized firm: 1,200 client e-mails a day, up to 4,000 before filing deadlines, 12 partners at €180–€250/h) and went looking for the real thing: Titeca and Kantoor Marel (part of PIA Group) in Roeselare, the vendor Karbon, and the profession's regulator, the ITAA.

*Cost* transfers perfectly. My tool costs €0.0047 per inquiry. Theirs, with client-file context, ≈ $0.006 per e-mail, ≈ $2,000 a year for 330,000 e-mails. In both businesses the model is a rounding error and the person checking the output is the real cost.

*Capability* doesn't. My dangerous failure is one field: who brings the decks, wrong in 3 of 40 runs on my own test set. Theirs is the **wrong client**: an e-mail about "the VAT return" from a bookkeeper who serves three companies, and a draft built from the wrong file. That isn't a field you can check with a tick box. It's a confidentiality breach.

*Vendor claims* look familiar. Karbon says it "saves every employee 18.5 hours each week". That's its own user survey, for the whole platform. Only 3 hours of it is e-mail, and nothing I read said where client e-mails are processed.

*Value* is where the sectors split. Their volume is real: saving one minute of a €65 junior per e-mail is ≈ €1,300 a day. But partner time is only worth €200 an hour if it gets billed, and I couldn't find whether Belgian firms bill hourly or a fixed yearly fee. My problem is the opposite: the hour is mine and certainly worth something, but at ≈ 7 inquiries a month there aren't enough of them.

*Market mechanism* nearly didn't apply. Clients choose an accountant through referrals and the ITAA register, and the market is moving through consolidation (PIA reports 96 offices and 13 takeovers in 2025), not AI search. For me, discovery is the open question: AI assistants named me in 0 of 2 runs.

*Lock-in, design, regulation* share a pattern. In both cases the AI Act tier is minimal because a human sends the mail. For me the real legal work is GDPR (≈ €540). For them GDPR is the floor, with professional secrecy, anti-money-laundering rules and an insurer that asks how advice is generated on top of it.

**Sector-Specific Risks (my beat):** A generalist would miss three things. **One-shot events:** a wedding can't be re-run, so a wrong field isn't a delay, it's a no-show (≈ €300 and my name). An accountant can correct a reply tomorrow. **Volume too small to prove anything:** at ≈ 35 DJ inquiries a year I can't show an error rate under 1%. That takes more than a hundred test cases, which I'll never have. **The inquiries aren't where the AI is:** an estimated 2 a month arrive on WhatsApp, Instagram and the phone, which my tool can't read. Counting the inbox overstates the volume.

**The Insight:** What transfers is the set of questions and three answers: the model is cheap, the reviewer is expensive, and the human who presses Send decides the legal tier. What doesn't transfer is which question decides. For the accountant it's confidentiality: can a draft ever contain another client's data? For me it's volume: are there enough inquiries for any of this to pay? The same tool is a clear yes at 1,200 e-mails a day and a "not yet" at 7 inquiries a month. That's why my recommendation stays: build at 15 a month. To advise an accounting firm for real, I'd first need the one thing no website told me: how they bill.

**The Question:** My capstone hangs on one untimed number, 7.5 minutes per inquiry. Before Week 12, I'll time five real ones. Does the answer move my 15-a-month gate?

*AI use: Claude ran the web searches and drafted this post from my Week 11 evidence (`week-11/cross-domain-transfer.md`) and my earlier weeks. The choice of sector and the recommendation are mine. I reviewed it.*
