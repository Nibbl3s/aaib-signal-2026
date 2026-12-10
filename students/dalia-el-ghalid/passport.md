# Skills Passport — Dalia El Ghalid
**Track:** 4 ECTS  
**Beat:** AI as a Personal Study Coach (Lecture-to-Exam Cheat Sheet Generator — Arteveldehogeschool IBM Cohort)  
**Updated:** 5 December 2026 (Checkpoint 2 Complete: Weeks 1–8 Rated)

---

## Self-Assessment Across Weeks 1–8

| Week | Core Skill | Rating | Concrete Evidence & File Pointer |
| :---: | :--- | :---: | :--- |
| **Week 1** | **Problem Framing & Baseline Value** | **Solid** | Defined the 100-student IBM exam-prep bottleneck in `posts/week-01.md` and scoped baseline manual summarization time at 1.5 hrs/deck (216 staff hrs/yr) before proposing AI. |
| **Week 2** | **Capability Skepticism & Hallucination Testing** | **Strong** | Documented 4 `F2` formula fabrications across 24 runs of Prompt v1 in `build/log.md` (`Excerpts 02, 05, 08, 12`), proving why untrusted summaries fail on deferred slide references. |
| **Week 3** | **Prompt Engineering & Grounding Design** | **Strong** | Built Prompt v2 with explicit `[NOT IN SLIDES — VERIFY IN CLASS]` constraints in `build/log.md`, lifting grounding accuracy from **8/12** to **12/12** on `build/test-set.md`. |
| **Week 4** | **Evaluation Design & Pre-Committed Test Sets** | **Solid** | Created a 12-item Accounting & Lean Management benchmark (`build/test-set.md`) with labeled author-written edge cases (NL/EN liquidity terms, Belgian GAAP annexes) committed before inference. |
| **Week 5** | **Human-in-the-Loop Workflow Design** | **Strong** | Designed a targeted lecturer/TA review gate in `posts/week-08.md` (20 min/deck = 48 hrs/yr) focused strictly on flagged `Incomplete Concepts` rather than forcing full manual re-reads. |
| **Week 6** | **Unit Economics & Cost Modeling** | **Strong** | Measured `1,967 tokens` (High thinking) / `~355 tokens` (Low thinking) on Excerpt 01 in `build/evidence/aistudio-token-run-2026-12-05.png` and priced 173 annual deck runs at **€0.73–€25/yr** using *AI Pricing Reference, 7 September 2026*. |
| **Week 7** | **Vendor Lock-In & Architecture Portability** | **Solid** | Decoupled PDF parsing (`PyMuPDF`) and structured JSON schema validation from the LLM provider in `posts/week-08.md`, pairing Gemini Flash-class API with a deterministic keyword fallback. |
| **Week 8** | **5-Layer Integration & Honest ROI Defense** | **Strong** | Mapped all 5 integration layers inside a **€8,785 Year-1 budget** (under the €12,000 cap) in `posts/week-08.md` and separated **€7,560/yr** in school-paid TA hours saved from **3,000 non-cash student study hours**. |

---

## Where Things Clicked (Checkpoint 2 Reflection)

**The moment the course clicked for me** was connecting **Week 2’s capability skepticism** with **Week 6’s unit economics and Week 8’s ROI math**: seeing that API tokens cost less than **€0.005 per 30-slide deck** made it obvious that token spend is never the real bottleneck—the true cost driver is paying **€45/hour in human verification time** to catch subtle `F2` formula hallucinations before 100 students study from them.

---

## Focus Moving Into The Guardian Phase (Weeks 9–13)
- **Biggest open risk carried from Week 8 into Week 9:** Untrusted multi-author slide decks entering `PyMuPDF` create an indirect prompt-injection surface (`[PI]`), while delayed lecturer approvals push students toward unmonitored consumer ChatGPT tabs (`[SA]`).
- **Next concrete step:** Enforce the two-stage input sanitizer + domain gate documented in `build/log.md` (`Attack — from Week 9`) and verify EU AI Act / GDPR obligations in Week 10.
