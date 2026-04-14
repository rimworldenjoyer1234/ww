---
id: task-ccn-hptrng-design
title: CCN-HPTRNG-DESIGN
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 68
page_end: 68
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_task
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# CCN-HPTRNG-DESIGN

## Task description
CCN-HPTRNG CCN-HPTRNG-DESIGN EVALUATION TASK

The tester shall review I_HPTRNG to verify that the TOE is designed as a composite construction integrating an inner PTRNG acting as entropy source and a DRNG post -processing component, and that the interface between both components is clearly described and faithfully implemented.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[CCN-HPTRNG]]
- Children: [[Note_47_Integration_Evidence|Note 47 [Integration Evidence]]], [[HPTRNG.01]], [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[CCN-HPTRNG]]
- Tests: [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]]
- Standards: None recorded.
- Evidence: [[EV_p068_ccn_hptrng_design_001]]

## Evidence
- Pages 68 to 68: CCN-HPTRNG CCN-HPTRNG-DESIGN EVALUATION TASK The tester shall review I_HPTRNG to verify that the TOE is designed as a composite construction integrating an inner PTRNG acting as entropy source and a DRNG post -processing component, and that the interface between both components is clearly described and faithfully implemented.
- Evidence notes: [[EV_p068_ccn_hptrng_design_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p068_ccn_hptrng_design_001]]
- `has_note` -> [[Note_47_Integration_Evidence|Note 47 [Integration Evidence]]]
- `has_requirement` -> [[HPTRNG.01]]
- `has_test` -> [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]]
- `part_of` -> [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]]

## Incoming edges
- [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-HPTRNG]] -> `has_task`
- [[HPTRNG.01]] -> `part_of`
- [[EV_p068_ccn_hptrng_design_001]] -> `references`
- [[Table_57_Summary_of_CCN-HPTRNG_Evaluation_Tasks|Table 57. Summary of CCN-HPTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
