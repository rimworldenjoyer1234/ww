---
id: task-ccn-ptrng-blackbox
title: CCN-PTRNG-BLACKBOX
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

# CCN-PTRNG-BLACKBOX

## Task description
CCN-PTRNG CCN-PTRNG-BLACKBOX EVALUATION TASK

The tester shall verify, using I_TEST, that the vendor has properly applied the black-box statistical tests required by AIS-31 and [SP 800-90B] to the TOE’s random outputs across the entire admissible range of environmental conditions. The tester shall repeat the tests using the provided datasets to validate the reported results.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Children: [[Note_42_Validation_Conditions|Note 42 [Validation Conditions]]], [[Note_43_AIS-31_Test_Suite|Note 43 [AIS-31 Test Suite]]], [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]], [[Note_45_Block_Assessment|Note 45 [Block Assessment]]], [[Note_46_Restart_Assessment|Note 46 [Restart Assessment]]], [[PTRNG.16]], [[PTRNG.17]], [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]], [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]]
- Related concepts: [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]], [[CCN-PTRNG]]
- Tests: [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]], [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]]
- Standards: None recorded.
- Evidence: [[EV_p033_ccn_ptrng_blackbox_001]]

## Evidence
- Pages 33 to 33: CCN-PTRNG CCN-PTRNG-BLACKBOX EVALUATION TASK The tester shall verify, using I_TEST, that the vendor has properly applied the black-box statistical tests required by AIS-31 and [SP 800-90B] to the TOE’s random outputs across the entire admissible range of environmental conditions. The tester shall repeat the tests using the provided datasets to validate the reported results.
- Evidence notes: [[EV_p033_ccn_ptrng_blackbox_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p033_ccn_ptrng_blackbox_001]]
- `has_note` -> [[Note_42_Validation_Conditions|Note 42 [Validation Conditions]]]
- `has_note` -> [[Note_43_AIS-31_Test_Suite|Note 43 [AIS-31 Test Suite]]]
- `has_note` -> [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]]
- `has_note` -> [[Note_45_Block_Assessment|Note 45 [Block Assessment]]]
- `has_note` -> [[Note_46_Restart_Assessment|Note 46 [Restart Assessment]]]
- `has_requirement` -> [[PTRNG.16]]
- `has_requirement` -> [[PTRNG.17]]
- `has_test` -> [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]]
- `has_test` -> [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]]
- `inspired_by` -> [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]]
- `part_of` -> [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]]

## Incoming edges
- [[2.4_CCN-PTRNG_EVALUATION_TASKS|2.4 CCN-PTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-PTRNG]] -> `has_task`
- [[PTRNG.16]] -> `part_of`
- [[PTRNG.17]] -> `part_of`
- [[EV_p033_ccn_ptrng_blackbox_001]] -> `references`
- [[Table_56_Summary_of_CCN-PTRNG_Evaluation_Tasks|Table 56. Summary of CCN-PTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
