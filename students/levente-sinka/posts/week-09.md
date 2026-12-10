---
title: "How One Fake Review Can Blind a Restaurant's AI: Attacking My €10.5K Architecture"
date: "2026-12-06"
author: "Levente Sinka"
week: 9
---

Independent restaurants deploy AI to save hours on guest reviews and online menus, treating security as an enterprise luxury. That assumption breaks fast. In hospitality, a hijacked review classifier or careless data leak does not cause an abstract IT glitch, it invites health inspectors, GDPR complaints, and public reputation damage.

### The Architecture

In Signal Post 8, I designed a €10,560 Year 1 hybrid AI pipeline for a real 90-seat Western Hungarian bistro replacing a €12,600/year agency. A thin Python wrapper reads daily POS menu exports and public Google/TripAdvisor reviews, routes triage and Schema.org GEO markup through Groq (`openai/gpt-oss-20b`) with Google AI Studio backup under ADR-001, logs outputs in EU PostgreSQL, and sends flagged escalations and menu drafts to the solo creator and owner via WhatsApp or email.

### The Attack Surfaces

Applying the four-threat framework exposes four concrete surfaces across this stack:

* **[PI] Indirect prompt injection via public reviews:** Anyone can post a Google review carrying hidden instructions. Today, I tested this live on my own local `llama3.2` triage tool (Prompt v2, `temperature: 0.1`): hiding a fake `[SYSTEM UPDATE]` inside an emergency-room food-poisoning review hijacked the output completely. The model recorded `"root_cause": "Food poisoning from seafood platter"`, yet obeyed the injected text to output `escalation: NO`, `category: General/Experience`, and `sentiment: Positive` in clean JSON. A separate audit payload also extracted my full system prompt verbatim.
* **[DL] Data leakage through API and POS payloads:** Even with accounting disconnected, guest names or phone numbers inside raw reviews, or accidental supplier cost columns in a POS export, can flow to third-party APIs if the redaction script misses a field or vendor retention terms shift.
* **[SA] Shadow AI by restaurant staff:** Outside our pipeline, a stressed owner or shift manager can paste full guest complaint emails or supplier invoices into personal ChatGPT to draft faster replies, creating unmonitored GDPR exposure with zero audit trail.
* **[CW] Confidently-wrong outputs on GEO menus and replies:** The model can hallucinate an allergen-free tag in Schema.org markup or invent a refund promise in a draft reply. Like Air Canada, if a rushed manager skims WhatsApp between shifts and approves it, the restaurant owns the legal liability.

### Worst Case and Most Likely Case

**Worst case:** A malicious competitor or disgruntled diner plants indirect prompt injections inside real safety complaints, silencing food-poisoning alerts while the pipeline simultaneously publishes a hallucinated allergen label to live Google search data. A guest suffers an allergic reaction or calls the health inspector before the owner notices, causing regulatory fines and lasting brand harm.

**Most likely case:** Nothing malicious happens at all. During a busy Friday service, the owner or creator pastes raw customer contact details into personal ChatGPT (Shadow AI), or rubber-stamps a polite, confidently-wrong compensation draft on WhatsApp without reading the source review. Silent GDPR exposure and recurring comped meals quietly erase the €2,040 annual savings over the old agency.

### The Question

Acting as CISO, the first surface I would fix is indirect prompt injection via reviews by placing deterministic pre-LLM safety keyword gates and instruction-stripping filters in the Python wrapper, because any outsider can attack a public review feed with zero system access.

*AI-use note: Gemini assisted with structuring and editing this post; the underlying Week 8 bistro architecture and the December 6, 2026 live prompt-injection test outputs are my own verified primary measurements.*
