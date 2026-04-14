---
id: task-ccn-drng-implementation
title: CCN-DRNG-IMPLEMENTATION
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 100
page_end: 100
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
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
owner_class: CCN-DRNG
extraction_confidence: high
---

# CCN-DRNG-IMPLEMENTATION

## Task description
CCN-DRNG CCN-DRNG-IMPLEMENTATION EVALUATION TASK

The tester shall. verify, using I_VQ_DRNG (or I_90A), that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology at level CL2 or CL3. This task ensures that the TOE is correctly implemented, corresponds to its declared design, and complies with the applicable CCN cryptographic requirements.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[CCN-DRNG]]
- Children: [[Note_70_Self-Tests|Note 70 [Self-Tests]]], [[DRNG.01]], [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[CCN-DRNG]]
- Tests: [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]]
- Standards: None recorded.
- Evidence: [[EV_p100_ccn_drng_implementation_001]]

## Evidence
- Pages 100 to 100: CCN-DRNG CCN-DRNG-IMPLEMENTATION EVALUATION TASK The tester shall. verify, using I_VQ_DRNG (or I_90A), that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology at level CL2 or CL3. This task ensures that the TOE is correctly implemented, corresponds to its declared design, and complies with the applicable CCN cryptographic requirements.
- Evidence notes: [[EV_p100_ccn_drng_implementation_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p100_ccn_drng_implementation_001]]
- `has_note` -> [[Note_70_Self-Tests|Note 70 [Self-Tests]]]
- `has_requirement` -> [[DRNG.01]]
- `has_test` -> [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]]
- `part_of` -> [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]]

## Incoming edges
- [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-DRNG]] -> `has_task`
- [[DRNG.01]] -> `part_of`
- [[EV_p100_ccn_drng_implementation_001]] -> `references`
- [[Table_59_Summary_of_CCN-DRNG_Evaluation_Tasks|Table 59. Summary of CCN-DRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
