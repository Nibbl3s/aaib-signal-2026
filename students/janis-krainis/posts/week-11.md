---
week: 11
title: "Same AI, Different Sector: From a Freight Inbox to a Factory Camera"
author: "Janis Krainis"
beat: "AI and Communication Automation in European Freight Forwarding"
skill: "Cross-domain transfer"
date: 2026-12-18
---

# Same AI, Different Sector: From a Freight Inbox to a Factory Camera

### Why transfer matters

My framework grew out of one project, an email extraction tool for Drewes Logistics (my proposal, Drewes has not approved it). This week I used it on a sector I know nothing about, visual quality inspection in manufacturing, and then brought it back to freight. If you copy the answers from one sector into another, you get confident answers that are wrong.

### The framework on freight and on the factory

| Skill | Freight email tool (my beat) | Factory camera (new sector) |
|---|---|---|
| Cost | €0.000127 per completed Gemini response (course price snapshot) | Camera, lighting, edge PC and integration. My assumption: €55,000 one-off |
| Capability | 18 of 18 returned outputs correct, on 10 synthetic emails, 2 runs, in-sample | Niko says 72% fewer false rejects. No baseline or sample size given |
| Vendor claims | I check "it works" against my own test set | Unilin's page says "significant increase in yield" and gives no number |
| Value | Review minutes saved. One vendor puts a whole manual quote at about 45 minutes, with no method given | Scrap avoided plus bad parts caught. My scenario: €63,720 a year |
| Lock-in | Prompt and test set stay with me | Labelled images and trained models sit on the vendor's platform |
| Attack surface | Outsiders write the text. Qwen followed an injected "weight is 50 kg" | No text input, so injection mostly goes away. Poisoned training images remain |
| Regulation | AI Act low-risk, GDPR for names and phone numbers | Low-risk unless the AI is a safety component. Machinery Regulation 2023/1230 applies from 20 January 2027 |

The questions were the same for cost, capability, vendor claims, lock-in and attack surface. The answers were different. In freight the model costs almost nothing, so the review time is the real cost. In the factory the cost is a licence and hardware, and the whole business case rests on one vendor number. If the vendor's 72% holds, my scenario pays back in about 1.2 years (€55,000 / €45,560 net per year). If the real figure is 36%, it takes about 4 years (€55,000 / €13,700). One unverified claim moves the payback by almost three years.

Error cost differs too, and freight is the riskier one. In the factory an error is one part. A bad part shipped costs €20 in my scenario and a good part thrown away costs €0.50, so the design follows the €20 one. In freight one wrong email can send a whole shipment wrong, so a single error hits many items at once. That is why my design keeps a person on every output.

### Sector-specific risks in freight

1. **Customs and dangerous-goods liability.** If the model guesses a customs code, the result can be a fine or held cargo. A generalist sees email extraction. A forwarder sees a legal declaration that a licensed person has to check.
2. **Open, multilingual input.** Anyone can write the email, so the input is also the attack channel. Input 9 in my test showed a quieter problem: a rerouted shipment lost its supplier context.
3. **Operations that keep running.** If the cloud model fails, the freight still moves. Gemini failed 2 of 20 V3 attempts (one timeout, one 503), so a manual fallback has to be in the design. Limits are a problem as well. Gemini limits apply per project, in requests per minute, tokens per minute and requests per day, and Google says they are not guaranteed. The free tier is also marked as used to improve Google's products, so real customer emails can only go through a paid account.

### The insight

The questions transfer. So does one habit: find the number the conclusion depends on and ask for its baseline and sample size. My 90% and Niko's 72% both fail that test. What does not transfer is the weight of each risk, meaning the regulation, the cost of an error and what the vendor is selling. Before advising in a new sector I would need to learn its cost of error and who signs off. My factory work is desk research, so I expect someone on a production line to correct my idea of what counts as a defect.

### My question

How much of my freight design would survive a real forwarder's customs workflow? For the capstone I want to test that with someone at Drewes before Week 13.

### Sources

- [Niko and Robovision case, Delaware](https://www.delaware.pro/en-lu/stories/niko-switches-to-ai-driven-quality-control-with-ro)
- [Unilin and Robovision case](https://robovision.ai/case-study/unilin-group-defect-detection-with-ai)
- [Baker McKenzie: Machinery Regulation 2023/1230](https://www.bakermckenzie.com/en/insights/machinery-regulation), read 18 December 2026
- [Orrick: AI Omnibus finalised](https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes), read 18 December 2026
- [Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) and [pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [FRAI on email-to-quote automation](https://www.frai.global/blog/email-to-quote-automation-freight-forwarders), a vendor blog
- [Week 11 course page](https://advanced-ai-in-business.vercel.app/week/11), my [Week 8](week-08.md) and [Week 9](week-09.md) posts, and my [Build log](../build/log.md)
