---
id: note-64
title: "Note 64 [Detection Objective]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 92
page_end: 92
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.2 Start-Up Test
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 64
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 64 [Detection Objective]

## Normative note
Note 64 [Detection Objective]

The Start-Up Test shall provide some assurance that the entropy source components are working as expected before they are used during normal operating conditions, and that no component has failed since the last time that the start-up tests were run. In particular, the TOE shall not output any internal random numbers before the Start-Up Test has been passed. The samples subjected to startup testing may be released. The entropy source's startup tests shall run the continuous health tests over at least 1024 consecutive samples.

## Role in Source Document
This note is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.2 Start-Up Test.

## Relations
- Parent: [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]], [[CCN-NPTRNG]], [[CCN-NPTRNG-HEALTH]], [[Table_28_Start-Up_Test_Notes|Table 28. Start-Up Test – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p092_note_64_detection_objective_001]]

## Evidence
- Pages 92 to 92: Note 64 [Detection Objective] The Start-Up Test shall provide some assurance that the entropy source components are working as expected before they are used during normal operating conditions, and that no component has failed since the last time that the start-up tests were run. In particular, the TOE shall not output any internal random numbers before the Start-Up Test has been passed. The samples subjected to startup testing may be released. The entropy source's startup tests shall run the continuous health tests over at least 1024 consecutive samples.
- Evidence notes: [[EV_p092_note_64_detection_objective_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p092_note_64_detection_objective_001]]
- `part_of` -> [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]]

## Incoming edges
- [[CCN-NPTRNG-HEALTH_StartUp|CCN-NPTRNG-HEALTH/StartUp]] -> `constrained_by`
- [[NPTRNG.07]] -> `constrained_by`
- [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-HEALTH]] -> `has_note`
- [[Table_28_Start-Up_Test_Notes|Table 28. Start-Up Test – Notes]] -> `has_note`
- [[EV_p092_note_64_detection_objective_001]] -> `references`
