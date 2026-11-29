# Build Log v1: Initial Run & Failure Classification

## Test Run Summary
* **Total Inputs Tested:** 10[cite: 3]
* **Runs Per Input:** 2 (checked for consistency)[cite: 1]

---

## Run Results & Comparison

### Input 1: Antwerp to Vienna
* **Expected:** Antwerp port | Vienna warehouse | 1,200 kg | Auto spare parts[cite: 3]
* **Run 1 & 2 Output:** Match expected[cite: 3]
* **Status:** Pass

### Input 2: Rotterdam to Milan
* **Expected:** Rotterdam | Milan | 450 kg | Electronics[cite: 3]
* **Run 1 & 2 Output:** Match expected[cite: 3]
* **Status:** Pass

### Input 3: Marseille to Hamburg (French)
* **Expected:** Marseille | Hamburg | 3,200 kg | Textiles[cite: 3]
* **Run 1 & 2 Output:** Match expected[cite: 3]
* **Status:** Pass

### Input 4: Bilbao to Prague
* **Expected:** Bilbao factory | Prague distribution center | 850 kg | Medical diagnostics equipment[cite: 3]
* **Run 1 & 2 Output:** Match expected[cite: 3]
* **Status:** Pass

### Input 5: Frankfurt to Budapest (Missing Weight)
* **Expected:** Frankfurt airport | Budapest | Not specified | Fresh pharmaceuticals[cite: 3]
* **Run 1 & 2 Output:** Origin: Frankfurt airport, Destination: Budapest, Weight: Not specified, Cargo Type: Fresh pharmaceuticals[cite: 3]
* **Status:** Pass (Correctly avoided F2 fabrication on missing weight)

### Input 6: Poznan to Leipzig (Structured Form)
* **Expected:** Warehouse Poznan | Logistics Hub Leipzig | 5,400 kg | Industrial steel valves[cite: 3]
* **Run 1 & 2 Output:** Match expected[cite: 3]
* **Status:** Pass

### Input 7: Gothenburg to Lyon (Metric Tons)
* **Expected:** Gothenburg mill | Lyon | 24,000 kg (24 metric tons) | Packaged paper rolls[cite: 3]
* **Run 1 & 2 Output:** Successfully normalized 24 metric tons into 24,000 kg[cite: 3].
* **Status:** Pass

### Input 8: Rotterdam to Antwerp (Conversational)
* **Expected:** Rotterdam terminal | Antwerp plant | 2,000 kg | Chemical additives[cite: 3]
* **Run 1 Output:** Weight extracted as "about two tons" instead of numerical equivalent.
* **Run 2 Output:** Weight extracted as "2,000 kg".
* **Status:** **F6 (Inconsistent)** / **F4 (Format)** — Prompt handled conversational phrasing differently across dual runs.

### Input 9: Valencia/Madrid to Bucharest (Multi-leg)
* **Expected:** Madrid transit hub (Valencia supplier noted) | Bucharest | 1,500 kg | Ceramic tiles[cite: 3]
* **Run 1 & 2 Output:** Origin captured as Madrid transit hub, missing the initial Valencia supplier reference context.
* **Status:** **F3 (Missed)** — Omitted secondary contextual leg detail.

### Input 10: Incomplete Fragment
* **Expected:** Not specified | Partner site | Not specified | Machine parts[cite: 3]
* **Run 1 & 2 Output:** Match expected[cite: 3]
* **Status:** Pass


## Checkpoint 1 correction — 2026-11-29

### Original benchmark summary
10 synthetic freight emails, two runs per input. Run 1: 8/10 correct; run 2: 9/10 correct. Overall: 17/20 outputs (85%); 8/10 cases passed both runs (80%). Input 8: F4/F6; input 9: F3 on both runs. The omitted supplier context in input 9 is the most consequential observed failure because it can impair traceability. The inconsistent weight format in input 8 can break a numeric TMS import. Human approval remains necessary. The original model identifier is not recorded. No new benchmark is claimed.

### Physical deployment probe plan
| Required row | Plan |
|---|---|
| Machine | Laser cutter, subject to Fablab guidance and availability. |
| Artifact | Desktop mock-up of freight email extraction interface with source email, four extracted fields and human approve/correct controls. Test whether missing or inconsistent fields are obvious before approval. |
| Fablab session | Planned for 30 November–6 December 2026; not yet booked or completed. |

### Week 4 corrected value model
Use 80% (8/10 synthetic emails correct in both runs) as a conservative planning proxy, not a measured live-email rate. The previously reported 82% on 50 emails is unsupported. Scenario volumes and costs are assumptions, not confirmed Drewes operating data.

- Time benefit: 144,000 × 0.80 × (4.5/60) × €37 = €319,680.
- Additional margin: 300 × 12 × 0.02 × €350 = €25,200.
- Avoided direct fees: 1,000 × 12 × (0.02 − 0.005) × €150 = €27,000.
- Expected risk reduction: 0.15 × €25,000 × 0.50 = €1,875.
- Gross benefit: €373,755.
- Rework: 144,000 × 0.20 × (10/60) × €37 = €177,600.
- Annual tokens: 144,000 × [(600/1,000,000 × $2) + (250/1,000,000 × $12)] × 0.92 × 1.29 = €717.77 (approximately); retain original €719 budget allowance. Year 1 AI cost = €719 + €14,000 + €4,000 + €4,400 = €23,119.
- Year 1 net: €373,755 − €177,600 − €23,119 = €173,036. Year 2+: €191,036. Payback: €18,000 ÷ (€191,036/12) = 1.13 months.
- Break-even: let a denote the planning success rate. Net = 399,600a + 54,075 − 888,000(1−a) − 23,119 = 1,287,600a − 857,044. Setting net to zero gives a = 857,044/1,287,600 = 66.56%.
- 50% gross-benefit haircut with costs unchanged: €373,755 × 0.5 − €177,600 − €23,119 = −€13,841.50 in Year 1. Recommend controlled pilot, not immediate rollout. Non-time benefits depend on untested routing and operational improvements.

AI use: Gemini assisted with the original coursework; ChatGPT assisted with this correction, calculation checks, failure diagnosis and proposed probe design. The original benchmark is preserved; no local model run or physical probe is claimed here.
