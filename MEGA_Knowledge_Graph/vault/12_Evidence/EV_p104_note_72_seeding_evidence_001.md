---
id: evidence-note-72
title: EV_p104_note_72_seeding_evidence_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 104
page_end: 104
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 5.4.1.2.2 Seeding Procedure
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
  - "Note 72 [Seeding Evidence]"
---

# EV_p104_note_72_seeding_evidence_001

## Evidence text
Note 72 [Seeding Evidence]

The seeding procedure shall be supported by evidence covering: - The algorithmic description of the procedure. - The interfaces (logical or physical) used to receive and inject the seed material into the TOE. - The conditions under which the procedure is triggered (e.g., at startup, on demand). - The implemented protections or error-handling mechanisms for invalid or insufficient seed material. - The impact of the seeding procedure on the entropy of the effective internal state.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.2 Seeding Procedure. It supports [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]].

## Relations
- Parent: [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]]

## Incoming edges
- [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]] -> `evidenced_by`
- [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
