---
id: test-ccn-ptrng-blackbox-90b
title: CCN-PTRNG-BLACKBOX/90B
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 64
page_end: 64
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.6 BLACK-BOX STATISTICAL TESTING
  - 2.4.1.6.2 SP 800-90B Test Suite
requirement_ids: []
task_ids:
  - CCN-PTRNG-BLACKBOX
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

# CCN-PTRNG-BLACKBOX/90B

## Procedural description
CCN-PTRNG-BLACKBOX/90B Inputs

Verify, using I_TEST, that the [SP 800-90B] entropy estimation procedures were applied properly by the vendor, following the I_TEST specific notes from Table 16. I_VAL Additionally, validate the results by repeating all tests using the I_IRN data provided in I_TEST and the official [SP 800-90B] testing tool.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.6 BLACK-BOX STATISTICAL TESTING, 2.4.1.6.2 SP 800-90B Test Suite. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.6.2_SP_800-90B_Test_Suite|2.4.1.6.2 SP 800-90B Test Suite]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]], [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]]
- Required by: [[PTRNG.17]]
- Inputs: [[I_IRN]], [[I_TEST]], [[I_VAL]]
- Tasks: None recorded.
- Tests: [[2.4.1.6.2_SP_800-90B_Test_Suite|2.4.1.6.2 SP 800-90B Test Suite]], [[CCN-PTRNG-BLACKBOX]]
- Standards: None recorded.
- Evidence: [[EV_p064_ccn_ptrng_blackbox_90b_001]]

## Evidence
- Pages 64 to 64: CCN-PTRNG-BLACKBOX/90B Inputs Verify, using I_TEST, that the [SP 800-90B] entropy estimation procedures were applied properly by the vendor, following the I_TEST specific notes from Table 16. I_VAL Additionally, validate the results by repeating all tests using the I_IRN data provided in I_TEST and the official [SP 800-90B] testing tool.
- Evidence notes: [[EV_p064_ccn_ptrng_blackbox_90b_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_42_Validation_Conditions|Note 42 [Validation Conditions]]]
- `constrained_by` -> [[Note_45_Block_Assessment|Note 45 [Block Assessment]]]
- `constrained_by` -> [[Note_46_Restart_Assessment|Note 46 [Restart Assessment]]]
- `evidenced_by` -> [[EV_p064_ccn_ptrng_blackbox_90b_001]]
- `maps_to` -> [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]]
- `maps_to` -> [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]]
- `part_of` -> [[2.4.1.6.2_SP_800-90B_Test_Suite|2.4.1.6.2 SP 800-90B Test Suite]]
- `requires_input` -> [[I_IRN]]
- `requires_input` -> [[I_TEST]]
- `requires_input` -> [[I_VAL]]
- `validates` -> [[PTRNG.17]]

## Incoming edges
- [[2.4.1.6.2_SP_800-90B_Test_Suite|2.4.1.6.2 SP 800-90B Test Suite]] -> `has_test`
- [[CCN-PTRNG-BLACKBOX]] -> `has_test`
- [[EV_p064_ccn_ptrng_blackbox_90b_001]] -> `references`
- [[Table_16_SP_800-90B_Test_Suite_Notes|Table 16. SP 800-90B Test Suite– Notes]] -> `summarizes`
- [[PTRNG.17]] -> `validated_by`
