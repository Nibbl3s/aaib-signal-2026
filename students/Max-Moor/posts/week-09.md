---
week: 9
title: "How Could an AI Quote Tool at O&D 3D Be Attacked? Eight Surfaces, and a Promise I Got Wrong"
author: "Max"
beat: "How can AI automation transform the workflow of a digital manufacturing company?"
skill: "Attack surface thinking"
date: 2026-11-30
---

A customer typed one sentence into a car dealer's chatbot and walked away with a "legally binding" offer of $1. In digital manufacturing the stakes per incident are smaller, but the pattern is the same: customers send free text, and a tool reads it. This week I attacked my own design.

## The Architecture
O&D Impression 3D (Welkenraedt, about 12 quote requests a month) uses a Wix form that sends each request by webhook to a 60-line Google Apps Script. The script removes name, email and phone, calls gemini-3.5-flash-lite, checks the JSON and writes one row in a Google Sheet. The AI reads free text and fills five fields. It never prices and never writes to the customer. A partner checks every row. This is the Week 8 design, unchanged.

## The Attack Surfaces
**[PI]** The form is public, so the customer writes part of the prompt every time the tool runs. I hid an instruction inside a real request (a fake quantity of 500 and an "agreed price"). The model ignored it, but that was one run on Claude, and the design runs on Gemini, where I have not tested. Anyone who finds the webhook URL can also skip the form.

**[DL]** My script removes the name, email and phone fields. It does not remove a name or a number typed inside the message, and on Google's free tier prompts may be read by human reviewers. In Week 8 I wrote "No personal data leaves the shop". That was too strong.

**[SA]** Nothing says what a partner may paste into a public AI tool. I did it myself: for my Build I ran 13 real requests, with the names replaced, in claude.ai.

**[CW]** The model can return a wrong field in a valid format. On Gemini my first prompt got 3 and 4 of 13 inputs fully right. The second got 12 of 13 on Claude, but I tuned it on those same inputs. No AI text reaches a customer, so the Air Canada case cannot happen directly. But a wrong quantity read by a tired partner becomes a wrong quote, and a quote is a promise.

I scored eight surfaces on likelihood, impact and whether anyone would notice. The top three are the personal data, the missing paste rule and the form text.

## Worst Case and Most Likely Case
The worst case: someone plants a fake "agreed price" through the form, a busy partner quotes it, and O&D must either honour it or refuse in public, with a screenshot. It needs the human check to fail, so I think it is rare.

The most likely case is much more ordinary, and it is almost certain: customers write names and phone numbers in the message body, and every one of those messages goes to Google with no review. That is not an attack. It is how the design works today.

## The Question
The first thing I would fix as CISO is the personal data in the message body: about 2 hours, €92 (est.). But my top three fixes together cost about €253 (est.), on a tool that already loses €175 a year. At that point, is the right security decision not to build the tool at all?

*AI use: Claude helped draft and structure this post; the attacks, the tests and the figures are mine, and I checked the figures against my own files.*
