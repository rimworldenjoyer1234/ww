---
id: test-ccn-nptrng-health-startup
title: CCN-NPTRNG-HEALTH/StartUp
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 93
page_end: 93
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.2 Start-Up Test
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

# CCN-NPTRNG-HEALTH/StartUp

## Procedural description
CCN-NPTRNG-HEALTH/StartUp Inputs

Verify, using I_HEALTH_NP, that the TOE does not output any internal random number until the Start-Up Test has passed with success. Verify that the evidence presented in I_HEALTH_NP demonstrates the compliance of the Start-Up Test with the I_HEALTH_NP specific notes listed in Table 28. If deemed necessary, the tester may perform additional independent checks to confirm the claimed detection performance.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.2 Start-Up Test. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[NPTRNG.07]]
- Inputs: [[I_HEALTH_NP]]
- Tasks: None recorded.
- Tests: [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]], [[CCN-NPTRNG-HEALTH]]
- Standards: None recorded.
- Evidence: [[EV_p093_ccn_nptrng_health_startup_001]]

## Evidence
- Pages 93 to 93: CCN-NPTRNG-HEALTH/StartUp Inputs Verify, using I_HEALTH_NP, that the TOE does not output any internal random number until the Start-Up Test has passed with success. Verify that the evidence presented in I_HEALTH_NP demonstrates the compliance of the Start-Up Test with the I_HEALTH_NP specific notes listed in Table 28. If deemed necessary, the tester may perform additional independent checks to confirm the claimed detection performance.
- Evidence notes: [[EV_p093_ccn_nptrng_health_startup_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_64_Detection_Objective|Note 64 [Detection Objective]]]
- `constrained_by` -> [[Note_65_Start-Up_Test_Specifications|Note 65 [Start-Up Test Specifications]]]
- `constrained_by` -> [[Note_66_Known_Answer_Test|Note 66 [Known Answer Test]]]
- `evidenced_by` -> [[EV_p093_ccn_nptrng_health_startup_001]]
- `part_of` -> [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]]
- `requires_input` -> [[I_HEALTH_NP]]
- `validates` -> [[NPTRNG.07]]

## Incoming edges
- [[4.4.1.3.2_Start-Up_Test|4.4.1.3.2 Start-Up Test]] -> `has_test`
- [[CCN-NPTRNG-HEALTH]] -> `has_test`
- [[EV_p093_ccn_nptrng_health_startup_001]] -> `references`
- [[Table_28_Start-Up_Test_Notes|Table 28. Start-Up Test – Notes]] -> `summarizes`
- [[NPTRNG.07]] -> `validated_by`
