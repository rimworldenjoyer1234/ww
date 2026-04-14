---
id: evidence-section-2-4-1-5-4-health-testing-alarms
title: EV_p061_2_4_1_5_4_health_testing_alarms_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 61
page_end: 61
section_refs:
  - 2.4.1.5.4 Health Testing Alarms
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 2.4.1.5.4 Health Testing Alarms
---

# EV_p061_2_4_1_5_4_health_testing_alarms_001

## Evidence text
2.4.1.5.4 Health Testing Alarms - The TOE shall [PTRNG.15] implement alarm logic associated with the failure conditions detected by the Start-Up Test, Online Test, and Total Failure Test, and shall comply with the specific notes in the table below:

Health Testing Alarms CCN Class Notes CCN-PTRNG Note 41

Table 14. Health Testing Alarms – Notes

Note 41 [Health Testing Alarms]

An alarm signal shall be generated when the Total Failure Test or the Online Test detect a failure (as defined for each of them). - In the case of Online Test alarms, it shall be ensured that no internal random numbers with insufficient entropy are output. - In the case of a Total Failure Test alarm, the TOE shall prevent the output of internal random numbers that depend on any raw random number that has been generated after the total failure of the physical noise source. For the Start-Up Test, the alarm logic works inversely: the TOE shall only permit the output of internal random numbers once a signal confirms that the test has been successfully passed. In any case, it shall be proven that the alarm logic for the Start-Up Test, Online Test, and Total Failure Test is correctly implemented and ensures the required blocking of internal random numbers as specified. The appropriate response to an alarm depends on the deployment environment and the system’s criticality. Note: It is not an acceptable consequence for the noise alarm to allow the system to simply continue operation until an Online Test “passes” by chance due to a false positive.

- The tester shall perform the following evaluation test:

CCN-PTRNG-HEALTH/Alarms Inputs

Verify, using I_HEALTH that alarm logic is implemented for the failure conditions detected by the Start-Up Test, Online Test, and Total Failure Test as specified. I_HEALTH

Verify, using I_HEALTH, the requirements expressed in Note 41.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.5.4 Health Testing Alarms. It supports [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]].

## Relations
- Parent: [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]]

## Incoming edges
- [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]] -> `evidenced_by`
- [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
