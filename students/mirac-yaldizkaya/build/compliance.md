# Compliance check: AI Act and GDPR for my classifier (Week 10)

*Written 31 December 2026. I am not a lawyer; this is a first check, not legal advice. Nestwerk is a realistic composite webshop.*

## 1. EU AI Act: which risk tier?

I walked the course decision tree for my classifier (sorts customer messages into five queues on Gemini 3.1 Flash-Lite; an agent handles every ticket).

| Step | Question | Answer for my classifier | Why |
|---|---|---|---|
| 1 | Is it an AI system? | Yes | It uses a language model to infer a category from text. |
| 2 | Prohibited practice (Art. 5)? | No | No manipulation, social scoring or biometrics. It labels a message as a complaint, but that is not "emotion recognition" in the AI Act sense: that definition requires biometric data (face, voice), and my tool only reads text. |
| 3 | High-risk, Annex III? | No | Annex III covers areas such as employment, education, credit, critical infrastructure and law enforcement. Routing webshop messages is not on the list. |
| 4 | High-risk, Annex I (product safety)? | No | It is not a safety part of a regulated product. |
| 5 | Transparency duty (Art. 50)? | No, for now | Art. 50(1) is about AI that talks directly to people (chatbots). My tool never talks to the customer; an agent answers. If Nestwerk later lets AI write the replies, this changes. |
| 6 | Obligations for every AI system? | Yes: AI literacy (Art. 4) | Applies since 2 February 2025 to all providers and deployers, whatever the risk tier. |

**Result: minimal risk.** The only AI Act duty is AI literacy: Nestwerk must make sure its 4 agents understand what the tool does.

**Who is who:** Google is the provider of the general-purpose model. Nestwerk uses the system (deployer). Because Nestwerk builds its own small system on top of Gemini, it may also count as the provider of that system; for a minimal-risk system this adds no extra duties.

**Timeline (Digital Omnibus):** high-risk rules apply from 2 December 2027 (Annex III) and 2 August 2028 (Annex I). This does not affect my classifier, but it matters if Nestwerk ever uses AI for something on the Annex III list (for example screening job applicants).

**Action (AI literacy, about 1 hour):** a short session for the 4 agents: what the tool does, that it is wrong on about 3 in 10 test messages, how the "change label" button works, and which messages always go to a person.

## 2. GDPR: personal data in customer messages

| GDPR point | Applies? | What Nestwerk does |
|---|---|---|
| Personal data | Yes | Messages contain names, e-mail addresses, order numbers, sometimes addresses. Only the message text is sent to the model. |
| Lawful basis (Art. 6) | Yes | Handling customer questions about orders is part of the contract (Art. 6(1)(b)); sorting them faster is a legitimate interest (Art. 6(1)(f)). Write down the reasoning. |
| Special categories (Art. 9) | Possible, by accident | A customer may mention health ("I was in hospital, so I missed the delivery"). The tool does not look for this, stores nothing extra and only returns a label. |
| Automated decisions (Art. 22) | No | Choosing a queue is not a decision with legal or similarly significant effects, and a person handles every ticket. |
| Processor (Art. 28) | Yes | Google processes the messages. Use the paid API: its data terms say prompts are not used to improve Google's products, and a data processing addendum applies (Google terms, Week 7). |
| Data outside the EU | To check | Gemini may process data outside the EU. Check the transfer rules in Google's data processing terms before going live. |
| Informing customers (Art. 13) | Yes | Add one sentence to the privacy notice: "We use an AI tool to sort your message to the right team; a person always handles it." |
| Data subject rights | Yes | Requests to see or delete personal data always go to a person (already in my governance rule). |
| DPIA (Art. 35) | Probably not | No large-scale special-category data and no decisions with significant effects. Write down why. |

**Extra step (data minimisation):** remove e-mail signatures and phone numbers from the text before it goes to Gemini. The label does not need them.

## 3. Personal data in my own test set

I checked all 14 test messages. They contain no names, e-mail addresses or real customer data; I wrote them myself. Only message #1 has an order number (#48213), which is made up. #13 asks for an invoice with a VAT number but contains no number.

**What this means:** my test set is safe to share in a public repository. But it is cleaner than real traffic: real messages have names, signatures and addresses. Before the pilot, I should test whether that extra text changes the labels.

## Sources

- AI Act Service Desk (European Commission), Recital 18 and Article 50: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50
- European Commission, FAQ on Article 50 transparency obligations: https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act
- Digital Omnibus dates: Future of Privacy Forum, https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus
- AI literacy (Art. 4) from 2 February 2025: CMS, https://cms.law/en/cze/legal-updates/compulsory-or-optional-ai-literacy-a-central-component-of-compliance-with-ai-act
- Google Gemini API terms: my Week 7 lock-in analysis.
