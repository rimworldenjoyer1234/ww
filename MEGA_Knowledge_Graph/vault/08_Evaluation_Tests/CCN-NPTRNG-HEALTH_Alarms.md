---
id: test-ccn-nptrng-health-alarms
title: CCN-NPTRNG-HEALTH/Alarms
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 94
page_end: 94
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.3 Health Testing Alarms
requirement_ids: []
task_ids:
  - CCN-NPTRNG-HEALTH
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# CCN-NPTRNG-HEALTH/Alarms

## Procedural description
CCN-NPTRNG-HEALTH/Alarms Inputs

Verify, using I_HEALTH_NP that alarm logic is implemented for the failure conditions detected by the Start-Up Test and continuous tests as specified. I_HEALTH_NP Verify, using I_HEALTH_NP, the requirements expressed in the note listed in Table 29.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.3 Health Testing Alarms. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[NPTRNG.08]], [[NPTRNG.09]]
- Inputs: [[I_HEALTH_NP]]
- Tasks: None recorded.
- Tests: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]], [[CCN-NPTRNG-HEALTH]]
- Standards: None recorded.
- Evidence: [[EV_p094_ccn_nptrng_health_alarms_001]]

## Evidence
- Pages 94 to 94: CCN-NPTRNG-HEALTH/Alarms Inputs Verify, using I_HEALTH_NP that alarm logic is implemented for the failure conditions detected by the Start-Up Test and continuous tests as specified. I_HEALTH_NP Verify, using I_HEALTH_NP, the requirements expressed in the note listed in Table 29.
- Evidence notes: [[EV_p094_ccn_nptrng_health_alarms_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_67_Health_Testing_Alarms|Note 67 [Health Testing Alarms]]]
- `evidenced_by` -> [[EV_p094_ccn_nptrng_health_alarms_001]]
- `part_of` -> [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]]
- `requires_input` -> [[I_HEALTH_NP]]
- `validates` -> [[NPTRNG.08]]
- `validates` -> [[NPTRNG.09]]

## Incoming edges
- [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]] -> `has_test`
- [[CCN-NPTRNG-HEALTH]] -> `has_test`
- [[EV_p094_ccn_nptrng_health_alarms_001]] -> `references`
- [[Table_29_Health_Testing_Alarms_Notes|Table 29. Health Testing Alarms – Notes]] -> `summarizes`
- [[NPTRNG.08]] -> `validated_by`
- [[NPTRNG.09]] -> `validated_by`
