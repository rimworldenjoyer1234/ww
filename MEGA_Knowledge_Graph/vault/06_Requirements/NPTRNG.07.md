---
id: req-nptrng-07
title: NPTRNG.07
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 92
page_end: 93
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.2 Start-Up Test
requirement_ids: []
task_ids: []
test_ids:
  - CCN-NPTRNG-HEALTH/StartUp
note_ids:
  - Note 64
  - Note 65
  - Note 66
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

# NPTRNG.07

## Normative text
- The TOE shall [NPTRNG.07] perform a Start-Up Test on all noise sources that contribute with entropy to the entropy pool upon initialization of the TOE, and shall comply with the following specific notes:

Start-Up Test CCN Class Notes Note 61 Note 62 Note 63 CCN-NPTRNG Note 64 Note 65 Note 66

Table 28. Start-Up Test – Notes

Note 64 [Detection Objective]

The Start-Up Test shall provide some assurance that the entropy source components are working as expected before they are used during normal operating conditions, and that no component has failed since the last time that the start-up tests were run. In particular, the TOE shall not output any internal random numbers before the Start-Up Test has been passed. The samples subjected to startup testing may be released. The entropy source's startup tests shall run the continuous health tests over at least 1024 consecutive samples.

Note 65 [Start-Up Test Specifications]

A reasonable approach is to apply the continuous tests with (possible) adjusted evaluation rules suitable for start-up conditions. In this case, those adjustments shall be justified in line with the nature of the tests. Note 65 [Start-Up Test Specifications] If alternative test methods are used, they shall meet equivalent requirements for failure detection and statistical weakness coverage as the continuous tests. Additionally, Note 61, Note 62 and Note 63 shall be fulfilled.

Note 66 [Known Answer Test]

The Start-Up Test shall include a Known Answer Test (KAT) for each deterministic component of the NPTRNG.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.2 Start-Up Test. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]], [[CCN-NPTRNG-HEALTH]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]], [[CCN-NPTRNG-HEALTH]], [[CCN-NPTRNG]], [[I_HEALTH_NP]]
- Inputs: [[I_HEALTH_NP]]
- Tasks: None recorded.
- Tests: [[CCN-NPTRNG-HEALTH_StartUp|CCN-NPTRNG-HEALTH/StartUp]]
- Standards: None recorded.
- Evidence: [[EV_p092_nptrng_07_001]]

## Evidence
- Pages 92 to 93: - The TOE shall [NPTRNG.07] perform a Start-Up Test on all noise sources that contribute with entropy to the entropy pool upon initialization of the TOE, and shall comply with the following specific notes: Start-Up Test CCN Class Notes Note 61 Note 62 Note 63 CCN-NPTRNG Note 64 Note 65 Note 66 Table 28. Start-Up Test – Notes Note 64 [Detection Objective] The Start-Up Test shall provide some assurance that the entropy source components are working as expected before they are used during normal operating conditions, and that no component has failed since the last time that the start-up tests...
- Evidence notes: [[EV_p092_nptrng_07_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_64_Detection_Objective|Note 64 [Detection Objective]]]
- `constrained_by` -> [[Note_65_Start-Up_Test_Specifications|Note 65 [Start-Up Test Specifications]]]
- `constrained_by` -> [[Note_66_Known_Answer_Test|Note 66 [Known Answer Test]]]
- `evidenced_by` -> [[EV_p092_nptrng_07_001]]
- `part_of` -> [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]]
- `part_of` -> [[CCN-NPTRNG-HEALTH]]
- `requires_input` -> [[I_HEALTH_NP]]
- `validated_by` -> [[CCN-NPTRNG-HEALTH_StartUp|CCN-NPTRNG-HEALTH/StartUp]]

## Incoming edges
- [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]] -> `has_requirement`
- [[CCN-NPTRNG]] -> `has_requirement`
- [[CCN-NPTRNG-HEALTH]] -> `has_requirement`
- [[EV_p092_nptrng_07_001]] -> `references`
- [[Table_28_Start-Up_Test_Notes|Table 28. Start-Up Test – Notes]] -> `summarizes`
- [[I_HEALTH_NP]] -> `supports`
- [[CCN-NPTRNG-HEALTH_StartUp|CCN-NPTRNG-HEALTH/StartUp]] -> `validates`
