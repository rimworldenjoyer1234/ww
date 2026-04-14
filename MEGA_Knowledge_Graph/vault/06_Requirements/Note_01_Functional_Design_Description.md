---
id: note-01
title: "Note 1 [Functional Design Description]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 35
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
  - Functional Design Description
  - Note 1
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 1 [Functional Design Description]

## Normative note
Note 1 [Functional Design Description]

The functional design description shall: - Clearly identify and describe the blocks that constitute the required structure of a CCN-PTRNG (see the specific notes below) and explicitly define the boundary of the TOE. - Describe the internal operation of each block and its high-level interactions with the rest (data and control flows), providing sufficient detail to understand their joint contribution to the generation of internal random numbers that fulfill the requirements of this evaluation. - Specify the operational conditions under which the PTRNG is expected to operate, covering the entire admissible range of environmental conditions and the concrete operational environment. - Ensure consistency with the rest of the evaluation inputs. Note 1 [Functional Design Description] - Enable traceability with the implementation evidence provided in I_IMP.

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
- Evidence: [[EV_p035_note_1_functional_design_description_001]]

## Evidence
- Pages 35 to 36: Note 1 [Functional Design Description] The functional design description shall: - Clearly identify and describe the blocks that constitute the required structure of a CCN-PTRNG (see the specific notes below) and explicitly define the boundary of the TOE. - Describe the internal operation of each block and its high-level interactions with the rest (data and control flows), providing sufficient detail to understand their joint contribution to the generation of internal random numbers that fulfill the requirements of this evaluation. - Specify the operational conditions under which the PTRNG i...
- Evidence notes: [[EV_p035_note_1_functional_design_description_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p035_note_1_functional_design_description_001]]
- `part_of` -> [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]]

## Incoming edges
- [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]] -> `constrained_by`
- [[PTRNG.01]] -> `constrained_by`
- [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-DESIGN]] -> `has_note`
- [[Table_2_Functional_Design_Review_Notes|Table 2. Functional Design Review – Notes]] -> `has_note`
- [[EV_p035_note_1_functional_design_description_001]] -> `references`
