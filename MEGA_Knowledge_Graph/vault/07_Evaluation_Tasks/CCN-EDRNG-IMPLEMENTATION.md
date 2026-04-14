---
id: task-ccn-edrng-implementation
title: CCN-EDRNG-IMPLEMENTATION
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

# CCN-EDRNG-IMPLEMENTATION

## Task description
CCN-EDRNG CCN-EDRNG-IMPLEMENTATION EVALUATION TASK

The tester shall. verify, using I_VQ_DRNG (or I_90A), that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology at level CL2 or CL3. This task ensures that the TOE is correctly implemented, corresponds to its declared design, and complies with the applicable CCN cryptographic requirements.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]], [[CCN-EDRNG]]
- Children: [[EDRNG.01]], [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]], [[CCN-EDRNG]]
- Tests: [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]]
- Standards: None recorded.
- Evidence: [[EV_p117_ccn_edrng_implementation_001]]

## Evidence
- Pages 117 to 117: CCN-EDRNG CCN-EDRNG-IMPLEMENTATION EVALUATION TASK The tester shall. verify, using I_VQ_DRNG (or I_90A), that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology at level CL2 or CL3. This task ensures that the TOE is correctly implemented, corresponds to its declared design, and complies with the applicable CCN cryptographic requirements.
- Evidence notes: [[EV_p117_ccn_edrng_implementation_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p117_ccn_edrng_implementation_001]]
- `has_requirement` -> [[EDRNG.01]]
- `has_test` -> [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]]
- `part_of` -> [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]]

## Incoming edges
- [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-EDRNG]] -> `has_task`
- [[EDRNG.01]] -> `part_of`
- [[EV_p117_ccn_edrng_implementation_001]] -> `references`
- [[Table_60_Summary_of_CCN-EDRNG_Evaluation_Tasks|Table 60. Summary of CCN-EDRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
