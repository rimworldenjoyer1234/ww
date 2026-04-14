---
id: req-ptrng-13
title: PTRNG.13
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 58
page_end: 59
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.2 Total Failure Test
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-HEALTH/TotalFailure
note_ids:
  - Note 35
  - Note 36
  - Note 37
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

# PTRNG.13

## Normative text
- The TOE shall [PTRNG.13] implement a Total Failure Test that detects if a total failure of the physical noise source occurs while the PTRNG is in operation and complies with the following specific notes:

Total Failure Test CCN Class Notes Note 35 CCN-PTRNG Note 36 Note 37

Table 12. Total Failure Test – Notes

Note 35 [Immediate Detection]

The Total Failure Test shall detect a complete failure of the noise source as soon as possible, preventing the output of internal random numbers with Note 35 [Immediate Detection] (essentially) zero entropy. The test shall act on the raw random numbers or even before.

Note 36 [Failure Modes]

The design of the Total Failure Test shall be justified by a detailed study of the noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random signal and the resulting internal random numbers entropy, and explain how each scenario is reliably detected by the Total Failure Test. As an example (for a ring oscillator-based noise source): a ring oscillator may become locked due to aging or supply voltage failure, producing a static output signal with zero oscillation frequency.

Note 37 [Implementation]

The Total Failure Test shall be implemented by means of physical measurements (e.g., voltage, current, jitter) or statistical tests, provided they are sufficient to detect a complete entropy loss condition.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.2 Total Failure Test. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG]], [[I_HEALTH]]
- Inputs: [[I_HEALTH]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]]
- Standards: None recorded.
- Evidence: [[EV_p058_ptrng_13_001]]

## Evidence
- Pages 58 to 59: - The TOE shall [PTRNG.13] implement a Total Failure Test that detects if a total failure of the physical noise source occurs while the PTRNG is in operation and complies with the following specific notes: Total Failure Test CCN Class Notes Note 35 CCN-PTRNG Note 36 Note 37 Table 12. Total Failure Test – Notes Note 35 [Immediate Detection] The Total Failure Test shall detect a complete failure of the noise source as soon as possible, preventing the output of internal random numbers with Note 35 [Immediate Detection] (essentially) zero entropy. The test shall act on the raw random numbers or...
- Evidence notes: [[EV_p058_ptrng_13_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_35_Immediate_Detection|Note 35 [Immediate Detection]]]
- `constrained_by` -> [[Note_36_Failure_Modes|Note 36 [Failure Modes]]]
- `constrained_by` -> [[Note_37_Implementation|Note 37 [Implementation]]]
- `evidenced_by` -> [[EV_p058_ptrng_13_001]]
- `part_of` -> [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]]
- `part_of` -> [[CCN-PTRNG-HEALTH]]
- `requires_input` -> [[I_HEALTH]]
- `validated_by` -> [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]]

## Incoming edges
- [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-HEALTH]] -> `has_requirement`
- [[EV_p058_ptrng_13_001]] -> `references`
- [[Table_12_Total_Failure_Test_Notes|Table 12. Total Failure Test – Notes]] -> `summarizes`
- [[I_HEALTH]] -> `supports`
- [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]] -> `validates`
