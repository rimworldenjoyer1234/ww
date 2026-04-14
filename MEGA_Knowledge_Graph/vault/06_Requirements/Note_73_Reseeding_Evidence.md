---
id: note-73
title: "Note 73 [Reseeding Evidence]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 105
page_end: 105
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 5.4.1.2.3 Reseeding Procedure
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 73
  - Reseeding Evidence
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 73 [Reseeding Evidence]

## Normative note
Note 73 [Reseeding Evidence]

The reseeding procedure shall be supported by evidence covering: - The algorithmic description of the procedure. - The interfaces (logical or physical) used to receive and inject the seed material into the TOE. - The reseeding policy, including the conditions or thresholds that trigger the procedure, and the maximum seedlife permitted. - The implemented protections or error-handling mechanisms for invalid or insufficient seed material. - The impact of the reseeding procedure on the entropy of the effective internal state.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.3 Reseeding Procedure.

## Relations
- Parent: [[5.4.1.2.3_Reseeding_Procedure|5.4.1.2.3 Reseeding Procedure]], [[CCN-DRNG]], [[CCN-DRNG-ENTROPY]], [[Table_34_Reseeding_Procedure_Notes|Table 34. Reseeding Procedure – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p105_note_73_reseeding_evidence_001]]

## Evidence
- Pages 105 to 105: Note 73 [Reseeding Evidence] The reseeding procedure shall be supported by evidence covering: - The algorithmic description of the procedure. - The interfaces (logical or physical) used to receive and inject the seed material into the TOE. - The reseeding policy, including the conditions or thresholds that trigger the procedure, and the maximum seedlife permitted. - The implemented protections or error-handling mechanisms for invalid or insufficient seed material. - The impact of the reseeding procedure on the entropy of the effective internal state. - The tester shall perform the following...
- Evidence notes: [[EV_p105_note_73_reseeding_evidence_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p105_note_73_reseeding_evidence_001]]
- `part_of` -> [[5.4.1.2.3_Reseeding_Procedure|5.4.1.2.3 Reseeding Procedure]]

## Incoming edges
- [[CCN-DRNG-ENTROPY_Reseeding|CCN-DRNG-ENTROPY/Reseeding]] -> `constrained_by`
- [[DRNG.04]] -> `constrained_by`
- [[5.4.1.2.3_Reseeding_Procedure|5.4.1.2.3 Reseeding Procedure]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-ENTROPY]] -> `has_note`
- [[Table_34_Reseeding_Procedure_Notes|Table 34. Reseeding Procedure – Notes]] -> `has_note`
- [[EV_p105_note_73_reseeding_evidence_001]] -> `references`
