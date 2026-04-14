---
id: evidence-section-2-4-1-3-3-modeled-entropy-claim
title: EV_p051_2_4_1_3_3_modeled_entropy_claim_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 51
page_end: 52
section_refs:
  - 2.4.1.3.3 Modeled Entropy Claim
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 2.4.1.3.3 Modeled Entropy Claim
---

# EV_p051_2_4_1_3_3_modeled_entropy_claim_001

## Evidence text
2.4.1.3.3 Modeled Entropy Claim - The TOE shall [PTRNG.09]: - Be accompanied by instantiated values of the min-entropy per raw 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 random number bit estimate ℎ𝑟𝑟𝑟𝑟𝑟𝑟 across the entire admissible range of environmental conditions, computed using the defined method from the digital Stochastic Model. - Comply with the specific notes listed in the table below: Modeled Entropy Claim CCN Class Notes Note 19 CCN-PTRNG Note 26

Table 9. Modeled Entropy Claim – Notes

Note 26 [Prediction Estimate] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy per raw random number bit lower bound estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , as derived from the Digital Stochastic Model, shall be validated by demonstrating that it cannot be refuted through an appropriate statistical procedure. Specifically, it shall be shown that no tailored method, applied to raw random number datasets gathered from the TOE, produce an experimental lower 𝑒𝑒𝑒𝑒𝑒𝑒 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 entropy estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 for which ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . All in all, if a predictor tailored to the structure and assumptions of the stochastic model is able to predict the raw random numbers significantly 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 better than expected (if ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ) then, the min-entropy per raw 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 random number bit lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 is refuted. This indicates that the Digital Stochastic Model underestimates dependencies or overstates entropy.

- The tester shall perform the following evaluation test:

CCN-PTRNG-MODELVAL/EntropyValidation Inputs

Verify, using I_VAL, that: - The min-entropy per raw random number bit lower bound 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , has been derived for the entire admissible range of environmental conditions. - The TOE complies with the specific notes listed in Table 9. I_VAL In order to do so, the tester shall review and repeat the method 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 employed by the vendor to validate ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . The tester may apply extra min-entropy predictor-based estimators.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.3.3 Modeled Entropy Claim. It supports [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]].

## Relations
- Parent: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]]

## Incoming edges
- [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]] -> `evidenced_by`
- [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
