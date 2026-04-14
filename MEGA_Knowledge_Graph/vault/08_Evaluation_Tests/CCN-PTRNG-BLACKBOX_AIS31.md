---
id: test-ccn-ptrng-blackbox-ais31
title: CCN-PTRNG-BLACKBOX/AIS31
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 63
page_end: 63
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.6 BLACK-BOX STATISTICAL TESTING
  - 2.4.1.6.1 AIS-31 Test Suite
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

# CCN-PTRNG-BLACKBOX/AIS31

## Procedural description
CCN-PTRNG-BLACKBOX/AIS31 Inputs

Verify, using I_TEST, that the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite was applied properly by the vendor, following the specific notes from Table 15 and that the internal random numbers successfully pass the test suite. I_TEST

Additionally, validate the results by repeating all tests using the data provided in I_TEST.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.6 BLACK-BOX STATISTICAL TESTING, 2.4.1.6.1 AIS-31 Test Suite. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.16]]
- Inputs: [[I_TEST]]
- Tasks: None recorded.
- Tests: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]], [[CCN-PTRNG-BLACKBOX]]
- Standards: None recorded.
- Evidence: [[EV_p063_ccn_ptrng_blackbox_ais31_001]]

## Evidence
- Pages 63 to 63: CCN-PTRNG-BLACKBOX/AIS31 Inputs Verify, using I_TEST, that the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite was applied properly by the vendor, following the specific notes from Table 15 and that the internal random numbers successfully pass the test suite. I_TEST Additionally, validate the results by repeating all tests using the data provided in I_TEST.
- Evidence notes: [[EV_p063_ccn_ptrng_blackbox_ais31_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_42_Validation_Conditions|Note 42 [Validation Conditions]]]
- `constrained_by` -> [[Note_43_AIS-31_Test_Suite|Note 43 [AIS-31 Test Suite]]]
- `constrained_by` -> [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]]
- `evidenced_by` -> [[EV_p063_ccn_ptrng_blackbox_ais31_001]]
- `part_of` -> [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]]
- `requires_input` -> [[I_TEST]]
- `validates` -> [[PTRNG.16]]

## Incoming edges
- [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]] -> `has_test`
- [[CCN-PTRNG-BLACKBOX]] -> `has_test`
- [[EV_p063_ccn_ptrng_blackbox_ais31_001]] -> `references`
- [[Table_15_AIS-31_Testing_Notes|Table 15. AIS-31 Testing – Notes]] -> `summarizes`
- [[PTRNG.16]] -> `validated_by`
