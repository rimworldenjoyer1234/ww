---
id: test-ccn-ptrng-conditioning-internalentropy
title: CCN-PTRNG-CONDITIONING/InternalEntropy
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 55
page_end: 55
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.4 POST-PROCESSING EVALUATION
  - 2.4.1.4.1 Internal Random Numbers Entropy
requirement_ids: []
task_ids:
  - CCN-PTRNG-CONDITIONING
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

# CCN-PTRNG-CONDITIONING/InternalEntropy

## Procedural description
CCN-PTRNG-CONDITIONING/InternalEntropy Inputs

Verify, using I_IRN, that: - The TOE generates internal random numbers for which the min-entropy per bit, is greater than or equal to 0.98. - The TOE complies with the specific notes listed in Table 10. I_IRN In order to do so, the tester shall review the evidence provided in I_IRN, verify the validity of the methods used to support the justification, and reproduce the results by applying those methods.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.1 Internal Random Numbers Entropy. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.10]]
- Inputs: [[I_IRN]]
- Tasks: None recorded.
- Tests: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[CCN-PTRNG-CONDITIONING]]
- Standards: None recorded.
- Evidence: [[EV_p055_ccn_ptrng_conditioning_internalentropy_001]]

## Evidence
- Pages 55 to 55: CCN-PTRNG-CONDITIONING/InternalEntropy Inputs Verify, using I_IRN, that: - The TOE generates internal random numbers for which the min-entropy per bit, is greater than or equal to 0.98. - The TOE complies with the specific notes listed in Table 10. I_IRN In order to do so, the tester shall review the evidence provided in I_IRN, verify the validity of the methods used to support the justification, and reproduce the results by applying those methods.
- Evidence notes: [[EV_p055_ccn_ptrng_conditioning_internalentropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_27_PTG.2.2|Note 27 [PTG.2.2]]]
- `constrained_by` -> [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]]
- `constrained_by` -> [[Note_29_Algorithmic_Post-Processing|Note 29 [Algorithmic Post-Processing]]]
- `constrained_by` -> [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]]
- `evidenced_by` -> [[EV_p055_ccn_ptrng_conditioning_internalentropy_001]]
- `part_of` -> [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]
- `requires_input` -> [[I_IRN]]
- `validates` -> [[PTRNG.10]]

## Incoming edges
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `has_test`
- [[CCN-PTRNG-CONDITIONING]] -> `has_test`
- [[EV_p055_ccn_ptrng_conditioning_internalentropy_001]] -> `references`
- [[Table_10_Internal_Random_Numbers_Entropy_Notes|Table 10. Internal Random Numbers Entropy – Notes]] -> `summarizes`
- [[PTRNG.10]] -> `validated_by`
