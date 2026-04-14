---
id: test-ccn-ptrng-health-startup
title: CCN-PTRNG-HEALTH/StartUp
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 60
page_end: 60
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.3 Start-Up Test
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

# CCN-PTRNG-HEALTH/StartUp

## Procedural description
CCN-PTRNG-HEALTH/StartUp Inputs

Verify, using I_HEALTH, that the PTRNG does not output any internal random number until the Start-Up Test has passed with success. Verify that the evidence presented in I_HEALTH demonstrates the I_HEALTH compliance of the Start-Up Test with the specific notes listed in Table 13. If deemed necessary, perform additional independent checks or simulations to confirm the claimed detection performance.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.3 Start-Up Test. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.14]]
- Inputs: [[I_HEALTH]]
- Tasks: None recorded.
- Tests: [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]], [[CCN-PTRNG-HEALTH]]
- Standards: None recorded.
- Evidence: [[EV_p060_ccn_ptrng_health_startup_001]]

## Evidence
- Pages 60 to 60: CCN-PTRNG-HEALTH/StartUp Inputs Verify, using I_HEALTH, that the PTRNG does not output any internal random number until the Start-Up Test has passed with success. Verify that the evidence presented in I_HEALTH demonstrates the I_HEALTH compliance of the Start-Up Test with the specific notes listed in Table 13. If deemed necessary, perform additional independent checks or simulations to confirm the claimed detection performance.
- Evidence notes: [[EV_p060_ccn_ptrng_health_startup_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_38_Warm-Up|Note 38 [Warm-Up]]]
- `constrained_by` -> [[Note_39_Detection_Objective|Note 39 [Detection Objective]]]
- `constrained_by` -> [[Note_40_Known_Answer_Test|Note 40 [Known Answer Test]]]
- `evidenced_by` -> [[EV_p060_ccn_ptrng_health_startup_001]]
- `part_of` -> [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]]
- `requires_input` -> [[I_HEALTH]]
- `validates` -> [[PTRNG.14]]

## Incoming edges
- [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]] -> `has_test`
- [[CCN-PTRNG-HEALTH]] -> `has_test`
- [[EV_p060_ccn_ptrng_health_startup_001]] -> `references`
- [[Table_13_Start-Up_Test_Notes|Table 13. Start-Up Test – Notes]] -> `summarizes`
- [[PTRNG.14]] -> `validated_by`
