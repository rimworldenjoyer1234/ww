---
id: evidence-note-56
title: EV_p086_note_56_fresh_entropy_001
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
  - "Note 56 [Fresh Entropy]"
---

# EV_p086_note_56_fresh_entropy_001

## Evidence text
Note 56 [Fresh Entropy]

The TOE shall input its intermediate random numbers into the DRNG post- processing component by its reseeding procedure or as additional input, and it shall be guaranteed that it never outputs more internal random number bits than indicated by the current value of the entropy counter. If the reseeding procedure is used to incorporate the intermediate random numbers, the state transition function of the DRNG shall be applied after the last internal random number has been generated. When the PTRNG starts, the internal state of the DRNG (used as the cryptographic post-processing component) has not yet received any entropy from the intermediate random numbers. Thus, only during start-up may a seeding procedure be used instead of a reseeding procedure. Note: The requirement [NPTRNG.03] shall be justified in the context of the seeding and reseeding procedures and/or the additional input mechanism of the DRNG component used by the TOE.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.3 DRNG Component. It supports [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]].

## Relations
- Parent: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]]

## Incoming edges
- [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]] -> `evidenced_by`
- [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
