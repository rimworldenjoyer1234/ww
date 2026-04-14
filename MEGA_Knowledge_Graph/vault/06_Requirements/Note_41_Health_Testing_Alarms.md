---
id: note-41
title: "Note 41 [Health Testing Alarms]"
type: note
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
test_ids: []
note_ids: []
aliases:
  - Note 41
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 41 [Health Testing Alarms]

## Normative note
Note 41 [Health Testing Alarms]

An alarm signal shall be generated when the Total Failure Test or the Online Test detect a failure (as defined for each of them). - In the case of Online Test alarms, it shall be ensured that no internal random numbers with insufficient entropy are output. - In the case of a Total Failure Test alarm, the TOE shall prevent the output of internal random numbers that depend on any raw random number that has been generated after the total failure of the physical noise source. For the Start-Up Test, the alarm logic works inversely: the TOE shall only permit the output of internal random numbers once a signal confirms that the test has been successfully passed. In any case, it shall be proven that the alarm logic for the Start-Up Test, Online Test, and Total Failure Test is correctly implemented and ensures the required blocking of internal random numbers as specified. The appropriate response to an alarm depends on the deployment environment and the system’s criticality. Note: It is not an acceptable consequence for the noise alarm to allow the system to simply continue operation until an Online Test “passes” by chance due to a false positive.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.4 Health Testing Alarms.

## Relations
- Parent: [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]], [[CCN-PTRNG]], [[CCN-PTRNG-HEALTH]], [[Table_14_Health_Testing_Alarms_Notes|Table 14. Health Testing Alarms – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p061_note_41_health_testing_alarms_001]]

## Evidence
- Pages 61 to 61: Note 41 [Health Testing Alarms] An alarm signal shall be generated when the Total Failure Test or the Online Test detect a failure (as defined for each of them). - In the case of Online Test alarms, it shall be ensured that no internal random numbers with insufficient entropy are output. - In the case of a Total Failure Test alarm, the TOE shall prevent the output of internal random numbers that depend on any raw random number that has been generated after the total failure of the physical noise source. For the Start-Up Test, the alarm logic works inversely: the TOE shall only permit the ou...
- Evidence notes: [[EV_p061_note_41_health_testing_alarms_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p061_note_41_health_testing_alarms_001]]
- `part_of` -> [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]]

## Incoming edges
- [[CCN-PTRNG-HEALTH_Alarms|CCN-PTRNG-HEALTH/Alarms]] -> `constrained_by`
- [[PTRNG.15]] -> `constrained_by`
- [[2.4.1.5.4_Health_Testing_Alarms|2.4.1.5.4 Health Testing Alarms]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-HEALTH]] -> `has_note`
- [[Table_14_Health_Testing_Alarms_Notes|Table 14. Health Testing Alarms – Notes]] -> `has_note`
- [[EV_p061_note_41_health_testing_alarms_001]] -> `references`
