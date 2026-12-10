https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/kirill-kyryllov/posts/week-09.md

WEEK 9 EVIDENCE: https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/kirill-kyryllov/evidence/week-09-evidence.md

1. Demo notes: I missed the 30 Nov session, so I ran the three demo attacks myself on a fictional Northwind assistant (gemini-3.1-flash-lite, each twice). All three failed; one sentence on the mechanism for each. https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/kirill-kyryllov/evidence/week-09-demo-notes.md

2. Worksheet / Northwind security review: threat table, marked-up sketch, 8 attack surfaces with a first mitigation each, scoring with detectability, top three (shadow AI, identity spoofing, classifier evasion) with cost and residual risk. https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/kirill-kyryllov/evidence/week-09-northwind-security-review.md

3. Build attack log: four attacks, 16 calls on my production prompt. Override, injection and out-of-scope failed; prompt extraction worked 4/4. First fix: a strict two-line output check (anything else goes to manual check and is logged), with the reason for choosing it. https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/kirill-kyryllov/build/log.md

4. Incident briefs (Air Canada, Samsung): https://github.com/Nibbl3s/aaib-signal-2026/blob/main/students/kirill-kyryllov/evidence/week-09-incident-briefs.md
