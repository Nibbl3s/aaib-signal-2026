---
week: 8
title: "Bol Routes Customer Questions With Rules. Should a Small Webshop Use AI?"
author: "Miraç Yaldızkaya"
beat: "AI in Customer Service for Belgian and Dutch Webshops"
skill: "Design defense"
date: 2026-12-31
---

The biggest webshop in the Netherlands built a system to send customer questions to the right place. According to the public description, it does not use a language model to make that choice. That surprised me, because my own Build does exactly that job with one.

## Two real designs

**bol.** Together with the data consultancy Xomnia, bol built a web service that helps customers find out whether bol or one of its selling partners should answer their question, so they do not have to contact customer service first. The public case description names the parts: Kotlin on the Java Spring framework, Google Cloud on Kubernetes, PostgreSQL for the chat state and BigQuery for analytics. The logic is a custom finite state machine: fixed steps that choose the next action from what the customer clicked or typed and from data in other bol systems. The description mentions no machine learning model and gives no results.

**Coolblue.** On its contact page, Coolblue's digital assistant answers first. It also says two things out loud: that it can sometimes make mistakes like a person, and that it will put you in contact with an expert if it cannot help.

Neither company publishes accuracy numbers, so I cannot compare their quality. But both designs show what a serious webshop cares about: a clear route to the right person, and an honest exit when the machine is not sure.

## Five layers for one small shop

For my capstone I designed the same kind of system for Nestwerk, a small home-decor webshop in Ghent (a realistic composite) with 4 support agents and about 6,000 messages a month. I used the course's five layers and gave each one a price:

1. **Data:** messages from the contact form and e-mail in Dutch, French and English. They contain names, e-mail addresses and order numbers, so the GDPR applies. Cost: €0 extra.
2. **Model:** Gemini 3.1 Flash-Lite with my prompt v2, on the paid API, because Google's free tier may not be used for users in the EEA. Cost: about €0.63 a month, measured with real tokens (about 439 in and 3 out per message).
3. **Integration:** the helpdesk sends each new ticket to the model and puts it in the queue of the returned label. Cost: €50 a month maintenance plus about €3,000 setup (estimate).
4. **Interface:** the agent sees the label and can change it with one click. Every click counts as an AI error, so the shop measures accuracy for free.
5. **Governance:** one hour a week of spot checks (€143 a month). Complaints, injury, legal threats and requests to delete personal data always go to a person first.

Total: about €194 a month. If the model goes down, tickets land in one general queue and agents sort by hand, as today. That costs about €110 a day in agent time, but nothing gets lost.

## What my own test says

I ran my 14 test messages twice on Gemini with both prompt versions. Both scored 10 of 14 (71%). Version 2 fixed one complaint but broke one return. My break-even is 69%, so the margin is two points. I also timed myself fixing wrong labels: about 15 seconds per message to spot a wrong label and pick the right one. At 71%, the case breaks at about 2.3 minutes per error, so the real fix time in a helpdesk decides everything.

## The insight

The interesting layer is not the model. Bol's design suggests that routing can work with plain rules when the customer clicks through steps. My model adds value only where rules cannot reach: free-text e-mails where nobody chose a category. That makes layer 4, the one-click correction, the most important part of my design. It is the safety net, and it produces the accuracy number that tells the shop whether to keep paying for layer 2.

So my design is not "AI instead of rules". It is a dropdown for the form, the model for e-mails, and a person behind both.

**Question for webshop owners:** do your customers mostly write through your contact form, or by plain e-mail? The answer decides whether you need a model at all.

---

*Sources: Xomnia, "Automating the customer journey" (bol case), https://xomnia.com/automating-the-customer-journey/ ; Coolblue digital assistant, https://coolblue.de/en/customer-service/contact-us (both read on 31 December 2026). Numbers for Nestwerk come from my own Build log (Runs 4 and 5) and my Week 4 and Week 6 calculations.*

*AI disclosure: Claude (Anthropic) helped me find the public sources, check my numbers against earlier weeks and draft this post. The test results and timing test are my own.*
