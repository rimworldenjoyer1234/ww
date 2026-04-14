---
id: evidence-note-64
title: EV_p092_note_64_detection_objective_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 64 [Detection Objective]"
---

# EV_p092_note_64_detection_objective_001

## Evidence text
Note 64 [Detection Objective]

The Start-Up Test shall provide some assurance that the entropy source components are working as expected before they are used during normal operating conditions, and that no component has failed since the last time that the start-up tests were run. In particular, the TOE shall not output any internal random numbers before the Start-Up Test has been passed. The samples subjected to startup testing may be released. The entropy source's startup tests shall run the continuous health tests over at least 1024 consecutive samples.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.2 Start-Up Test. It supports [[Note_64_Detection_Objective|Note 64 [Detection Objective]]].

## Relations
- Parent: [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_64_Detection_Objective|Note 64 [Detection Objective]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_64_Detection_Objective|Note 64 [Detection Objective]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_64_Detection_Objective|Note 64 [Detection Objective]]]

## Incoming edges
- [[Note_64_Detection_Objective|Note 64 [Detection Objective]]] -> `evidenced_by`
- [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
