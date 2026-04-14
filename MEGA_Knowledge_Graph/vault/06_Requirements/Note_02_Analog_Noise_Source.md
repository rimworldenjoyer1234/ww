---
id: note-02
title: "Note 2 [Analog Noise Source]"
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
  - Analog Noise Source
  - Note 2
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 2 [Analog Noise Source]

## Normative note
Note 2 [Analog Noise Source]

The functional design description shall clearly identify the Analog Noise Source as the component that harnesses the physical phenomenon which generates the inherent unpredictability of the PTRNG. This component shall not perform any digitization; its output is the raw random signal.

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
- Evidence: [[EV_p036_note_2_analog_noise_source_001]]

## Evidence
- Pages 36 to 36: Note 2 [Analog Noise Source] The functional design description shall clearly identify the Analog Noise Source as the component that harnesses the physical phenomenon which generates the inherent unpredictability of the PTRNG. This component shall not perform any digitization; its output is the raw random signal.
- Evidence notes: [[EV_p036_note_2_analog_noise_source_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p036_note_2_analog_noise_source_001]]
- `part_of` -> [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]]

## Incoming edges
- [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]] -> `constrained_by`
- [[PTRNG.01]] -> `constrained_by`
- [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-DESIGN]] -> `has_note`
- [[Table_2_Functional_Design_Review_Notes|Table 2. Functional Design Review – Notes]] -> `has_note`
- [[EV_p036_note_2_analog_noise_source_001]] -> `references`
