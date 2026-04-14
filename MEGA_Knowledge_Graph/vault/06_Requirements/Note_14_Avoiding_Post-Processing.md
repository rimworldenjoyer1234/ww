---
id: note-14
title: "Note 14 [Avoiding Post-Processing]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 43
page_end: 43
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.2 Digital Stochastic Model
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Avoiding Post-Processing
  - Note 14
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 14 [Avoiding Post-Processing]

## Normative note
Note 14 [Avoiding Post-Processing]

The digitization process shall not introduce deterministic components beyond the required quantization itself; it shall not include adaptive logic, memory elements, or any form of post-processing (e.g., hash functions, XORs, LFSRs).

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.2 Digital Stochastic Model.

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[CCN-PTRNG]], [[CCN-PTRNG-MODEL]], [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p043_note_14_avoiding_post_processing_001]]

## Evidence
- Pages 43 to 43: Note 14 [Avoiding Post-Processing] The digitization process shall not introduce deterministic components beyond the required quantization itself; it shall not include adaptive logic, memory elements, or any form of post-processing (e.g., hash functions, XORs, LFSRs).
- Evidence notes: [[EV_p043_note_14_avoiding_post_processing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p043_note_14_avoiding_post_processing_001]]
- `part_of` -> [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]

## Incoming edges
- [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]] -> `constrained_by`
- [[PTRNG.04]] -> `constrained_by`
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]] -> `has_note`
- [[EV_p043_note_14_avoiding_post_processing_001]] -> `references`
