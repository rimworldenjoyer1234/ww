---
id: task-ccn-edrng-entropy
title: CCN-EDRNG-ENTROPY
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 117
page_end: 117
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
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
owner_class: CCN-EDRNG
extraction_confidence: high
---

# CCN-EDRNG-ENTROPY

## Task description
CCN-EDRNG CCN-EDRNG-ENTROPY EVALUATION TASK

The tester shall review I_VQ_DRNG (or I_90A), to verify that the TOE obtains its seed material from a PTRNG that belongs to either CCN-PTRNG class or CCN- HPTRNG class.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]], [[CCN-EDRNG]]
- Children: [[EDRNG.02]], [[EDRNG.03]], [[EDRNG.04]], [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]], [[CCN-EDRNG-ENTROPY_Seeding|CCN-EDRNG-ENTROPY/Seeding]], [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]], [[CCN-EDRNG]]
- Tests: [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]], [[CCN-EDRNG-ENTROPY_Seeding|CCN-EDRNG-ENTROPY/Seeding]], [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]]
- Standards: None recorded.
- Evidence: [[EV_p117_ccn_edrng_entropy_001]]

## Evidence
- Pages 117 to 117: CCN-EDRNG CCN-EDRNG-ENTROPY EVALUATION TASK The tester shall review I_VQ_DRNG (or I_90A), to verify that the TOE obtains its seed material from a PTRNG that belongs to either CCN-PTRNG class or CCN- HPTRNG class.
- Evidence notes: [[EV_p117_ccn_edrng_entropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p117_ccn_edrng_entropy_001]]
- `has_requirement` -> [[EDRNG.02]]
- `has_requirement` -> [[EDRNG.03]]
- `has_requirement` -> [[EDRNG.04]]
- `has_test` -> [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]]
- `has_test` -> [[CCN-EDRNG-ENTROPY_Seeding|CCN-EDRNG-ENTROPY/Seeding]]
- `has_test` -> [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]]
- `part_of` -> [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]]

## Incoming edges
- [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-EDRNG]] -> `has_task`
- [[EDRNG.02]] -> `part_of`
- [[EDRNG.03]] -> `part_of`
- [[EDRNG.04]] -> `part_of`
- [[EV_p117_ccn_edrng_entropy_001]] -> `references`
- [[Table_60_Summary_of_CCN-EDRNG_Evaluation_Tasks|Table 60. Summary of CCN-EDRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
