---
id: test-ccn-drng-implementation-memec
title: CCN-DRNG-IMPLEMENTATION/MEMeC
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 103
page_end: 103
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.1 DRNG IMPLEMENTATION
  - 5.4.1.1.1 Cryptographic Evaluation
requirement_ids: []
task_ids:
  - CCN-DRNG-IMPLEMENTATION
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# CCN-DRNG-IMPLEMENTATION/MEMeC

## Procedural description
CCN-DRNG-IMPLEMENTATION/MEMeC Inputs

Verify in, I_VQ_DRNG (or I_90A) that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology I_VQ_DRNG at level CL2 or CL3, considering the specific note listed in Table I_90A 32.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.1 DRNG IMPLEMENTATION, 5.4.1.1.1 Cryptographic Evaluation. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.01]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]], [[CCN-DRNG-IMPLEMENTATION]]
- Standards: None recorded.
- Evidence: [[EV_p103_ccn_drng_implementation_memec_001]]

## Evidence
- Pages 103 to 103: CCN-DRNG-IMPLEMENTATION/MEMeC Inputs Verify in, I_VQ_DRNG (or I_90A) that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology I_VQ_DRNG at level CL2 or CL3, considering the specific note listed in Table I_90A 32.
- Evidence notes: [[EV_p103_ccn_drng_implementation_memec_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_70_Self-Tests|Note 70 [Self-Tests]]]
- `evidenced_by` -> [[EV_p103_ccn_drng_implementation_memec_001]]
- `part_of` -> [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.01]]

## Incoming edges
- [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]] -> `has_test`
- [[CCN-DRNG-IMPLEMENTATION]] -> `has_test`
- [[EV_p103_ccn_drng_implementation_memec_001]] -> `references`
- [[Table_32_Cryptographic_Evaluation_Notes|Table 32. Cryptographic Evaluation – Notes]] -> `summarizes`
- [[DRNG.01]] -> `validated_by`
