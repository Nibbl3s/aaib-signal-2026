# Week 8 — Evidence: Integration & architecture design

Kirill Kyryllov · Beat: The Fake Analyst: When AI-Generated Business Reports Get It Wrong

| Week 8 item | Where it is | In one line |
|---|---|---|
| Architecture for my capstone (five layers, sketch, pilot gate, lock-in) | [week-08-architecture.md](week-08-architecture.md) | A claim-risk check for Vandermeer & Partners, designed around the human sign-off, with a measured figure behind every layer |
| Cost-at-scale one-pager (Month 1, 6, 12) | [week-08-cost-at-scale.md](week-08-cost-at-scale.md) | Tokens cost €0.01–€0.13 a month; whether the tool saves time depends on the flag rate (break point ~89%), and on real Gemini briefing claims it flagged 94% |
| Signal post 8 | [week-08.md](../posts/week-08.md) | Architecture defended with my own figures; the tool flagged 17 of 18 real AI claims, so it is a risk control, not a time saver |
| Build Checkpoint 2 | [log.md](../build/log.md) (Checkpoint 2 section) | Test set v2 (18 real Gemini claims) and prediction committed before the run; v1 30/33 → v2 31/33, own set 14/15 → 15/15, real claims 16/18 → 16/18, 0 dangerous misses, 0 F6 |
| Skills Passport Checkpoint 2 | [passport.md](../passport.md) | Skills 5–9 rated, each with one sentence of evidence; committed on its own |
| Fablab probe | [log.md](../build/log.md) (Fablab probe update) | Stand cut on the laser cutter on 26 Nov 2026; parts fit, still to sand and glue |

## Build Checkpoint 2 — commit order (the history is the proof)

1. `build CP2: test set v2 with 18 real AI claims, expected labels written first`
2. `build CP2: prompt v2 and per-claim prediction, committed before the run`
3. `build CP2: v1 and v2 results on test set v2 (132 calls, gemini-3.1-flash-lite)`
4. Results analysis, "where my prediction was wrong", and the Checkpoint 2 summary in `log.md`

