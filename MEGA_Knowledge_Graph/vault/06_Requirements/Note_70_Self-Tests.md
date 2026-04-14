---
id: note-70
title: "Note 70 [Self-Tests]"
type: note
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
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 70
  - Self-Tests
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 70 [Self-Tests]

## Normative note
Note 70 [Self-Tests]

As part of the CCN-SELFTEST evaluation task defined in the [CCN-MEMeC] methodology, the TOE shall execute the implemented self-tests prior to the output of any internal random number.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.1 DRNG IMPLEMENTATION, 5.4.1.1.1 Cryptographic Evaluation.

## Relations
- Parent: [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]], [[CCN-DRNG]], [[CCN-DRNG-IMPLEMENTATION]], [[Table_32_Cryptographic_Evaluation_Notes|Table 32. Cryptographic Evaluation – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p103_note_70_self_tests_001]]

## Evidence
- Pages 103 to 103: Note 70 [Self-Tests] As part of the CCN-SELFTEST evaluation task defined in the [CCN-MEMeC] methodology, the TOE shall execute the implemented self-tests prior to the output of any internal random number. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p103_note_70_self_tests_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p103_note_70_self_tests_001]]
- `part_of` -> [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]]

## Incoming edges
- [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]] -> `constrained_by`
- [[DRNG.01]] -> `constrained_by`
- [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-IMPLEMENTATION]] -> `has_note`
- [[Table_32_Cryptographic_Evaluation_Notes|Table 32. Cryptographic Evaluation – Notes]] -> `has_note`
- [[EV_p103_note_70_self_tests_001]] -> `references`
