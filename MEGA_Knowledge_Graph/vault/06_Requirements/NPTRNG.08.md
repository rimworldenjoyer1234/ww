---
id: req-nptrng-08
title: NPTRNG.08
type: requirement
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
test_ids:
  - CCN-NPTRNG-HEALTH/Alarms
note_ids:
  - Note 67
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# NPTRNG.08

## Normative text
- The TOE shall [NPTRNG.08] implement alarm logic associated with the failure conditions detected by the Health Tests, and shall comply with the specific note in the table below:

Health Testing Alarms CCN Class Notes CCN-NPTRNG Note 67

Table 29. Health Testing Alarms – Notes

Note 67 [Health Testing Alarms]

When the health tests fail, the entropy source shall notify the consuming application of the error condition. Note 67 [Health Testing Alarms] The TOE shall only permit the output of internal random numbers once a signal result of the Start-Up Test confirms that the test has been successfully passed. An alarm signal resulting from the continuous tests shall be raised to prevent the output of internal random numbers when: - There is a significant decrease in the entropy of the generated random numbers. It shall be ensured that no internal random numbers with insufficient entropy are output. - Noise source failures occur. Any internal random numbers that depend on any raw random number that has been generated after the total failure of the physical noise source shall be output. In any case, it shall be proven that the alarm logic for the Health Tests is correctly implemented and ensures the required blocking of internal random numbers as specified.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.3 Health Testing Alarms. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]], [[CCN-NPTRNG-HEALTH]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]], [[CCN-NPTRNG-HEALTH]], [[CCN-NPTRNG]], [[I_HEALTH_NP]]
- Inputs: [[I_HEALTH_NP]]
- Tasks: None recorded.
- Tests: [[CCN-NPTRNG-HEALTH_Alarms|CCN-NPTRNG-HEALTH/Alarms]]
- Standards: None recorded.
- Evidence: [[EV_p093_nptrng_08_001]]

## Evidence
- Pages 93 to 94: - The TOE shall [NPTRNG.08] implement alarm logic associated with the failure conditions detected by the Health Tests, and shall comply with the specific note in the table below: Health Testing Alarms CCN Class Notes CCN-NPTRNG Note 67 Table 29. Health Testing Alarms – Notes Note 67 [Health Testing Alarms] When the health tests fail, the entropy source shall notify the consuming application of the error condition. Note 67 [Health Testing Alarms] The TOE shall only permit the output of internal random numbers once a signal result of the Start-Up Test confirms that the test has been successfu...
- Evidence notes: [[EV_p093_nptrng_08_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_67_Health_Testing_Alarms|Note 67 [Health Testing Alarms]]]
- `evidenced_by` -> [[EV_p093_nptrng_08_001]]
- `part_of` -> [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]]
- `part_of` -> [[CCN-NPTRNG-HEALTH]]
- `requires_input` -> [[I_HEALTH_NP]]
- `validated_by` -> [[CCN-NPTRNG-HEALTH_Alarms|CCN-NPTRNG-HEALTH/Alarms]]

## Incoming edges
- [[4.4.1.3.3_Health_Testing_Alarms|4.4.1.3.3 Health Testing Alarms]] -> `has_requirement`
- [[CCN-NPTRNG]] -> `has_requirement`
- [[CCN-NPTRNG-HEALTH]] -> `has_requirement`
- [[EV_p093_nptrng_08_001]] -> `references`
- [[Table_29_Health_Testing_Alarms_Notes|Table 29. Health Testing Alarms – Notes]] -> `summarizes`
- [[I_HEALTH_NP]] -> `supports`
- [[CCN-NPTRNG-HEALTH_Alarms|CCN-NPTRNG-HEALTH/Alarms]] -> `validates`
