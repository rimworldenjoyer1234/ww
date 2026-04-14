---
id: task-ccn-ptrng-design
title: CCN-PTRNG-DESIGN
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 32
page_end: 32
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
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
owner_class: CCN-PTRNG
extraction_confidence: high
---

# CCN-PTRNG-DESIGN

## Task description
CCN-PTRNG CCN-PTRNG-DESIGN EVALUATION TASK

The tester shall verify, using I_TDS and I_IMP, that the TOE architecture is composed of the required CCN-PTRNG functional blocks, and that the physical implementation of the design faithfully corresponds to the declared functional description.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Children: [[Note_01_Functional_Design_Description|Note 1 [Functional Design Description]]], [[Note_02_Analog_Noise_Source|Note 2 [Analog Noise Source]]], [[Note_03_Digitizer|Note 3 [Digitizer]]], [[Note_04_Post-Processing_Block|Note 4 [Post-Processing Block]]], [[Note_05_Health_Tests_Block|Note 5 [Health Tests Block]]], [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]], [[PTRNG.01]], [[PTRNG.02]], [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]], [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Tests: [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]], [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]]
- Standards: None recorded.
- Evidence: [[EV_p032_ccn_ptrng_design_001]]

## Evidence
- Pages 32 to 32: CCN-PTRNG CCN-PTRNG-DESIGN EVALUATION TASK The tester shall verify, using I_TDS and I_IMP, that the TOE architecture is composed of the required CCN-PTRNG functional blocks, and that the physical implementation of the design faithfully corresponds to the declared functional description.
- Evidence notes: [[EV_p032_ccn_ptrng_design_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p032_ccn_ptrng_design_001]]
- `has_note` -> [[Note_01_Functional_Design_Description|Note 1 [Functional Design Description]]]
- `has_note` -> [[Note_02_Analog_Noise_Source|Note 2 [Analog Noise Source]]]
- `has_note` -> [[Note_03_Digitizer|Note 3 [Digitizer]]]
- `has_note` -> [[Note_04_Post-Processing_Block|Note 4 [Post-Processing Block]]]
- `has_note` -> [[Note_05_Health_Tests_Block|Note 5 [Health Tests Block]]]
- `has_note` -> [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]]
- `has_requirement` -> [[PTRNG.01]]
- `has_requirement` -> [[PTRNG.02]]
- `has_test` -> [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]]
- `has_test` -> [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]]
- `part_of` -> [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]]

## Incoming edges
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-PTRNG]] -> `has_task`
- [[PTRNG.01]] -> `part_of`
- [[PTRNG.02]] -> `part_of`
- [[EV_p032_ccn_ptrng_design_001]] -> `references`
- [[Table_56_Summary_of_CCN-PTRNG_Evaluation_Tasks|Table 56. Summary of CCN-PTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
