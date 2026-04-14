---
id: evidence-req-nptrng-03
title: EV_p086_nptrng_03_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 86
page_end: 86
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.1 DESIGN REVIEW
  - 4.4.1.1.3 DRNG Component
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
  - NPTRNG.03
---

# EV_p086_nptrng_03_001

## Evidence text
- The TOE shall [NPTRNG.03]: - Employ a DRNG that is compliant to the CCN-DRNG functionality class acting as its post-processing component, which takes the intermediate random numbers as input and outputs the internal random numbers. - Comply with the specific note listed in the table below:

DRNG Component CCN Class Notes CCN-NPTRNG Note 56

Table 24. DRNG Component – Notes

Note 56 [Fresh Entropy]

The TOE shall input its intermediate random numbers into the DRNG post- processing component by its reseeding procedure or as additional input, and it shall be guaranteed that it never outputs more internal random number bits than indicated by the current value of the entropy counter. If the reseeding procedure is used to incorporate the intermediate random numbers, the state transition function of the DRNG shall be applied after the last internal random number has been generated. When the PTRNG starts, the internal state of the DRNG (used as the cryptographic post-processing component) has not yet received any entropy from the intermediate random numbers. Thus, only during start-up may a seeding procedure be used instead of a reseeding procedure. Note: The requirement [NPTRNG.03] shall be justified in the context of the seeding and reseeding procedures and/or the additional input mechanism of the DRNG component used by the TOE.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.3 DRNG Component. It supports [[NPTRNG.03]].

## Relations
- Parent: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[NPTRNG.03]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[NPTRNG.03]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[NPTRNG.03]]

## Incoming edges
- [[NPTRNG.03]] -> `evidenced_by`
- [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
