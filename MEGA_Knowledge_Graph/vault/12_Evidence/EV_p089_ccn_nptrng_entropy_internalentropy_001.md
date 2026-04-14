---
id: evidence-test-ccn-nptrng-entropy-internalentropy
title: EV_p089_ccn_nptrng_entropy_internalentropy_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 89
page_end: 89
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.2 ENTROPY ESTIMATION
  - 4.4.1.2.2 Internal Random Numbers Entropy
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
  - CCN-NPTRNG-ENTROPY/InternalEntropy
---

# EV_p089_ccn_nptrng_entropy_internalentropy_001

## Evidence text
CCN-NPTRNG-ENTROPY/InternalEntropy Inputs

Verify, using I_ENT_NP, that: - The TOE generates internal random numbers for which the min-entropy per bit is greater than or equal to 0.98. - The TOE complies with the specific note listed in Table 26. I_ENT_NP In order to do so, the tester shall review the evidence provided in I_ENT, verify the validity of the methods used to support the justification, and reproduce the results by applying those methods.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.2 ENTROPY ESTIMATION, 4.4.1.2.2 Internal Random Numbers Entropy. It supports [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]].

## Relations
- Parent: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]]

## Incoming edges
- [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]] -> `evidenced_by`
- [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
