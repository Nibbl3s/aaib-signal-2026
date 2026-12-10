---
week: 9
title: Attacking My Own Publishing Gatekeeper: Security Surfaces Inside Standaard Uitgeverij’s Copyediting Workflow
author: Luna Van der Heyden
beat: Algorithmic Homogenization: The Commercial and Brand Toll of AI Editing Tools in Trade Publishing
skill: Threat Classification, Attack-Surface Mapping, and Adversarial Testing
date: 2026-12-04
---


# Signal Post 9: Attacking My Own Publishing Gatekeeper — Security Surfaces Inside Standaard Uitgeverij’s Copyediting Workflow

When an AI editorial tool sits inside a commercial publishing house, a security breach doesn’t just crash software—it damages author trust, leaks unpublished manuscripts, and flattens the distinct literary voices that give a publisher its market identity. If an attacker or misconfigured workflow corrupts edits or exposes pre-publication drafts, the house faces delayed releases, broken contracts, and costly manual rework.

## The Architecture

In my Week 8 design for **Standaard Uitgeverij** (100 books/year baseline, scaling to 700), a Python/n8n workflow on an EU server pulls ~6,000-word manuscript chunks and a rolling JSON style sheet from SharePoint, strips author PII, and sends the chunk via a provider-agnostic API to `gemini-3.1-flash-lite` running my voice-preserving copyediting gatekeeper. The gatekeeper screens for injection and synthetic prose clusters, logs surgical 1-word/1-punctuation fixes, and sends `PASS / REVISE / UNSURE` reports to human editors in Word/Teams while logging audit metadata in EU PostgreSQL.

## The Attack Surfaces

* **`[PI]` Prompt Injection:** Every manuscript chunk read from SharePoint is untrusted external text. In my Week 9 Build tests on the gatekeeper, direct overrides (`BANANA`) and prompt-extraction attempts failed, but an embedded bracketed directive inside prose partially slipped through in Round 2—logging an `Injection` query despite the rule to isolate it in Section 2 only. Unbounded `MANUSCRIPT: {{text}}` inputs also risk fake header injection (`STYLE SHEET:`) or poisoning the rolling style sheet between chapters.
* **`[DL]` Data Leakage:** Even with PII stripping and EU zero-retention API settings, full pre-publication book chapters travel across SharePoint Graph API, the n8n middleware, the external LLM API, and EU PostgreSQL audit logs. Misconfigured API retention toggles or overly broad PostgreSQL/Power BI log access could expose unreleased manuscripts.
* **`[SA]` Shadow AI:** Editors under tight seasonal deadlines may bypass the official Word/Teams gatekeeper and paste sensitive chapter drafts into personal ChatGPT or Copilot tabs to speed up rewrites—completely bypassing PII redaction, EU residency, and voice-preservation controls.
* **`[CW]` Confidently-Wrong Outputs:** My Week 8 baseline already measured an **18.75% strict error/drift rate** (including F2 fabricated quotes like `"out-loud"` and F1 rule overrides on Dutch punctuation), while Week 9 tests showed out-of-scope inputs receiving false `PASS` verdicts. Under peak load (700 books/year), a tired editor skimming Teams cards can rubber-stamp a hallucinated edit into print.

## Worst Case and Most Likely Case

**Worst Case:** A coordinated indirect injection hidden inside a high-profile pre-release manuscript bypasses delimiter boundaries, poisons the rolling JSON style sheet across eight chapters, and pairs with unverified API retention to leak an unreleased bestseller—forcing an emergency print recall and severe reputational fallout with authors and agents.

**Most Likely Case:** Everyday friction—not a movie-style hacker. Busy editors facing 700 books a year will either rubber-stamp subtle `[CW]` mechanical or quote-drift errors on `REVISE` reports, or paste tricky passages into unapproved `[SA]` public AI tools to save minutes, quietly eroding both voice consistency and manuscript confidentiality.

## The Question

If I were CISO at Standaard Uitgeverij, I would first lock down the **`<MANUSCRIPT_DATA>` input boundary and strict output schema validation** in the n8n middleware—stripping meta-directives, removing `Injection` from `Queries`, and enforcing an `OUT_OF_SCOPE` verdict—because untrusted manuscript text enters the pipeline on every single run and directly governs what editors trust and approve.
