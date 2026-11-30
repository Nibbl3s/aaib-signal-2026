# Build checkpoint — prediction before rerun

Recorded 30 November 2026 before running v2. Week 7 baseline on Llama 3.2 3B was 2/20 strict passes and 8/20 correct labels. The model treated lists as journeys, missed explicit air and road modes, and changed source quotations.

Revision: add one short decision-check section covering category boundaries and exact evidence. Retain the original output contract, ten inputs, two repetitions and expected answers. Prediction: at least 8/20 strict passes and 12/20 correct labels. An improvement on these familiar cases is an in-set result because the revision was informed by them.

The same Llama 3.2 3B weights, CPU runner and generation limit are used. The tests keep deployment inside the local machine and have €0 external API fees. Hardware, energy and operator time are separate.
