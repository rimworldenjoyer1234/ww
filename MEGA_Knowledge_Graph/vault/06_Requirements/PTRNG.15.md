---
id: req-ptrng-15
title: PTRNG.15
type: requirement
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
task_ids: []
test_ids:
  - CCN-PTRNG-HEALTH/Alarms
note_ids:
  - Note 41
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# PTRNG.15

## Normative text
- The TOE shall [PTRNG.15] implement alarm logic associated with the failure conditions detected by the Start-Up Test, Online Test, and Total Failure Test, and shall comply with the specific notes in the table below:

Health Testing Alarms CCN Class Notes CCN-PTRNG Note 41

Table 14. Health Testing Alarms – Notes

Note 41 [Health Testing Alarms]

An alarm signal shall be generated when the Total Failure Test or the Online Test detect a failure (as defined for each of them). - In the case of Online Test alarms, it shall be ensured that no internal random numbers with insufficient entropy are output. - In the case of a Total Failure Test alarm, the TOE shall prevent the output of internal random numbers that depend on any raw random number that has been generated after the total failure of the physical noise source. For the Start-Up Test, the alarm logic works inversely: the TOE shall only permit the output of internal random numbers once a signal confirms that the test has been successfully passed. In any case, it shall be proven that the alarm logic for the Start-Up Test, Online Test, and Total Failure Test is correctly implemented and ensures the required blocking of internal random numbers as specified. The appropriate response to an alarm depends on the deployment environment and the system’s criticality. Note: It is not an acceptable consequence for the noise alarm to allow the system to simply continue operation until an Online Test “passes” by chance due to a false positive.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.4 Health Testing Alarms. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG]], [[I_HEALTH]]
- Inputs: [[I_HEALTH]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]]
- Standards: None recorded.
- Evidence: [[EV_p061_ptrng_15_001]]

## Evidence
- Pages 61 to 61: - The TOE shall [PTRNG.15] implement alarm logic associated with the failure conditions detected by the Start-Up Test, Online Test, and Total Failure Test, and shall comply with the specific notes in the table below: Health Testing Alarms CCN Class Notes CCN-PTRNG Note 41 Table 14. Health Testing Alarms – Notes Note 41 [Health Testing Alarms] An alarm signal shall be generated when the Total Failure Test or the Online Test detect a failure (as defined for each of them). - In the case of Online Test alarms, it shall be ensured that no internal random numbers with insufficient entropy are out...
- Evidence notes: [[EV_p061_ptrng_15_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_41_Health_Testing_Alarms|Note 41 [Health Testing Alarms]]]
- `evidenced_by` -> [[EV_p061_ptrng_15_001]]
- `part_of` -> [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]]
- `part_of` -> [[CCN-PTRNG-HEALTH]]
- `requires_input` -> [[I_HEALTH]]
- `validated_by` -> [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]]

## Incoming edges
- [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-HEALTH]] -> `has_requirement`
- [[EV_p061_ptrng_15_001]] -> `references`
- [[Table_14_Health_Testing_Alarms_Notes|Table 14. Health Testing Alarms – Notes]] -> `summarizes`
- [[I_HEALTH]] -> `supports`
- [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]] -> `validates`
