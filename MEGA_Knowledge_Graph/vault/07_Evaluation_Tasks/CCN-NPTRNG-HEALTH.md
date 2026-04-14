---
id: task-ccn-nptrng-health
title: CCN-NPTRNG-HEALTH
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

# CCN-NPTRNG-HEALTH

## Task description
CCN-NPTRNG CCN-NPTRNG-HEALTH EVALUATION TASK

The tester shall examine I_HEALTH_NP and verify that the TOE applies: - Continuous Tests capable of effectively detecting entropy degradations and total failures. - A Start-Up Test that prevents the generation of internal random numbers until successfully passed.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]], [[CCN-NPTRNG]]
- Children: [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]], [[Note_62_Failure_Modes|Note 62 [Failure Modes]]], [[Note_63_Performance_Justification_-_NP|Note 63 [Performance Justification - NP]]], [[Note_64_Detection_Objective|Note 64 [Detection Objective]]], [[Note_65_Start-Up_Test_Specifications|Note 65 [Start-Up Test Specifications]]], [[Note_66_Known_Answer_Test|Note 66 [Known Answer Test]]], [[Note_67_Health_Testing_Alarms|Note 67 [Health Testing Alarms]]], [[NPTRNG.06]], [[NPTRNG.07]], [[NPTRNG.08]], [[NPTRNG.09]], [[CCN-NPTRNG-HEALTH_Alarms|CCN-NPTRNG-HEALTH/Alarms]], [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]], [[CCN-NPTRNG-HEALTH_StartUp|CCN-NPTRNG-HEALTH/StartUp]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]], [[CCN-NPTRNG]]
- Tests: [[CCN-NPTRNG-HEALTH_Alarms|CCN-NPTRNG-HEALTH/Alarms]], [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]], [[CCN-NPTRNG-HEALTH_StartUp|CCN-NPTRNG-HEALTH/StartUp]]
- Standards: None recorded.
- Evidence: [[EV_p081_ccn_nptrng_health_001]]

## Evidence
- Pages 81 to 81: CCN-NPTRNG CCN-NPTRNG-HEALTH EVALUATION TASK The tester shall examine I_HEALTH_NP and verify that the TOE applies: - Continuous Tests capable of effectively detecting entropy degradations and total failures. - A Start-Up Test that prevents the generation of internal random numbers until successfully passed.
- Evidence notes: [[EV_p081_ccn_nptrng_health_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p081_ccn_nptrng_health_001]]
- `has_note` -> [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]]
- `has_note` -> [[Note_62_Failure_Modes|Note 62 [Failure Modes]]]
- `has_note` -> [[Note_63_Performance_Justification_-_NP|Note 63 [Performance Justification - NP]]]
- `has_note` -> [[Note_64_Detection_Objective|Note 64 [Detection Objective]]]
- `has_note` -> [[Note_65_Start-Up_Test_Specifications|Note 65 [Start-Up Test Specifications]]]
- `has_note` -> [[Note_66_Known_Answer_Test|Note 66 [Known Answer Test]]]
- `has_note` -> [[Note_67_Health_Testing_Alarms|Note 67 [Health Testing Alarms]]]
- `has_requirement` -> [[NPTRNG.06]]
- `has_requirement` -> [[NPTRNG.07]]
- `has_requirement` -> [[NPTRNG.08]]
- `has_requirement` -> [[NPTRNG.09]]
- `has_test` -> [[CCN-NPTRNG-HEALTH_Alarms|CCN-NPTRNG-HEALTH/Alarms]]
- `has_test` -> [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]]
- `has_test` -> [[CCN-NPTRNG-HEALTH_StartUp|CCN-NPTRNG-HEALTH/StartUp]]
- `part_of` -> [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]]

## Incoming edges
- [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-NPTRNG]] -> `has_task`
- [[NPTRNG.06]] -> `part_of`
- [[NPTRNG.07]] -> `part_of`
- [[NPTRNG.08]] -> `part_of`
- [[NPTRNG.09]] -> `part_of`
- [[EV_p081_ccn_nptrng_health_001]] -> `references`
- [[Table_58_Summary_of_CCN-NPTRNG_Evaluation_Tasks|Table 58. Summary of CCN-NPTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
