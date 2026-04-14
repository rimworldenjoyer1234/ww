---
id: test-ccn-ptrng-modelval-entropyvalidation
title: CCN-PTRNG-MODELVAL/EntropyValidation
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 52
page_end: 52
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.3 Modeled Entropy Claim
requirement_ids: []
task_ids:
  - CCN-PTRNG-MODELVAL
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# CCN-PTRNG-MODELVAL/EntropyValidation

## Procedural description
CCN-PTRNG-MODELVAL/EntropyValidation Inputs

Verify, using I_VAL, that: - The min-entropy per raw random number bit lower bound 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , has been derived for the entire admissible range of environmental conditions. - The TOE complies with the specific notes listed in Table 9. I_VAL In order to do so, the tester shall review and repeat the method 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 employed by the vendor to validate ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . The tester may apply extra min-entropy predictor-based estimators.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.3 Modeled Entropy Claim. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.09]]
- Inputs: [[I_VAL]]
- Tasks: None recorded.
- Tests: [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]], [[CCN-PTRNG-MODELVAL]]
- Standards: None recorded.
- Evidence: [[EV_p052_ccn_ptrng_modelval_entropyvalidation_001]]

## Evidence
- Pages 52 to 52: CCN-PTRNG-MODELVAL/EntropyValidation Inputs Verify, using I_VAL, that: - The min-entropy per raw random number bit lower bound 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , has been derived for the entire admissible range of environmental conditions. - The TOE complies with the specific notes listed in Table 9. I_VAL In order to do so, the tester shall review and repeat the method 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 employed by the vendor to validate ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . The tester may apply extra min-entropy predictor-based estimators.
- Evidence notes: [[EV_p052_ccn_ptrng_modelval_entropyvalidation_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_19_Validation_Conditions|Note 19 [Validation Conditions]]]
- `constrained_by` -> [[Note_26_Prediction_Estimate|Note 26 [Prediction Estimate]]]
- `evidenced_by` -> [[EV_p052_ccn_ptrng_modelval_entropyvalidation_001]]
- `part_of` -> [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]]
- `requires_input` -> [[I_VAL]]
- `validates` -> [[PTRNG.09]]

## Incoming edges
- [[2.4.1.3.3_Modeled_Entropy_Claim|2.4.1.3.3 Modeled Entropy Claim]] -> `has_test`
- [[CCN-PTRNG-MODELVAL]] -> `has_test`
- [[EV_p052_ccn_ptrng_modelval_entropyvalidation_001]] -> `references`
- [[Table_9_Modeled_Entropy_Claim_Notes|Table 9. Modeled Entropy Claim – Notes]] -> `summarizes`
- [[PTRNG.09]] -> `validated_by`
