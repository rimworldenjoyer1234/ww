---
id: test-ccn-ptrng-conditioning-conformity
title: CCN-PTRNG-CONDITIONING/Conformity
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
  - 2.4.1.4.2 Post-Processing Conformity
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

# CCN-PTRNG-CONDITIONING/Conformity

## Procedural description
CCN-PTRNG-CONDITIONING/Conformity Inputs

In the case of cryptographic post-processing algorithms, the tester I_IRN shall ensure that a [CCN-MEMeC] evaluation at level CL2 or CL3 has been successfully performed. I_TDS In the case of non-cryptographic post-processing algorithms. The I_IMP tester shall perform a focused source code review of the post-

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.2 Post-Processing Conformity. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.4.2_Post-Processing_Conformity|2.4.1.4.2 Post-Processing Conformity]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.11]]
- Inputs: [[I_IMP]], [[I_IRN]], [[I_TDS]]
- Tasks: None recorded.
- Tests: [[2.4.1.4.2_Post-Processing_Conformity|2.4.1.4.2 Post-Processing Conformity]], [[CCN-PTRNG-CONDITIONING]]
- Standards: None recorded.
- Evidence: [[EV_p055_ccn_ptrng_conditioning_conformity_001]]

## Evidence
- Pages 55 to 55: CCN-PTRNG-CONDITIONING/Conformity Inputs In the case of cryptographic post-processing algorithms, the tester I_IRN shall ensure that a [CCN-MEMeC] evaluation at level CL2 or CL3 has been successfully performed. I_TDS In the case of non-cryptographic post-processing algorithms. The I_IMP tester shall perform a focused source code review of the post-
- Evidence notes: [[EV_p055_ccn_ptrng_conditioning_conformity_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p055_ccn_ptrng_conditioning_conformity_001]]
- `part_of` -> [[2.4.1.4.2_Post-Processing_Conformity|2.4.1.4.2 Post-Processing Conformity]]
- `requires_input` -> [[I_IMP]]
- `requires_input` -> [[I_IRN]]
- `requires_input` -> [[I_TDS]]
- `validates` -> [[PTRNG.11]]

## Incoming edges
- [[2.4.1.4.2_Post-Processing_Conformity|2.4.1.4.2 Post-Processing Conformity]] -> `has_test`
- [[CCN-PTRNG-CONDITIONING]] -> `has_test`
- [[EV_p055_ccn_ptrng_conditioning_conformity_001]] -> `references`
- [[PTRNG.11]] -> `validated_by`
