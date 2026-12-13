# Capstone Checkpoint 3 — Evidence check (Week 10, not graded)

Kirill Kyryllov · Vandermeer & Partners (composite Ghent accounting firm, ~40 consultants) ·
Decision for the Managing Partner: require an automated claim-risk check on AI-drafted client
reports before sign-off?

Only citable evidence counts: a measured figure, a dated sourced price, a named Annex category, a
quoted vendor claim or a scored lock-in dimension. My own traffic light is a self-check before the
teacher's.

| Criterion (weight) | Evidence I have | The gap | My light |
|---|---|---|---|
| **Value reasoning (20%)** | Week 4 benefit table, four categories with formulas, two 50% pressure tests; measured 13/15 (Week 2), v2 31/33 and 16/18 on real Gemini claims (Week 8, 132 calls); error cost ≈ 3,900× token cost (Week 6) | Review time per claim (5 min) and volume (300 claims/month) are **estimates**: the timed check of ten claims the teacher asked for is still not done. The "4 → 1 incidents" step in the Week 4 memo does not follow from the miss rate. Weakest number not yet tested for "what if it is wrong by half" | Amber |
| **Modality fit (15%)** | Week 2 five-question framework, verdict on Q4; Week 7 same claims on Gemini 14/15 vs Llama 3.2 3B 7/15; design rule "the tool prioritises, a person verifies" | No comparison with a non-AI option on cost (a checklist or rule-based "has a number" filter); vague, number-free claims not tested | Amber |
| **Cost awareness (15%)** | Measured unit cost €0.000142 per claim (132 calls, 29 Nov); Month 1/6/12 projection; break point ≈ 89% flag rate; provider comparison Gemini vs local (Week 7); compliance runway ≈ €3,876 one-off (Week 10, estimate) | Consultant time is the load-bearing cost and it is estimated; lawyer rate in Lab B is an assumption | Green |
| **Integration fit (10%)** | Week 8 five-layer architecture, human checkpoints H1–H3, retry and "Other = Needs verification" rule; Week 7 exit plan (code moves in one line, accuracy does not) | Build vs buy not argued explicitly; output check (Week 9 first fix) designed but not built; no real sheet tested with a consultant | Amber |
| **Security review (15%)** | Week 9: 16 attack calls, extraction worked 4/4, override and injection 0/4; Northwind top three (shadow AI 9, spoofing 6, evasion 6) with costs; Air Canada and Samsung briefs | First fix not built; evasion route (vague claims) not measured | Amber |
| **Governance assessment (15%)** | Week 10: low-risk with transparency duties, settled at step 4; Annex III 4(b) named as the trigger; GDPR Art. 6(1)(f), 22 (SCHUFA C-634/21), 28; runway with dates from Regulation (EU) 2026/1744 and sources | No conversation with a DPO or compliance officer (optional for 4 ECTS); Belgian rules for accountants (ITAA) on AI not checked | Green |
| **Discovery strategy (10%)** | Week 5 GEO audit of Titeca: 10/18, AI-Marginal; Gemini invented a 3.8 Trustpilot score (real: 2.3) and a stale "12–13 offices" | Not yet linked to Vandermeer's decision: how AI-mediated discovery affects a firm that sells "checked" reports | Amber |

**Empty rows:** none, so no Week 12 clinic flag. **Biggest gap to close before the memo draft:**
a timed manual check of ten real claims, because value reasoning (20%) and cost awareness (15%)
both rest on the 5-minute estimate.
