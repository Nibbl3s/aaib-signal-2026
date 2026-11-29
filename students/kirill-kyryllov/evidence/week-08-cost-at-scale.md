# Week 8 — Cost at scale: the claim-risk check at Vandermeer & Partners (Month 1, 6, 12)

**Sources:** unit cost measured on 132 calls on 29 Nov 2026 (`build/week-08-results.csv`): prompt
v2 averages 401 input tokens per claim, **$0.00015424 = €0.000142 per claim** at the course AI
Pricing Reference (snapshot 7 Sep 2026: `gemini-3.1-flash-lite` $0.25 / $1.50 per 1M tokens),
$1 = €0.92. Staff time at **€39/hour**, the finance analyst rate from the course Loaded Cost
Reference. Flag rate from the same run: the tool marked **17 of 18 real Gemini claims (94%)**
"Needs verification".

## Volume assumptions

| | Month 1 | Month 6 | Month 12 |
|---|---|---|---|
| Stage | Pilot: one team (~8 of 40 consultants), next to the manual check | Whole firm, if the pilot gate is passed | Whole firm, AI drafting now also used for memos and emails |
| AI-assisted reports per month | 4 | 20 | 60 |
| Claims per report | 15 | 15 | 15 |
| **Claims checked per month** | **60** | **300** | **900** |
| Why | One-fifth of the firm's 20 reports a month (Week 6 assumption) | Week 6 assumption: 20 reports × 15 claims | My assumption: AI use triples within a year; this is the least certain number on the page |

## Monthly cost

| Cost line | Month 1 | Month 6 | Month 12 | Basis |
|---|---|---|---|---|
| Tokens (claims × €0.000142) | €0.01 | €0.04 | €0.13 | Measured unit cost |
| Monthly regression run (33 claims × 2 runs) | €0.01 | €0.01 | €0.01 | 66 × €0.000142 |
| Setup (script, sheet, sign-off rule) | €312 one-time | — | — | My estimate: 8 h × €39 |
| Maintenance (read regression result, update test set) | €39 | €39 | €39 | My estimate: 1 h × €39 |
| **Tool cost per month** | **€351** (incl. setup) | **€39** | **€39** | |

## The cost that matters: consultant time

Manual check: **5 minutes per claim** (my Week 4 estimate, not yet timed) = €3.25 per claim.
With the tool: every flagged claim is still checked (5 min), unflagged claims get a 1-in-10
spot check, and reading the label takes about 30 seconds per claim.

| | Month 1 | Month 6 | Month 12 |
|---|---|---|---|
| Manual check only | €195 | €975 | €2,925 |
| With the tool, **real briefing claims (94% flagged)** | €205 | €1,023 | €3,070 |
| With the tool, mixed report (20% flagged, Week 4 assumption) | €74 | €371 | €1,112 |

**Break point:** the tool saves consultant time only while it flags fewer than **~89% of claims**
(flag rate *f* where *f* × €3.25 + (1 − *f*) × €0.325 + €0.325 = €3.25). On the Gemini compliance
briefing it flagged 94%, so it **adds** about 5% to the checking time. On a mixed report it would
save over 60%.

## What this means for the decision

- **Tokens are not the decision.** Even at Month 12 they cost €0.13 a month: 0.004% of the
  consultant time they sit next to.
- **The flag rate is.** Whether the check saves money depends on what kind of documents the firm
  drafts with AI. The pilot must log the flag rate per report type, not only accuracy.
- **If the documents are mostly numbers and legal references**, the tool is a risk control (a
  logged rule that nothing specific reaches a client unchecked), and the firm should budget it
  as such: about €39 a month plus slightly more checking time, against one €1,200 client
  incident (Week 4 estimate).

**Least certain inputs:** the 5-minute manual check time (estimate), the Month 12 volume (×3),
and the 20% flag rate for mixed reports (Week 4 assumption, not measured on real reports).
