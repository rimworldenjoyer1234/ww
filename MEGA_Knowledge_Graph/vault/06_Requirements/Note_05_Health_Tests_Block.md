---
id: note-05
title: "Note 5 [Health Tests Block]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 36
page_end: 37
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.1 PTRNG DESIGN
  - 2.4.1.1.1 Functional Design Review
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Health Tests Block
  - Note 5
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 5 [Health Tests Block]

## Normative note
Note 5 [Health Tests Block]

The functional design description shall clearly identify the Health Tests Block as the component implementing Start-Up Test, Online Test, and the Total Failure Test. Note 5 [Health Tests Block] These tests shall operate on the raw random numbers or on realizations of analog random variables from the analog signal. In no case shall these tests be applied to the Internal Random Numbers.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.1 PTRNG DESIGN, 2.4.1.1.1 Functional Design Review.

## Relations
- Parent: [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]], [[CCN-PTRNG]], [[CCN-PTRNG-DESIGN]], [[Table_2_Functional_Design_Review_Notes|Table 2. Functional Design Review – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p036_note_5_health_tests_block_001]]

## Evidence
- Pages 36 to 37: Note 5 [Health Tests Block] The functional design description shall clearly identify the Health Tests Block as the component implementing Start-Up Test, Online Test, and the Total Failure Test. Note 5 [Health Tests Block] These tests shall operate on the raw random numbers or on realizations of analog random variables from the analog signal. In no case shall these tests be applied to the Internal Random Numbers.
- Evidence notes: [[EV_p036_note_5_health_tests_block_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p036_note_5_health_tests_block_001]]
- `part_of` -> [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]]

## Incoming edges
- [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]] -> `constrained_by`
- [[PTRNG.01]] -> `constrained_by`
- [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-DESIGN]] -> `has_note`
- [[Table_2_Functional_Design_Review_Notes|Table 2. Functional Design Review – Notes]] -> `has_note`
- [[EV_p036_note_5_health_tests_block_001]] -> `references`
