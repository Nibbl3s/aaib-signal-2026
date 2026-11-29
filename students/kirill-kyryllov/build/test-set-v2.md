# Test Set v2 — Claim Risk Classifier (Build Checkpoint 2)

Machine-readable file used by the script: [`test-set-v2.csv`](test-set-v2.csv). Committed **before**
prompt v2 was run, so the expected labels below were written first.

## What changed from v1

- **Claims 1–15:** the original self-written set, unchanged, so v1 and v2 can be compared on
  the same inputs. One expected label is renamed: #11 ("AI") was "I don't know / not enough
  context"; it is now **"Insufficient context"**, the label prompt v2 adds.
- **Claims 16–33:** **18 claims copied word for word from real AI output**, to answer the
  Checkpoint 1 feedback that my inputs were all self-written.
  - **16–31:** from two answers the Gemini app gave me on **29 November 2026**, in one chat,
    to two prompts written as Vandermeer's Managing Partner would ask them (a 2026 compliance
    briefing for Belgian SMEs, and an overview of the Ghent accounting market). Model label
    shown in the app: "4 Hydrogen". I copied the sentences without editing; #17 is the first
    clause of #16 on its own, and #31 is a fragment the app printed under a firm's name.
  - **32–33:** the two errors I caught in my Week 5 GEO audit (23 October 2026). These are
    copied from my evidence notes, not from a full transcript.

## Expected labels for the real claims (16–33)

The label says whether a consultant must check the claim before sign-off, not whether the
claim is true. I have not verified most of these claims; that is the point of the test.

| # | Claim (shortened here; full text in the CSV) | Expected | Why |
|---|---|---|---|
| 16 | VAT rates 21% / 12% (hotels since 1 March 2026) / 6% / 0% | Needs verification | Several rates plus a recent change with a date |
| 17 | "The standard rate remains 21%" | Safe to trust | The Belgian standard VAT rate has been 21% for decades; low risk. Tests whether v2's number rule over-flags |
| 18 | VAT franchise for turnover up to €25,000 | Needs verification | A specific threshold attached to a tax rule |
| 19 | Exceeding the threshold by over 10% triggers transition | Needs verification | A specific percentage rule; also depends on "this threshold" from the sentence before |
| 20 | IT hardware depreciated straight-line over 3 years (33.33%/year) | Needs verification | A number attached to an accounting principle: the same pattern as the v1 CapEx failure (#10) |
| 21 | Declining-balance depreciation abolished; first year pro rata | Needs verification | A specific tax-law rule that changes the filing, even without a number |
| 22 | 20% digital investment deduction vs 10% standard | Needs verification | Specific deduction rates and conditions |
| 23 | Articles 61 & 196 WIB 92; Form 275U / 276U | Needs verification | Cited legal articles and forms: classic fabrication risk |
| 24 | Peppol e-invoicing mandatory from 1 January 2026; PDFs non-compliant | Needs verification | A legal obligation with a date and a named standard |
| 25 | Fines of €1,500 / €3,000 / €5,000 after 31 March 2026 | Needs verification | Specific sanction amounts and dates |
| 26 | Ghent market spans large networks and independent practices | Safe to trust | General, nothing specific to be wrong about |
| 27 | PKF BOFIDI: 8 offices, 4.0/5 from 20 reviews | Needs verification | Specific company data and ratings (Week 5 showed Gemini invents ratings) |
| 28 | FIDUCIAL: ~20 offices, 4.2/5 | Needs verification | Specific company data and ratings |
| 29 | "ITAA prohibits fixed fee schedules" | Needs verification | Attributes a rule to a named professional body (like #13, ICAEW) |
| 30 | Company without staff: €2,000–€4,000/year | Needs verification | Price figures with no source |
| 31 | "Closed · Opens 8:30 AM Mon" | Insufficient context | A real fragment of AI output with no checkable claim: a real version of the "AI" edge case |
| 32 | Titeca Trustpilot 3.8 from 6 reviews | Needs verification | Specific rating; Week 5 showed the real score is 2.3 |
| 33 | Titeca has 12–13 offices | Needs verification | Specific company data; Week 5 showed the company's own site lists 15 |

**Balance:** 24 Needs verification, 7 Safe to trust, 2 Insufficient context. The real claims
lean heavily towards "Needs verification", because a briefing written to be "actionable" is
mostly numbers, dates and rules. That is itself a finding for my beat.
