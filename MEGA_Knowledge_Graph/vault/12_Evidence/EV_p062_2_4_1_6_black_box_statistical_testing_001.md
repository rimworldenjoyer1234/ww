---
id: evidence-section-2-4-1-6-black-box-statistical-testing
title: EV_p062_2_4_1_6_black_box_statistical_testing_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 62
page_end: 65
section_refs:
  - 2.4.1.6 BLACK-BOX STATISTICAL TESTING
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
  - 2.4.1.6 BLACK-BOX STATISTICAL TESTING
---

# EV_p062_2_4_1_6_black_box_statistical_testing_001

## Evidence text
2.4.1.6 BLACK-BOX STATISTICAL TESTING

198. This topic defines the evaluation tests required to fulfill the CCN-PTRNG- BLACKBOX evaluation task. 199. These tests apply the standard black-box statistical test suites defined in [SP 800- 90B] and AIS-31. It shall be noted that the results obtained in this task serve merely as a sanity check, since black-box statistical tests alone can only be considered a necessary, but not sufficient, condition for the satisfactory evaluation of an entropy source. 200. Considering the impact of environmental conditions on the behavior of the noise source, the following note applies to the entire task:

Note 42 [Validation Conditions]

The black box statistical test suites shall be applied under all admissible range of environmental conditions. All datasets shall be extracted from the correct interface (raw random numbers or internal random numbers) during normal operation and shall consist of consecutive samples.

2.4.1.6.1 AIS-31 Test Suite - The TOE shall [PTRNG.16] generate internal random numbers that pass the test suite 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 according to the specific notes below:

AIS-31 Testing CCN Class Notes Note 42 CCN-PTRNG Note 43 Note 44

Table 15. AIS-31 Testing – Notes

Note 43 [AIS-31 Test Suite]

The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 from AIS-31, as defined in section 4.6.4 of the technical reference [FCRNG], shall be employed.

Note 44 [Evaluation Rules]

For each dataset (corresponding to each value of the admissible range of environmental conditions), the test suite requires 2040000 bits. Note 44 [Evaluation Rules] The internal random bits for each dataset shall be acquired during normal operation and should be consecutive. The following rules apply: a) The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is passed if all individual statistical tests have been passed. b) If at least one individual statistical test has failed, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 test suite is failed. c) If the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite has failed, it shall be applied a second time. If the second trial is suc

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.6 BLACK-BOX STATISTICAL TESTING. It supports [[2.4.1.6_BLACK-BOX_STATISTICAL_TESTING|2.4.1.6 BLACK-BOX STATISTICAL TESTING]].

## Relations
- Parent: [[2.4.1.6_BLACK-BOX_STATISTICAL_TESTING|2.4.1.6 BLACK-BOX STATISTICAL TESTING]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.6_BLACK-BOX_STATISTICAL_TESTING|2.4.1.6 BLACK-BOX STATISTICAL TESTING]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.6_BLACK-BOX_STATISTICAL_TESTING|2.4.1.6 BLACK-BOX STATISTICAL TESTING]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.6_BLACK-BOX_STATISTICAL_TESTING|2.4.1.6 BLACK-BOX STATISTICAL TESTING]]

## Incoming edges
- [[2.4.1.6_BLACK-BOX_STATISTICAL_TESTING|2.4.1.6 BLACK-BOX STATISTICAL TESTING]] -> `evidenced_by`
- [[2.4.1.6_BLACK-BOX_STATISTICAL_TESTING|2.4.1.6 BLACK-BOX STATISTICAL TESTING]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
