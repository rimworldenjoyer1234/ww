---
id: req-ptrng-09
title: PTRNG.09
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 51
page_end: 52
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.3 Modeled Entropy Claim
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-MODELVAL/EntropyValidation
note_ids:
  - Note 26
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# PTRNG.09

## Normative text
- The TOE shall [PTRNG.09]: - Be accompanied by instantiated values of the min-entropy per raw 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 random number bit estimate ℎ𝑟𝑟𝑟𝑟𝑟𝑟 across the entire admissible range of environmental conditions, computed using the defined method from the digital Stochastic Model. - Comply with the specific notes listed in the table below: Modeled Entropy Claim CCN Class Notes Note 19 CCN-PTRNG Note 26

Table 9. Modeled Entropy Claim – Notes

Note 26 [Prediction Estimate] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy per raw random number bit lower bound estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , as derived from the Digital Stochastic Model, shall be validated by demonstrating that it cannot be refuted through an appropriate statistical procedure. Specifically, it shall be shown that no tailored method, applied to raw random number datasets gathered from the TOE, produce an experimental lower 𝑒𝑒𝑒𝑒𝑒𝑒 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 entropy estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 for which ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . All in all, if a predictor tailored to the structure and assumptions of the stochastic model is able to predict the raw random numbers significantly 𝑒𝑒𝑒𝑒𝑒𝑒 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 better than expected (if ℎ𝑟𝑟𝑟𝑟𝑟𝑟 < ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ) then, the min-entropy per raw 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 random number bit lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 is refuted. This indicates that the Digital Stochastic Model underestimates dependencies or overstates entropy.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.3 Modeled Entropy Claim. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]], [[CCN-PTRNG-MODELVAL]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]], [[CCN-PTRNG-MODELVAL]], [[CCN-PTRNG]], [[I_VAL]]
- Inputs: [[I_VAL]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]]
- Standards: None recorded.
- Evidence: [[EV_p051_ptrng_09_001]]

## Evidence
- Pages 51 to 52: - The TOE shall [PTRNG.09]: - Be accompanied by instantiated values of the min-entropy per raw 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 random number bit estimate ℎ𝑟𝑟𝑟𝑟𝑟𝑟 across the entire admissible range of environmental conditions, computed using the defined method from the digital Stochastic Model. - Comply with the specific notes listed in the table below: Modeled Entropy Claim CCN Class Notes Note 19 CCN-PTRNG Note 26 Table 9. Modeled Entropy Claim – Notes Note 26 [Prediction Estimate] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy per raw random number bit lower bound estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , as derived from the Digital Stochastic Model,...
- Evidence notes: [[EV_p051_ptrng_09_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]]
- `evidenced_by` -> [[EV_p051_ptrng_09_001]]
- `part_of` -> [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]]
- `part_of` -> [[CCN-PTRNG-MODELVAL]]
- `requires_input` -> [[I_VAL]]
- `validated_by` -> [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]]

## Incoming edges
- [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-MODELVAL]] -> `has_requirement`
- [[EV_p051_ptrng_09_001]] -> `references`
- [[Table_9_Modeled_Entropy_Claim_Notes|Table 9. Modeled Entropy Claim – Notes]] -> `summarizes`
- [[I_VAL]] -> `supports`
- [[CCN-PTRNG-MODELVAL_EntropyValidation|CCN-PTRNG-MODELVAL/EntropyValidation]] -> `validates`
