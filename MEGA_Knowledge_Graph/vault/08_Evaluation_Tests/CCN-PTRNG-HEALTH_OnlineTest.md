---
id: test-ccn-ptrng-health-onlinetest
title: CCN-PTRNG-HEALTH/OnlineTest
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 58
page_end: 58
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.1 Online Test
requirement_ids: []
task_ids:
  - CCN-PTRNG-HEALTH
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# CCN-PTRNG-HEALTH/OnlineTest

## Procedural description
CCN-PTRNG-HEALTH/OnlineTest Inputs

Verify that the evidence presented in I_HEALTH demonstrates the compliance of the Online Test with the specific notes listed in Table 11. In addition, the tester shall: - Review the provided material and results to confirm that the simulation coverage and the statistical confidence levels for the estimated false alarm probability (𝛼𝛼) and the I_HEALTH silent failure probability (𝛽𝛽) are sufficient and justified. - Repeat at least one representative simulation case using the input data contained in I_HEALTH to verify the reproducibility of the vendor’s results. - If deemed necessary, perform additional independent checks or simulations to confirm the claimed detection performance.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.1 Online Test. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.12]]
- Inputs: [[I_HEALTH]]
- Tasks: None recorded.
- Tests: [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]], [[CCN-PTRNG-HEALTH]]
- Standards: None recorded.
- Evidence: [[EV_p058_ccn_ptrng_health_onlinetest_001]]

## Evidence
- Pages 58 to 58: CCN-PTRNG-HEALTH/OnlineTest Inputs Verify that the evidence presented in I_HEALTH demonstrates the compliance of the Online Test with the specific notes listed in Table 11. In addition, the tester shall: - Review the provided material and results to confirm that the simulation coverage and the statistical confidence levels for the estimated false alarm probability (𝛼𝛼) and the I_HEALTH silent failure probability (𝛽𝛽) are sufficient and justified. - Repeat at least one representative simulation case using the input data contained in I_HEALTH to verify the reproducibility of the vendor’s resu...
- Evidence notes: [[EV_p058_ccn_ptrng_health_onlinetest_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_31_Tailored_to_the_Stochastic_Model|Note 31 [Tailored to the Stochastic Model]]]
- `constrained_by` -> [[Note_32_Performance_Justification|Note 32 [Performance Justification]]]
- `constrained_by` -> [[Note_33_Testing_Real_Parameters|Note 33 [Testing Real Parameters]]]
- `constrained_by` -> [[Note_34_Sufficiently_Soon|Note 34 [Sufficiently Soon]]]
- `evidenced_by` -> [[EV_p058_ccn_ptrng_health_onlinetest_001]]
- `part_of` -> [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]]
- `requires_input` -> [[I_HEALTH]]
- `validates` -> [[PTRNG.12]]

## Incoming edges
- [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]] -> `has_test`
- [[CCN-PTRNG-HEALTH]] -> `has_test`
- [[EV_p058_ccn_ptrng_health_onlinetest_001]] -> `references`
- [[Table_11_Online_Test_Notes|Table 11. Online Test – Notes]] -> `summarizes`
- [[PTRNG.12]] -> `validated_by`
