---
week: 10
title: "The AI Act Barely Notices My Classifier. The GDPR Does."
author: "Miraç Yaldızkaya"
beat: "AI in Customer Service for Belgian and Dutch Webshops"
skill: "Regulatory awareness"
date: 2026-12-31
---

It is easy to assume that the EU AI Act is a wall of rules for any AI in customer service. I walked my own classifier through the course decision tree to see how much of the AI Act actually applies to it. The answer surprised me: almost nothing. The real work sits in an older law: the GDPR.

## Walking the decision tree

My tool reads a customer message and picks one of five queues: order status, return, product question, complaint or other. An agent handles every ticket.

- **Prohibited?** No. My tool does label some messages as complaints, which sounds like "emotion recognition". But in the AI Act, an emotion recognition system infers emotions from biometric data, such as a face or a voice. My tool only reads text.
- **High-risk?** No. Annex III lists areas such as employment, education, credit and law enforcement. Sorting webshop messages is not one of them. And even for systems that are on the list, the Digital Omnibus moved the high-risk rules to 2 December 2027.
- **Transparency?** Not yet. Article 50 requires that people are told when they talk directly to an AI, like a chatbot. My tool never talks to the customer. If a shop later lets AI write the replies, this changes immediately.
- **Every AI system:** AI literacy. Since 2 February 2025, any company using AI must make sure its staff understand it. For a shop with four agents, that is a one-hour session: what the tool does, how often it is wrong, and how to correct it.

So my classifier is minimal risk.

## Where the real work is: the GDPR

Customer messages are full of personal data: names, e-mail addresses, order numbers, sometimes a home address. Every message my tool sorts goes to Google's servers. That brings five concrete steps:

1. **A lawful basis.** Handling order questions is part of the contract with the customer; sorting them faster is a legitimate interest. Write it down.
2. **The right contract with Google.** Use the paid API, where prompts are not used to improve Google's products and a data processing addendum applies. The free tier may not even be used for customers in the EEA.
3. **Check where the data goes.** Gemini may process data outside the EU, so the transfer rules must be checked before going live.
4. **Tell customers.** One sentence in the privacy notice: an AI tool sorts your message, a person always handles it.
5. **Send less.** Strip signatures and phone numbers before the text goes to the model. The label does not need them.

There is one GDPR rule I expected to matter but does not: the ban on purely automated decisions. Choosing a queue has no legal effect on the customer, and a person always takes over.

## The insight

The AI Act regulates what the AI does to people. My classifier does very little to people: it only decides who reads the message first. The GDPR regulates what happens to people's data, and my classifier touches the data of every single customer who writes in. For most webshops starting with AI in customer service, the GDPR is the law to get right first.

**Question for webshop owners:** does your privacy notice already say that customer messages may be processed by an AI tool?

---

*Sources: AI Act Service Desk (European Commission), Recital 18 and Article 50, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50 ; European Commission FAQ on Article 50, https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act ; Future of Privacy Forum on the AI Omnibus timeline, https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus ; CMS on AI literacy (Art. 4), https://cms.law/en/cze/legal-updates/compulsory-or-optional-ai-literacy-a-central-component-of-compliance-with-ai-act ; Google Gemini API terms (my Week 7 analysis). I am not a lawyer; this is my own first check.*

*AI disclosure: Claude (Anthropic) helped me find and check the legal sources, walk the decision tree and draft this post.*
