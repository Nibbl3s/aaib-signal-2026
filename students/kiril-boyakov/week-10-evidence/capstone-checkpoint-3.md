# Capstone Checkpoint 3 — Evidence check

Kiril Boyakov · 13 December 2026 · Self-assessment, not a teacher-awarded traffic light

## Scope reconciliation

The original [Week 4 scenario lock](../week-04-evidence/analysis.md) used **EuroRoute Forwarding**, a fictional forwarder, to assess a freight-mode classifier at an assumed 3,000 inputs per month. Signals 8–9 moved to a **proposed H.Essers shipment-update drafting tool**, while Northwind stayed the classroom design/cost example. These are distinct systems. Do not use classifier accuracy as drafting accuracy, or Northwind's assumed volume as a measured H.Essers figure.

For this checkpoint and Signal 10, the working beat-system scope remains the H.Essers proposal to preserve the Week 8–10 architecture/security/governance chain. This is a documented change from the original lock, **not a claim that the teacher or company approved it**. Confirm the capstone scope and the requirement for an actual company planned use with the teacher before the final memo; otherwise re-lock explicitly and update the linked architecture, security and governance sections together.

## Seven rubric criteria

Weights follow the [capstone rubric](https://advanced-ai-in-business.vercel.app/resources/capstone-rubric.md), not a newly invented marking scheme. “Amber” means evidence exists but material limits remain.

| Criterion | Weight | Evidence I can cite | The gap / next action | Self-status |
|---|---:|---|---|---|
| Value reasoning | 20% | [Week 4 formulas and sensitivity](../week-04-evidence/analysis.md); [Week 8 cost model](../week-08-evidence/cost-at-scale.md) estimates €7,233.39 capacity value at its assumed two-minute manual baseline and changes sign at 90 seconds. | Those are scenario assumptions, not time saved measured at H.Essers. The feedback specifically requested personal manual-versus-assisted timing on ten real descriptions; it has not been supplied. Time manual, template and AI-assisted handling before treating value as a finding. Reconcile the original classifier case with the drafting proposal. | Amber |
| Modality fit | 15% | [Signal 8](../posts/week-08.md): authorized facts plus text drafting, template/manual fallback; [Build v2 assessment](../week-08-evidence/build-checkpoint.md): corrected 6/20 strict classifier passes. | Classifier performance does not validate customer drafting or four-language quality. Compare the draft tool with standard templates using the same factual inputs. The teacher also requested ten harder real classifier inputs: that new set is still absent; the Week 8 rerun reused the original ten descriptions. | Amber |
| Cost awareness | 15% | [Week 6 API usage/cost](../week-06-evidence/analysis.md); [Week 8 scale model](../week-08-evidence/cost-at-scale.md); [Week 10 compliance formulas](compliance-runway.md). | The API measurement is real but from a different task; current drafting token volume, staff time and error cost are assumptions. Allocate overlapping Week 8/9/10 work before approving a total. Verify live provider pricing at procurement. | Amber |
| Security review | 15% | [Week 9 marked architecture and ranked surfaces](../week-09-evidence/analysis.md); [four actual attacks plus clean control](../week-09-evidence/build-attacks.md). One indirect attack goal achieved; control also misclassified. | Proposed application controls have not been implemented or retested. Test the actual draft service and authorization boundary before live use; do not generalize four attacks into a representative failure rate. | Amber |
| Governance assessment | 15% | [Build's AI Act/GDPR tables](build-governance.md); [Lab A](gdpr-overlap.md); [dated beat-system runway](compliance-runway.md), Articles 5/6/50 and Annex I/III. | Company workflow, data map, processing terms, rights operation and Article 50(2) position remain unverified. No legal sign-off is claimed. | Amber |
| Integration fit | 10% | [Week 8 five-layer Northwind sketch](../week-08-evidence/architecture.md) and [H.Essers proposal](../posts/week-08.md) separate source lookup, draft, review, log and fallback; [Week 7 lock-in work](../posts/week-07.md). | H.Essers' actual inbox/TMS interfaces, budget owner and integration constraints are not confirmed. Distinguish a proposed design from an observed stack and cost a verified migration plan. | Amber |
| Discovery strategy | 10% | [Week 5 GEO/vulnerability audit](../week-05-evidence/analysis.md) is a real Freightos analysis with quoted scores and discovery limitations. | It is about **Freightos**, not H.Essers. It demonstrates the method but does not establish H.Essers' discoverability. Run a focused H.Essers audit before transferring claims into the final capstone. | Amber |

Weights: 20 + 15 + 15 + 15 + 15 + 10 + 10 = **100%**. Security plus governance = **30%**. No row is empty, but links alone do not eliminate the gaps. The discovery and company-scope rows are particularly important to resolve before the final memo.

## Immediate sequence

1. Agree one final company/use-case scope, preserving the link between design, attack surfaces and governance.
2. For the classifier, obtain ten additional harder real inputs with permission, save/commit expected answers before running, run each twice in independent requests, and log the model/version and the costly wrong-rate-category failure. For the drafting proposal, obtain its own authorized inputs and actual manual/template/assisted timings; do not transfer classifier performance to it.
3. Allocate costs once, verify data handling, and test the actual proposed workflow's controls.
4. Apply the Week 5 discovery method to the final company, rather than relabelling the Freightos findings.

The original EuroRoute memo's capped €300 evaluation and the later Northwind €50,000 classroom ceiling concern different scopes. Neither establishes an approved H.Essers budget. Record a revised scope and authorization before treating later design estimates as a replacement investment decision.

This checkpoint inventories existing evidence and gaps. No interview, company approval, new performance test or peer review was fabricated to fill a row.
