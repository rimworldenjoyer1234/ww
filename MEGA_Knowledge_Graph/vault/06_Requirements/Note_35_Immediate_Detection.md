---
id: note-35
title: "Note 35 [Immediate Detection]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 58
page_end: 59
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.2 Total Failure Test
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Immediate Detection
  - Note 35
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 35 [Immediate Detection]

## Normative note
Note 35 [Immediate Detection]

The Total Failure Test shall detect a complete failure of the noise source as soon as possible, preventing the output of internal random numbers with Note 35 [Immediate Detection] (essentially) zero entropy. The test shall act on the raw random numbers or even before.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.2 Total Failure Test.

## Relations
- Parent: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]], [[CCN-PTRNG]], [[CCN-PTRNG-HEALTH]], [[Table_12_Total_Failure_Test_Notes|Table 12. Total Failure Test – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p058_note_35_immediate_detection_001]]

## Evidence
- Pages 58 to 59: Note 35 [Immediate Detection] The Total Failure Test shall detect a complete failure of the noise source as soon as possible, preventing the output of internal random numbers with Note 35 [Immediate Detection] (essentially) zero entropy. The test shall act on the raw random numbers or even before.
- Evidence notes: [[EV_p058_note_35_immediate_detection_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p058_note_35_immediate_detection_001]]
- `part_of` -> [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]]

## Incoming edges
- [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]] -> `constrained_by`
- [[PTRNG.13]] -> `constrained_by`
- [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-HEALTH]] -> `has_note`
- [[Table_12_Total_Failure_Test_Notes|Table 12. Total Failure Test – Notes]] -> `has_note`
- [[EV_p058_note_35_immediate_detection_001]] -> `references`
