---
id: test-ccn-ptrng-health-alarms
title: CCN-PTRNG-HEALTH/Alarms
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 61
page_end: 61
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.4 Health Testing Alarms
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

# CCN-PTRNG-HEALTH/Alarms

## Procedural description
CCN-PTRNG-HEALTH/Alarms Inputs

Verify, using I_HEALTH that alarm logic is implemented for the failure conditions detected by the Start-Up Test, Online Test, and Total Failure Test as specified. I_HEALTH

Verify, using I_HEALTH, the requirements expressed in Note 41.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.4 Health Testing Alarms. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.15]]
- Inputs: [[I_HEALTH]]
- Tasks: None recorded.
- Tests: [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]], [[CCN-PTRNG-HEALTH]]
- Standards: None recorded.
- Evidence: [[EV_p061_ccn_ptrng_health_alarms_001]]

## Evidence
- Pages 61 to 61: CCN-PTRNG-HEALTH/Alarms Inputs Verify, using I_HEALTH that alarm logic is implemented for the failure conditions detected by the Start-Up Test, Online Test, and Total Failure Test as specified. I_HEALTH Verify, using I_HEALTH, the requirements expressed in Note 41.
- Evidence notes: [[EV_p061_ccn_ptrng_health_alarms_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_41_Health_Testing_Alarms|Note 41 [Health Testing Alarms]]]
- `evidenced_by` -> [[EV_p061_ccn_ptrng_health_alarms_001]]
- `part_of` -> [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]]
- `requires_input` -> [[I_HEALTH]]
- `validates` -> [[PTRNG.15]]

## Incoming edges
- [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]] -> `has_test`
- [[CCN-PTRNG-HEALTH]] -> `has_test`
- [[EV_p061_ccn_ptrng_health_alarms_001]] -> `references`
- [[Table_14_Health_Testing_Alarms_Notes|Table 14. Health Testing Alarms – Notes]] -> `summarizes`
- [[PTRNG.15]] -> `validated_by`
