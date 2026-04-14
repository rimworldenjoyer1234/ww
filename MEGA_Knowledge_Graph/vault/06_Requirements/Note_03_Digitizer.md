---
id: note-03
title: "Note 3 [Digitizer]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 36
page_end: 36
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
  - Digitizer
  - Note 3
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 3 [Digitizer]

## Normative note
Note 3 [Digitizer]

The functional design description shall clearly identify the digitizer as the component that transforms the raw random signal into the raw random numbers. No post-processing component beyond the required quantization itself shall be implemented as part of the digitizer. The Analog Noise Source, together with the digitizer, shall be identified as the Noise Source.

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
- Evidence: [[EV_p036_note_3_digitizer_001]]

## Evidence
- Pages 36 to 36: Note 3 [Digitizer] The functional design description shall clearly identify the digitizer as the component that transforms the raw random signal into the raw random numbers. No post-processing component beyond the required quantization itself shall be implemented as part of the digitizer. The Analog Noise Source, together with the digitizer, shall be identified as the Noise Source.
- Evidence notes: [[EV_p036_note_3_digitizer_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p036_note_3_digitizer_001]]
- `part_of` -> [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]]

## Incoming edges
- [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]] -> `constrained_by`
- [[PTRNG.01]] -> `constrained_by`
- [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-DESIGN]] -> `has_note`
- [[Table_2_Functional_Design_Review_Notes|Table 2. Functional Design Review – Notes]] -> `has_note`
- [[EV_p036_note_3_digitizer_001]] -> `references`
