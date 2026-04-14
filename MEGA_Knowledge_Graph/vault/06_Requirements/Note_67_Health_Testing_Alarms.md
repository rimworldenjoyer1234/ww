---
id: note-67
title: "Note 67 [Health Testing Alarms]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 93
page_end: 94
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.3 Health Testing Alarms
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 67
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 67 [Health Testing Alarms]

## Normative note
Note 67 [Health Testing Alarms]

When the health tests fail, the entropy source shall notify the consuming application of the error condition. Note 67 [Health Testing Alarms] The TOE shall only permit the output of internal random numbers once a signal result of the Start-Up Test confirms that the test has been successfully passed. An alarm signal resulting from the continuous tests shall be raised to prevent the output of internal random numbers when: - There is a significant decrease in the entropy of the generated random numbers. It shall be ensured that no internal random numbers with insufficient entropy are output. - Noise source failures occur. Any internal random numbers that depend on any raw random number that has been generated after the total failure of the physical noise source shall be output. In any case, it shall be proven that the alarm logic for the Health Tests is correctly implemented and ensures the required blocking of internal random numbers as specified.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.3 Health Testing Alarms.

## Relations
- Parent: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]], [[CCN-NPTRNG]], [[CCN-NPTRNG-HEALTH]], [[Table_29_Health_Testing_Alarms_Notes|Table 29. Health Testing Alarms – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p093_note_67_health_testing_alarms_001]]

## Evidence
- Pages 93 to 94: Note 67 [Health Testing Alarms] When the health tests fail, the entropy source shall notify the consuming application of the error condition. Note 67 [Health Testing Alarms] The TOE shall only permit the output of internal random numbers once a signal result of the Start-Up Test confirms that the test has been successfully passed. An alarm signal resulting from the continuous tests shall be raised to prevent the output of internal random numbers when: - There is a significant decrease in the entropy of the generated random numbers. It shall be ensured that no internal random numbers with in...
- Evidence notes: [[EV_p093_note_67_health_testing_alarms_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p093_note_67_health_testing_alarms_001]]
- `part_of` -> [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]]

## Incoming edges
- [[CCN-NPTRNG-HEALTH_Alarms|CCN-NPTRNG-HEALTH/Alarms]] -> `constrained_by`
- [[NPTRNG.08]] -> `constrained_by`
- [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-HEALTH]] -> `has_note`
- [[Table_29_Health_Testing_Alarms_Notes|Table 29. Health Testing Alarms – Notes]] -> `has_note`
- [[EV_p093_note_67_health_testing_alarms_001]] -> `references`
