---
id: note-72
title: "Note 72 [Seeding Evidence]"
type: note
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
aliases:
  - Note 72
  - Seeding Evidence
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 72 [Seeding Evidence]

## Normative note
Note 72 [Seeding Evidence]

The seeding procedure shall be supported by evidence covering: - The algorithmic description of the procedure. - The interfaces (logical or physical) used to receive and inject the seed material into the TOE. - The conditions under which the procedure is triggered (e.g., at startup, on demand). - The implemented protections or error-handling mechanisms for invalid or insufficient seed material. - The impact of the seeding procedure on the entropy of the effective internal state.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.2 Seeding Procedure.

## Relations
- Parent: [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]], [[CCN-DRNG]], [[CCN-DRNG-ENTROPY]], [[Table_33_Seeding_Procedure_Notes|Table 33. Seeding Procedure – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p104_note_72_seeding_evidence_001]]

## Evidence
- Pages 104 to 104: Note 72 [Seeding Evidence] The seeding procedure shall be supported by evidence covering: - The algorithmic description of the procedure. - The interfaces (logical or physical) used to receive and inject the seed material into the TOE. - The conditions under which the procedure is triggered (e.g., at startup, on demand). - The implemented protections or error-handling mechanisms for invalid or insufficient seed material. - The impact of the seeding procedure on the entropy of the effective internal state. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p104_note_72_seeding_evidence_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p104_note_72_seeding_evidence_001]]
- `part_of` -> [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]]

## Incoming edges
- [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]] -> `constrained_by`
- [[DRNG.03]] -> `constrained_by`
- [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-ENTROPY]] -> `has_note`
- [[Table_33_Seeding_Procedure_Notes|Table 33. Seeding Procedure – Notes]] -> `has_note`
- [[EV_p104_note_72_seeding_evidence_001]] -> `references`
