---
id: evidence-section-2-4-1-6-1-ais-31-test-suite
title: EV_p062_2_4_1_6_1_ais_31_test_suite_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 62
page_end: 63
section_refs:
  - 2.4.1.6.1 AIS-31 Test Suite
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 2.4.1.6.1 AIS-31 Test Suite
---

# EV_p062_2_4_1_6_1_ais_31_test_suite_001

## Evidence text
2.4.1.6.1 AIS-31 Test Suite - The TOE shall [PTRNG.16] generate internal random numbers that pass the test suite 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 according to the specific notes below:

AIS-31 Testing CCN Class Notes Note 42 CCN-PTRNG Note 43 Note 44

Table 15. AIS-31 Testing – Notes

Note 43 [AIS-31 Test Suite]

The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 from AIS-31, as defined in section 4.6.4 of the technical reference [FCRNG], shall be employed.

Note 44 [Evaluation Rules]

For each dataset (corresponding to each value of the admissible range of environmental conditions), the test suite requires 2040000 bits. Note 44 [Evaluation Rules] The internal random bits for each dataset shall be acquired during normal operation and should be consecutive. The following rules apply: a) The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is passed if all individual statistical tests have been passed. b) If at least one individual statistical test has failed, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 test suite is failed. c) If the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite has failed, it shall be applied a second time. If the second trial is successful, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is viewed as passed. Another repetition of the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is not allowed. d) Rules (a) to (c) apply separately for all admissible range of environmental conditions, for which 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 is applied. All the results, datasets and tools shall be presented in I_TEST.

- The tester shall perform the following evaluation test:

CCN-PTRNG-BLACKBOX/AIS31 Inputs

Verify, using I_TEST, that the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite was applied properly by the vendor, following the specific notes from Table 15 and that the internal random numbers successfully pass the test suite. I_TEST

Additionally, validate the results by repeating all tests using the data provided in I_TEST.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.6.1 AIS-31 Test Suite. It supports [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]].

## Relations
- Parent: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]]

## Incoming edges
- [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]] -> `evidenced_by`
- [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
