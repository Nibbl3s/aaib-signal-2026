# Is Arteveldehogeschool’s AI Study Coach Legal? EU AI Act & GDPR Runway

In the EU, deploying an educational AI tool without classifying its legal boundaries invites institutional liability before a single student takes an exam. For **Arteveldehogeschool’s 100-student International Business Management (IBM) cohort**, our **Lecture-to-Exam Cheat Sheet Generator** ingests lecturer-uploaded PDF/PPTX slides, extracts definitions via a Gemini Flash-class EU API, routes `[NOT IN SLIDES — VERIFY IN CLASS]` flags to teaching assistants, and publishes study sheets inside Canvas.

## EU AI Act Classification: Low-Risk (Not Annex III High-Risk)

Walking the four-step decision tree settles the classification cleanly:
- **Step 1 (Prohibited — Article 5):** **No.** The system performs no social scoring, subliminal manipulation, or workplace/classroom emotion recognition, and generates no prohibited imagery (banned since 2 December 2026 under Digital Omnibus Regulation (EU) 2026/1744).
- **Step 2 (Annex III High-Risk — Education):** **No.** Annex III, Point 3 covers AI that determines university admission, grades exams, evaluates learning outcomes, or proctors tests. Because our generator only summarizes course slides into voluntary study sheets and never scores students or steers progression, it falls outside Annex III.
- **Step 3 (Annex I Product Safety):** **No.** It is standalone software, not embedded in regulated machinery or medical devices.
- **Step 4 (Transparency — Article 50):** **Yes — Low-Risk with mandatory transparency.** Since the grace period ended on **2 December 2026**, every cheat sheet must carry a visible AI-generated label, alongside **Article 4 AI literacy** guidance (live since **2 February 2025**) for reviewing staff.

## GDPR Overlap & Week 9 Connection

Under GDPR, **Arteveldehogeschool** is the **Data Controller** and our EU cloud host (`Scaleway/Hetzner`) plus the EU Gemini API endpoint act as **Data Processors** under signed **Article 28 DPAs** with zero data retention. Student cohort IDs are checked via a read-only SQL view under **Article 6(1)(e) (public-interest educational task)** and stripped before inference; no Article 9 special-category data or Article 22 solely automated decisions occur. However, **Week 9’s Shadow AI (`[SA]`) finding** shifts our top compliance priority: if slow TA approvals push students into pasting copyrighted slides or personal notes into public ChatGPT accounts, Arteveldehogeschool loses processor governance. Fast TA review turnarounds and our Week 9 PyMuPDF hidden-text sanitizer (`[PI]`) are therefore primary GDPR safeguards.

## Compliance Runway & Cost

Because low-risk transparency duties are **already enforceable as of 2 December 2026**, compliance starts immediately (2 weeks before pilot launch): **€1,450** total governance setup (6h legal/DPA review at €150/hr = €900; UI transparency banner + 30-day PostgreSQL auto-purge script = €350; TA AI-literacy guide = €200), keeping Year-1 spend at **€10,235** within our €12,000 cap.

## The Insight

In university AI deployments, staying legally low-risk depends on strict scope discipline: keeping the tool strictly away from grading or adaptive exam scoring avoids a 3–6 month Annex III conformity assessment while keeping students protected.

*AI & Personal Decision Disclosure: AI assisted with structuring the headings and staying within 400–600 words; I walked the four-step EU AI Act decision tree myself, connected Week 9’s `[SA]` and `[PI]` findings to GDPR priorities, and priced the immediate compliance controls.*
