---
id: req-ptrng-16
title: PTRNG.16
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 62
page_end: 63
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.6 BLACK-BOX STATISTICAL TESTING
  - 2.4.1.6.1 AIS-31 Test Suite
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-BLACKBOX/AIS31
note_ids:
  - Note 43
  - Note 44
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

# PTRNG.16

## Normative text
- The TOE shall [PTRNG.16] generate internal random numbers that pass the test suite 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 according to the specific notes below:

AIS-31 Testing CCN Class Notes Note 42 CCN-PTRNG Note 43 Note 44

Table 15. AIS-31 Testing – Notes

Note 43 [AIS-31 Test Suite]

The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 from AIS-31, as defined in section 4.6.4 of the technical reference [FCRNG], shall be employed.

Note 44 [Evaluation Rules]

For each dataset (corresponding to each value of the admissible range of environmental conditions), the test suite requires 2040000 bits. Note 44 [Evaluation Rules] The internal random bits for each dataset shall be acquired during normal operation and should be consecutive. The following rules apply: a) The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is passed if all individual statistical tests have been passed. b) If at least one individual statistical test has failed, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 test suite is failed. c) If the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite has failed, it shall be applied a second time. If the second trial is successful, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is viewed as passed. Another repetition of the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is not allowed. d) Rules (a) to (c) apply separately for all admissible range of environmental conditions, for which 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 is applied. All the results, datasets and tools shall be presented in I_TEST.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.6 BLACK-BOX STATISTICAL TESTING, 2.4.1.6.1 AIS-31 Test Suite. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]], [[CCN-PTRNG-BLACKBOX]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]], [[CCN-PTRNG-BLACKBOX]], [[CCN-PTRNG]], [[I_TEST]]
- Inputs: [[I_TEST]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]]
- Standards: None recorded.
- Evidence: [[EV_p062_ptrng_16_001]]

## Evidence
- Pages 62 to 63: - The TOE shall [PTRNG.16] generate internal random numbers that pass the test suite 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 according to the specific notes below: AIS-31 Testing CCN Class Notes Note 42 CCN-PTRNG Note 43 Note 44 Table 15. AIS-31 Testing – Notes Note 43 [AIS-31 Test Suite] The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 from AIS-31, as defined in section 4.6.4 of the technical reference [FCRNG], shall be employed. Note 44 [Evaluation Rules] For each dataset (corresponding to each value of the admissible range of environmental conditions), the test suite requires 2040000 bits. Note 44 [Evaluation Rules] The internal random bits for each dat...
- Evidence notes: [[EV_p062_ptrng_16_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_43_AIS-31_Test_Suite|Note 43 [AIS-31 Test Suite]]]
- `constrained_by` -> [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]]
- `evidenced_by` -> [[EV_p062_ptrng_16_001]]
- `part_of` -> [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]]
- `part_of` -> [[CCN-PTRNG-BLACKBOX]]
- `requires_input` -> [[I_TEST]]
- `validated_by` -> [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]]

## Incoming edges
- [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-BLACKBOX]] -> `has_requirement`
- [[EV_p062_ptrng_16_001]] -> `references`
- [[Table_15_AIS-31_Testing_Notes|Table 15. AIS-31 Testing – Notes]] -> `summarizes`
- [[I_TEST]] -> `supports`
- [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]] -> `validates`
