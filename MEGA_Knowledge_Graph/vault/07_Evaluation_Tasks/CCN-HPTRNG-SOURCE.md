---
id: task-ccn-hptrng-source
title: CCN-HPTRNG-SOURCE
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

# CCN-HPTRNG-SOURCE

## Task description
CCN-HPTRNG CCN-HPTRNG-SOURCE EVALUATION TASK

The tester shall perform an evaluation of the inner PTRNG component in accordance with the present methodology to confirm that it belongs to the CCN-PTRNG functionality class or verify that the TOE uses a previously certified CCN-PTRNG to generate intermediate random numbers.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[CCN-HPTRNG]]
- Children: [[Note_48_Inner_PTRNG_Health|Note 48 [Inner PTRNG Health]]], [[HPTRNG.02]], [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[CCN-HPTRNG]]
- Tests: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]
- Standards: None recorded.
- Evidence: [[EV_p068_ccn_hptrng_source_001]]

## Evidence
- Pages 68 to 68: CCN-HPTRNG CCN-HPTRNG-SOURCE EVALUATION TASK The tester shall perform an evaluation of the inner PTRNG component in accordance with the present methodology to confirm that it belongs to the CCN-PTRNG functionality class or verify that the TOE uses a previously certified CCN-PTRNG to generate intermediate random numbers.
- Evidence notes: [[EV_p068_ccn_hptrng_source_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p068_ccn_hptrng_source_001]]
- `has_note` -> [[Note_48_Inner_PTRNG_Health|Note 48 [Inner PTRNG Health]]]
- `has_requirement` -> [[HPTRNG.02]]
- `has_test` -> [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]
- `part_of` -> [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]]

## Incoming edges
- [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-HPTRNG]] -> `has_task`
- [[HPTRNG.02]] -> `part_of`
- [[EV_p068_ccn_hptrng_source_001]] -> `references`
- [[Table_57_Summary_of_CCN-HPTRNG_Evaluation_Tasks|Table 57. Summary of CCN-HPTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
