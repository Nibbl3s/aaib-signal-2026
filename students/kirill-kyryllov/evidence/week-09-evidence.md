# Week 9 — Evidence: Attack surface thinking

Kirill Kyryllov · Beat: The Fake Analyst: When AI-Generated Business Reports Get It Wrong

| Week 9 deliverable | Where it is | In one line |
|---|---|---|
| Demo notes (three attacks) | [week-09-demo-notes.md](week-09-demo-notes.md) | Missed the 30 Nov session, so I ran extraction, override and indirect injection myself on a NorthBot assistant (6 calls): all three failed, with the mechanism for each |
| Completed worksheet (Northwind security review) | [week-09-northwind-security-review.md](week-09-northwind-security-review.md) | Threat table, marked-up sketch, 8 attack surfaces with first mitigations, scoring with detectability, top three with costed mitigations (≈ €4,300 build, inside the €7,500 contingency) |
| Build attack log (four attacks + first fix) | [log.md](../build/log.md), section "Attack — from Week 9" | 16 calls on prompt v2: override, injection and out-of-scope failed; extraction worked 4/4. First fix: strict two-line output check, chosen and justified |
| Incident briefs: Air Canada, Samsung | [week-09-incident-briefs.md](week-09-incident-briefs.md) | Threat, missing control, cost, link to the Northwind design; 235 and 206 words |
| Signal post 9 | [week-09.md](../posts/week-09.md) | My Week 8 Vandermeer architecture, all four threats with markers, worst vs most likely case, the CISO question; 515 words |

Raw data: [attack_w9.py](../build/attack_w9.py), [week-09-attack-results.csv](../build/week-09-attack-results.csv),
[demo_w9.py](../build/demo_w9.py), [week-09-demo-results.csv](../build/week-09-demo-results.csv).
