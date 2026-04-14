---
id: test-ccn-ptrng-health-totalfailure
title: CCN-PTRNG-HEALTH/TotalFailure
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 59
page_end: 59
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.2 Total Failure Test
requirement_ids: []
task_ids:
  - CCN-PTRNG-HEALTH
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# CCN-PTRNG-HEALTH/TotalFailure

## Procedural description
CCN-PTRNG-HEALTH/TotalFailure Inputs

Verify that the evidence presented in I_HEALTH demonstrates the compliance of the Total Failure Test with the specific notes listed in Table 12. I_HEALTH If deemed necessary, perform additional independent checks or simulations to confirm the claimed detection performance.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.2 Total Failure Test. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.13]]
- Inputs: [[I_HEALTH]]
- Tasks: None recorded.
- Tests: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]], [[CCN-PTRNG-HEALTH]]
- Standards: None recorded.
- Evidence: [[EV_p059_ccn_ptrng_health_totalfailure_001]]

## Evidence
- Pages 59 to 59: CCN-PTRNG-HEALTH/TotalFailure Inputs Verify that the evidence presented in I_HEALTH demonstrates the compliance of the Total Failure Test with the specific notes listed in Table 12. I_HEALTH If deemed necessary, perform additional independent checks or simulations to confirm the claimed detection performance.
- Evidence notes: [[EV_p059_ccn_ptrng_health_totalfailure_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_35_Immediate_Detection|Note 35 [Immediate Detection]]]
- `constrained_by` -> [[Note_36_Failure_Modes|Note 36 [Failure Modes]]]
- `constrained_by` -> [[Note_37_Implementation|Note 37 [Implementation]]]
- `evidenced_by` -> [[EV_p059_ccn_ptrng_health_totalfailure_001]]
- `part_of` -> [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]]
- `requires_input` -> [[I_HEALTH]]
- `validates` -> [[PTRNG.13]]

## Incoming edges
- [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]] -> `has_test`
- [[CCN-PTRNG-HEALTH]] -> `has_test`
- [[EV_p059_ccn_ptrng_health_totalfailure_001]] -> `references`
- [[Table_12_Total_Failure_Test_Notes|Table 12. Total Failure Test – Notes]] -> `summarizes`
- [[PTRNG.13]] -> `validated_by`
