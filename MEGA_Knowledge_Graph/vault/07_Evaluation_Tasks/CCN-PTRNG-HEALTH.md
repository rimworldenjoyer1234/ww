---
id: task-ccn-ptrng-health
title: CCN-PTRNG-HEALTH
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 33
page_end: 33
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

# CCN-PTRNG-HEALTH

## Task description
CCN-PTRNG CCN-PTRNG-HEALTH EVALUATION TASK

The tester shall examine I_HEALTH and verify that the TOE applies: - An Online Test tailored to the stochastic model capable of effectively detecting entropy degradations. - A Start-Up Test that prevents the generation of internal random numbers until successfully passed. - A Total Failure Test designed to detect catastrophic failures of the noise source based on a study of its failure modes.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Children: [[Note_31_Tailored_to_the_Stochastic_Model|Note 31 [Tailored to the Stochastic Model]]], [[Note_32_Performance_Justification|Note 32 [Performance Justification]]], [[Note_33_Testing_Real_Parameters|Note 33 [Testing Real Parameters]]], [[Note_34_Sufficiently_Soon|Note 34 [Sufficiently Soon]]], [[Note_35_Immediate_Detection|Note 35 [Immediate Detection]]], [[Note_36_Failure_Modes|Note 36 [Failure Modes]]], [[Note_37_Implementation|Note 37 [Implementation]]], [[Note_38_Warm-Up|Note 38 [Warm-Up]]], [[Note_39_Detection_Objective|Note 39 [Detection Objective]]], [[Note_40_Known_Answer_Test|Note 40 [Known Answer Test]]], [[Note_41_Health_Testing_Alarms|Note 41 [Health Testing Alarms]]], [[PTRNG.12]], [[PTRNG.13]], [[PTRNG.14]], [[PTRNG.15]], [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]], [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]], [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]], [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Tests: [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]], [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]], [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]], [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]]
- Standards: None recorded.
- Evidence: [[EV_p033_ccn_ptrng_health_001]]

## Evidence
- Pages 33 to 33: CCN-PTRNG CCN-PTRNG-HEALTH EVALUATION TASK The tester shall examine I_HEALTH and verify that the TOE applies: - An Online Test tailored to the stochastic model capable of effectively detecting entropy degradations. - A Start-Up Test that prevents the generation of internal random numbers until successfully passed. - A Total Failure Test designed to detect catastrophic failures of the noise source based on a study of its failure modes.
- Evidence notes: [[EV_p033_ccn_ptrng_health_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p033_ccn_ptrng_health_001]]
- `has_note` -> [[Note_31_Tailored_to_the_Stochastic_Model|Note 31 [Tailored to the Stochastic Model]]]
- `has_note` -> [[Note_32_Performance_Justification|Note 32 [Performance Justification]]]
- `has_note` -> [[Note_33_Testing_Real_Parameters|Note 33 [Testing Real Parameters]]]
- `has_note` -> [[Note_34_Sufficiently_Soon|Note 34 [Sufficiently Soon]]]
- `has_note` -> [[Note_35_Immediate_Detection|Note 35 [Immediate Detection]]]
- `has_note` -> [[Note_36_Failure_Modes|Note 36 [Failure Modes]]]
- `has_note` -> [[Note_37_Implementation|Note 37 [Implementation]]]
- `has_note` -> [[Note_38_Warm-Up|Note 38 [Warm-Up]]]
- `has_note` -> [[Note_39_Detection_Objective|Note 39 [Detection Objective]]]
- `has_note` -> [[Note_40_Known_Answer_Test|Note 40 [Known Answer Test]]]
- `has_note` -> [[Note_41_Health_Testing_Alarms|Note 41 [Health Testing Alarms]]]
- `has_requirement` -> [[PTRNG.12]]
- `has_requirement` -> [[PTRNG.13]]
- `has_requirement` -> [[PTRNG.14]]
- `has_requirement` -> [[PTRNG.15]]
- `has_test` -> [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]]
- `has_test` -> [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]]
- `has_test` -> [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]]
- `has_test` -> [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]]
- `part_of` -> [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]]

## Incoming edges
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-PTRNG]] -> `has_task`
- [[PTRNG.12]] -> `part_of`
- [[PTRNG.13]] -> `part_of`
- [[PTRNG.14]] -> `part_of`
- [[PTRNG.15]] -> `part_of`
- [[EV_p033_ccn_ptrng_health_001]] -> `references`
- [[Table_56_Summary_of_CCN-PTRNG_Evaluation_Tasks|Table 56. Summary of CCN-PTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
