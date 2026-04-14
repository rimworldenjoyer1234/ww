---
id: task-ccn-nptrng-design
title: CCN-NPTRNG-DESIGN
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 81
page_end: 81
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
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
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# CCN-NPTRNG-DESIGN

## Task description
CCN-NPTRNG CCN-NPTRNG-DESIGN EVALUATION TASK

The tester shall verify, using I_TDS_NP and I_IMP_NP, that the TOE architecture implements the required CCN-NPTRNG components, and that the software implementation faithfully corresponds to the declared design

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]], [[CCN-NPTRNG]]
- Children: [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]], [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]], [[Note_54_Mixing_Entropy|Note 54 [Mixing Entropy]]], [[Note_55_NTG.1.4|Note 55 [NTG.1.4]]], [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]], [[NPTRNG.01]], [[NPTRNG.02]], [[NPTRNG.03]], [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]], [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]], [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]], [[CCN-NPTRNG]]
- Tests: [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]], [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]], [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]]
- Standards: None recorded.
- Evidence: [[EV_p081_ccn_nptrng_design_001]]

## Evidence
- Pages 81 to 81: CCN-NPTRNG CCN-NPTRNG-DESIGN EVALUATION TASK The tester shall verify, using I_TDS_NP and I_IMP_NP, that the TOE architecture implements the required CCN-NPTRNG components, and that the software implementation faithfully corresponds to the declared design
- Evidence notes: [[EV_p081_ccn_nptrng_design_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p081_ccn_nptrng_design_001]]
- `has_note` -> [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]]
- `has_note` -> [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]]
- `has_note` -> [[Note_54_Mixing_Entropy|Note 54 [Mixing Entropy]]]
- `has_note` -> [[Note_55_NTG.1.4|Note 55 [NTG.1.4]]]
- `has_note` -> [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]]
- `has_requirement` -> [[NPTRNG.01]]
- `has_requirement` -> [[NPTRNG.02]]
- `has_requirement` -> [[NPTRNG.03]]
- `has_test` -> [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]]
- `has_test` -> [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]]
- `has_test` -> [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]]
- `part_of` -> [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]]

## Incoming edges
- [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-NPTRNG]] -> `has_task`
- [[NPTRNG.01]] -> `part_of`
- [[NPTRNG.02]] -> `part_of`
- [[NPTRNG.03]] -> `part_of`
- [[EV_p081_ccn_nptrng_design_001]] -> `references`
- [[Table_58_Summary_of_CCN-NPTRNG_Evaluation_Tasks|Table 58. Summary of CCN-NPTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
