---
id: test-ccn-nptrng-health-continuoustest
title: CCN-NPTRNG-HEALTH/ContinuousTest
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 91
page_end: 91
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.1 Continuous Tests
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

# CCN-NPTRNG-HEALTH/ContinuousTest

## Procedural description
CCN-NPTRNG-HEALTH/ContinuousTest Inputs

Review I_HEALTH_NP and verify that: - The TOE implements continuous tests that check the quality of the raw random numbers while the TOE is I_HEALTH_NP in operation aiming to detect entropy degradation and catastrophic failures in its underlying noise sources.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.1 Continuous Tests. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[NPTRNG.06]]
- Inputs: [[I_HEALTH_NP]]
- Tasks: None recorded.
- Tests: [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]], [[CCN-NPTRNG-HEALTH]]
- Standards: None recorded.
- Evidence: [[EV_p091_ccn_nptrng_health_continuoustest_001]]

## Evidence
- Pages 91 to 91: CCN-NPTRNG-HEALTH/ContinuousTest Inputs Review I_HEALTH_NP and verify that: - The TOE implements continuous tests that check the quality of the raw random numbers while the TOE is I_HEALTH_NP in operation aiming to detect entropy degradation and catastrophic failures in its underlying noise sources.
- Evidence notes: [[EV_p091_ccn_nptrng_health_continuoustest_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]]
- `constrained_by` -> [[Note_62_Failure_Modes|Note 62 [Failure Modes]]]
- `constrained_by` -> [[Note_63_Performance_Justification_-_NP|Note 63 [Performance Justification - NP]]]
- `evidenced_by` -> [[EV_p091_ccn_nptrng_health_continuoustest_001]]
- `part_of` -> [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]]
- `requires_input` -> [[I_HEALTH_NP]]
- `validates` -> [[NPTRNG.06]]

## Incoming edges
- [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]] -> `has_test`
- [[CCN-NPTRNG-HEALTH]] -> `has_test`
- [[EV_p091_ccn_nptrng_health_continuoustest_001]] -> `references`
- [[Table_27_Continuous_Test_Notes|Table 27. Continuous Test – Notes]] -> `summarizes`
- [[NPTRNG.06]] -> `validated_by`
