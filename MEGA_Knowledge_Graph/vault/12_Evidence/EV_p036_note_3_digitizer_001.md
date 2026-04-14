---
id: evidence-note-03
title: EV_p036_note_3_digitizer_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 3 [Digitizer]"
---

# EV_p036_note_3_digitizer_001

## Evidence text
Note 3 [Digitizer]

The functional design description shall clearly identify the digitizer as the component that transforms the raw random signal into the raw random numbers. No post-processing component beyond the required quantization itself shall be implemented as part of the digitizer. The Analog Noise Source, together with the digitizer, shall be identified as the Noise Source.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.1 PTRNG DESIGN, 2.4.1.1.1 Functional Design Review. It supports [[Note_03_Digitizer|Note 3 [Digitizer]]].

## Relations
- Parent: [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_03_Digitizer|Note 3 [Digitizer]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_03_Digitizer|Note 3 [Digitizer]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_03_Digitizer|Note 3 [Digitizer]]]

## Incoming edges
- [[Note_03_Digitizer|Note 3 [Digitizer]]] -> `evidenced_by`
- [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
