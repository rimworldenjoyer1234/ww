---
id: evidence-test-ccn-ptrng-conditioning-internalentropy
title: EV_p055_ccn_ptrng_conditioning_internalentropy_001
type: evidence_chunk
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
  - CCN-PTRNG-CONDITIONING/InternalEntropy
---

# EV_p055_ccn_ptrng_conditioning_internalentropy_001

## Evidence text
CCN-PTRNG-CONDITIONING/InternalEntropy Inputs

Verify, using I_IRN, that: - The TOE generates internal random numbers for which the min-entropy per bit, is greater than or equal to 0.98. - The TOE complies with the specific notes listed in Table 10. I_IRN In order to do so, the tester shall review the evidence provided in I_IRN, verify the validity of the methods used to support the justification, and reproduce the results by applying those methods.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.1 Internal Random Numbers Entropy. It supports [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]].

## Relations
- Parent: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]]

## Incoming edges
- [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]] -> `evidenced_by`
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
