---
id: req-ptrng-14
title: PTRNG.14
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 59
page_end: 60
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.3 Start-Up Test
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-HEALTH/StartUp
note_ids:
  - Note 38
  - Note 39
  - Note 40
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

# PTRNG.14

## Normative text
- The TOE shall [PTRNG.14] apply a Start-Up Test after the RNG has been started. It shall be designed to detect a total failure of the physical noise source and severe statistical weaknesses. The TOE shall not output any internal random numbers before the Start-Up Test has been passed. It shall comply with the following specific notes: Start-Up Test CCN Class Notes Note 38 CCN-PTRNG Note 39 Note 40

Table 13. Start-Up Test – Notes

Note 38 [Warm-Up]

If the noise source requires a warm-up period after powering up, the Start-Up Test shall be applied after the warm-up period.

Note 39 [Detection Objective]

The Start-Up Test shall cover detection of a total failure and severe statistical weaknesses. A reasonable approach is to apply the Online Test and the Total Failure Test with (possible) adjusted evaluation rules suitable for start-up conditions. In this case, those adjustments shall be justified in line with the nature of the tests. If alternative test methods are used, they shall meet equivalent requirements for failure detection and statistical weakness coverage as the Online Test and the Total Failure Test.

Note 40 [Known Answer Test]

The Start-Up Test shall include a Known Answer Test (KAT) for each deterministic component of the PTRNG.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.3 Start-Up Test. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG]], [[I_HEALTH]]
- Inputs: [[I_HEALTH]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]]
- Standards: None recorded.
- Evidence: [[EV_p059_ptrng_14_001]]

## Evidence
- Pages 59 to 60: - The TOE shall [PTRNG.14] apply a Start-Up Test after the RNG has been started. It shall be designed to detect a total failure of the physical noise source and severe statistical weaknesses. The TOE shall not output any internal random numbers before the Start-Up Test has been passed. It shall comply with the following specific notes: Start-Up Test CCN Class Notes Note 38 CCN-PTRNG Note 39 Note 40 Table 13. Start-Up Test – Notes Note 38 [Warm-Up] If the noise source requires a warm-up period after powering up, the Start-Up Test shall be applied after the warm-up period. Note 39 [Detection...
- Evidence notes: [[EV_p059_ptrng_14_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_38_Warm-Up|Note 38 [Warm-Up]]]
- `constrained_by` -> [[Note_39_Detection_Objective|Note 39 [Detection Objective]]]
- `constrained_by` -> [[Note_40_Known_Answer_Test|Note 40 [Known Answer Test]]]
- `evidenced_by` -> [[EV_p059_ptrng_14_001]]
- `part_of` -> [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]]
- `part_of` -> [[CCN-PTRNG-HEALTH]]
- `requires_input` -> [[I_HEALTH]]
- `validated_by` -> [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]]

## Incoming edges
- [[2.4.1.5.3_Start-Up_Test|2.4.1.5.3 Start-Up Test]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-HEALTH]] -> `has_requirement`
- [[EV_p059_ptrng_14_001]] -> `references`
- [[Table_13_Start-Up_Test_Notes|Table 13. Start-Up Test – Notes]] -> `summarizes`
- [[I_HEALTH]] -> `supports`
- [[CCN-PTRNG-HEALTH_StartUp|CCN-PTRNG-HEALTH/StartUp]] -> `validates`
