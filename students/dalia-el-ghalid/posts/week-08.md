# Scaling an AI Study Coach for 100 IBM Students: €12,000 Budget & Honest ROI

Most student-facing AI pilots fail at scale not because API tokens are expensive, but because teams ignore human verification hours and mistake student time saved for institutional budget savings. For **Arteveldehogeschool’s 100-student International Business Management (IBM) cohort**, deploying a **Lecture-to-Exam Cheat Sheet Generator** across 6 core courses (12 weeks × 30 slides per deck = 2,160 slides/semester) requires separating real school-paid costs from student productivity gains.

## 5-Layer Integration Architecture

1. **Data Layer:** Lecturers upload PDF/PPTX decks to Canvas; a read-only SQL view checks IBM cohort enrollment, while a Python (`PyMuPDF`) worker strips student PII before inference.
2. **AI Model Layer:** **Gemini Flash-class API** (via EU endpoint) extracts structured definitions and flags unverified terms as `[NOT IN SLIDES — VERIFY IN CLASS]`, backed by a deterministic keyword-extractor fallback during API outages.
3. **Integration Layer:** A lightweight Python queue worker on EU cloud hosting (`Scaleway/Hetzner EU VPS`) parses slides, enforces JSON schema validation, and writes drafts to PostgreSQL.
4. **Interface Layer:** Students access verified cheat sheets inside Canvas/web view, while flagged `Incomplete Concepts` route to a teaching assistant/lecturer approval queue in Teams.
5. **Governance Layer:** EU-resident PostgreSQL logs prompt versions, slide citations, and token spend per course, with a mandatory lecturer sign-off gate before exam-week publication.

## Unit Economics & Full-Year Budget (Citing *AI Pricing Reference, 7 September 2026*)

In live Google AI Studio testing (`build/log.md`, 5 December 2026), processing one slide excerpt required ~135 input tokens and ~220 output tokens (with `Thinking level: Low`), scaling to **4,050 input tokens and 6,600 output tokens per 30-slide deck**:

- **Inference Cost (*AI Pricing Reference, 7 September 2026* — Gemini Flash-class API at $0.15/1M input, $0.60/1M output):**  
  - Per 30-slide deck: `(4,050 × $0.15 + 6,600 × $0.60) / 1,000,000 = $0.00457` (**~€0.0042/deck**).  
  - Full academic year (2 semesters × 72 decks = 144 base runs + 20% re-runs = 173 deck runs): **~€0.73/year** (and even with `Thinking level: High` at ~1,967 tokens/slide, annual inference stays under **€25/year**).
- **Full Year-1 Institutional Cost (vs. €12,000 Pilot Cap):**
  - *Build & Integration (one-off):* 95 developer/setup hours × €65/hr = **€6,175** (parser, Teams review queue, prompt grounding, and fallback).
  - *Hosting, DB & Monitoring (12 months):* EU VPS + managed PostgreSQL (€35/mo × 12) = **€420/year**.
  - *AI Inference + 20% Contingency:* **€30/year**.
  - *Human-in-the-Loop Verification (ongoing):* Teaching assistants spend 20 minutes reviewing each of the 144 decks (48 hrs/year × €45/hr institutional rate) = **€2,160/year**.
  - **Total Year-1 Institutional Spend:** **€8,785** (leaving **€3,215** headroom inside the €12,000 cap).

## Separating Institutional Savings from Student Study Value

Conflating student hours with university payroll is an accounting error. Separating both ledger lines gives the Program Head an honest business case:

- **Institutional Budget Return (Hard Euros):** Teaching staff currently spend ~1.5 hours per deck manually drafting and updating exam revision summaries across 144 decks/year (216 hrs × €45/hr = **€9,720/year**). Replacing manual drafting with the 48-hour AI-assisted review workflow saves **168 staff hours/year (€7,560/year)**—paying back the €6,175 build cost in **10.4 months**, with **€5,400/year net recurring budget savings** in Year 2+.
- **Student Educational Benefit (Non-Cash Value):** Across 100 IBM students saving ~2.5 hours of manual slide-condensing per course per semester, students reclaim **~3,000 study hours/year** for active practice testing—tracked via exam pass rates and Canvas adoption KPIs rather than booked as school cash savings.

***Correction, 29 December 2026:** two figures in this post were wrong. (1) The API cost per 30-slide deck is about €0.15, not €0.0042: I measured it with a real API call on 24 December (`build/api-cost.md`). The yearly API cost becomes about €140 instead of €30, so the year 1 total becomes about €8,895 instead of €8,785. (2) The €5,400 of yearly savings took the 48 hours of checking off twice, because the 168 hours saved already leave them out. The correct figure is about €7,000 a year (€7,560 minus about €560 for hosting and API). The 1.5 hours per deck that the savings depend on is still an estimate, which I will check with lecturers.*

*AI & Personal Decision Disclosure: AI assisted with structuring the cost tables and tightening prose; I chose the Arteveldehogeschool IBM cohort scope, separated institutional staff savings from student study hours, and derived the unit token figures from my own Google AI Studio run.*
