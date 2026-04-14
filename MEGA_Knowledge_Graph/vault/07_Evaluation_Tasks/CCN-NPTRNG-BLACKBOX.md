---
id: task-ccn-nptrng-blackbox
title: CCN-NPTRNG-BLACKBOX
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

# CCN-NPTRNG-BLACKBOX

## Task description
CCN-NPTRNG CCN-NPTRNG-BLACKBOX EVALUATION TASK

The tester shall verify, using I_TEST_NP, that the vendor has properly applied the black-box statistical tests required by [SP 800-90B] to the TOE’s random outputs. The tester shall repeat the tests using the provided datasets to validate the reported results.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]], [[CCN-NPTRNG]]
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p081_ccn_nptrng_blackbox_001]]

## Evidence
- Pages 81 to 81: CCN-NPTRNG CCN-NPTRNG-BLACKBOX EVALUATION TASK The tester shall verify, using I_TEST_NP, that the vendor has properly applied the black-box statistical tests required by [SP 800-90B] to the TOE’s random outputs. The tester shall repeat the tests using the provided datasets to validate the reported results.
- Evidence notes: [[EV_p081_ccn_nptrng_blackbox_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p081_ccn_nptrng_blackbox_001]]
- `inspired_by` -> [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]]
- `part_of` -> [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]]

## Incoming edges
- [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-NPTRNG]] -> `has_task`
- [[EV_p081_ccn_nptrng_blackbox_001]] -> `references`
- [[Table_58_Summary_of_CCN-NPTRNG_Evaluation_Tasks|Table 58. Summary of CCN-NPTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
