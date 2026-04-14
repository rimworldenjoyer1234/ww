---
id: test-ccn-ptrng-model-modelentropy
title: CCN-PTRNG-MODEL/ModelEntropy
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 45
page_end: 45
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.3 Raw Entropy Estimation Method
requirement_ids: []
task_ids:
  - CCN-PTRNG-MODEL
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

# CCN-PTRNG-MODEL/ModelEntropy

## Procedural description
CCN-PTRNG-MODEL/ModelEntropy Inputs

Verify, using I_SM, that: - From the Digital Stochastic Model, a method to derive a 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 conservative lower bound, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , for the min-entropy I_SM per raw random number has been defined. - The described method complies with the specific notes listed in Table 5.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.3 Raw Entropy Estimation Method. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.05]]
- Inputs: [[I_SM]]
- Tasks: None recorded.
- Tests: [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]], [[CCN-PTRNG-MODEL]]
- Standards: None recorded.
- Evidence: [[EV_p045_ccn_ptrng_model_modelentropy_001]]

## Evidence
- Pages 45 to 45: CCN-PTRNG-MODEL/ModelEntropy Inputs Verify, using I_SM, that: - From the Digital Stochastic Model, a method to derive a 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 conservative lower bound, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , for the min-entropy I_SM per raw random number has been defined. - The described method complies with the specific notes listed in Table 5.
- Evidence notes: [[EV_p045_ccn_ptrng_model_modelentropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_16_Entropy_Bound_Formulation|Note 16 [Entropy Bound Formulation]]]
- `constrained_by` -> [[Note_17_Entropy_Bound_Computation|Note 17 [Entropy Bound Computation]]]
- `evidenced_by` -> [[EV_p045_ccn_ptrng_model_modelentropy_001]]
- `part_of` -> [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]]
- `requires_input` -> [[I_SM]]
- `validates` -> [[PTRNG.05]]

## Incoming edges
- [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]] -> `has_test`
- [[CCN-PTRNG-MODEL]] -> `has_test`
- [[EV_p045_ccn_ptrng_model_modelentropy_001]] -> `references`
- [[Table_5_Raw_Entropy_Estimation_Method_Notes|Table 5. Raw Entropy Estimation Method – Notes]] -> `summarizes`
- [[PTRNG.05]] -> `validated_by`
