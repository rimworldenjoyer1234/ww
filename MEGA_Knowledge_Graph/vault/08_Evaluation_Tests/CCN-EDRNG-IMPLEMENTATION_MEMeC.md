---
id: test-ccn-edrng-implementation-memec
title: CCN-EDRNG-IMPLEMENTATION/MEMeC
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 120
page_end: 120
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.1 EDRNG IMPLEMENTATION
  - 6.4.1.1.1 Cryptographic Evaluation
requirement_ids: []
task_ids:
  - CCN-EDRNG-IMPLEMENTATION
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# CCN-EDRNG-IMPLEMENTATION/MEMeC

## Procedural description
CCN-EDRNG-IMPLEMENTATION/MEMeC Inputs

Verify in, I_VQ_DRNG (or I_90A) that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology I_VQ_DRNG at level CL2 or CL3, considering the specific note listed in Table I_90A 44.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.1 EDRNG IMPLEMENTATION, 6.4.1.1.1 Cryptographic Evaluation. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.1.1_Cryptographic_Evaluation|6.4.1.1.1 Cryptographic Evaluation]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.01]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.1.1_Cryptographic_Evaluation|6.4.1.1.1 Cryptographic Evaluation]], [[CCN-EDRNG-IMPLEMENTATION]]
- Standards: None recorded.
- Evidence: [[EV_p120_ccn_edrng_implementation_memec_001]]

## Evidence
- Pages 120 to 120: CCN-EDRNG-IMPLEMENTATION/MEMeC Inputs Verify in, I_VQ_DRNG (or I_90A) that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology I_VQ_DRNG at level CL2 or CL3, considering the specific note listed in Table I_90A 44.
- Evidence notes: [[EV_p120_ccn_edrng_implementation_memec_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p120_ccn_edrng_implementation_memec_001]]
- `part_of` -> [[6.4.1.1.1_Cryptographic_Evaluation|6.4.1.1.1 Cryptographic Evaluation]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.01]]

## Incoming edges
- [[6.4.1.1.1_Cryptographic_Evaluation|6.4.1.1.1 Cryptographic Evaluation]] -> `has_test`
- [[CCN-EDRNG-IMPLEMENTATION]] -> `has_test`
- [[EV_p120_ccn_edrng_implementation_memec_001]] -> `references`
- [[Table_44_Cryptographic_Evaluation_Notes|Table 44. Cryptographic Evaluation – Notes]] -> `summarizes`
- [[EDRNG.01]] -> `validated_by`
