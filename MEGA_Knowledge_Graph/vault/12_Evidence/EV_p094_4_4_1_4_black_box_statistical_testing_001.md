---
id: evidence-section-4-4-1-4-black-box-statistical-testing
title: EV_p094_4_4_1_4_black_box_statistical_testing_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 94
page_end: 96
section_refs:
  - 4.4.1.4 BLACK-BOX STATISTICAL TESTING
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
  - 4.4.1.4 BLACK-BOX STATISTICAL TESTING
---

# EV_p094_4_4_1_4_black_box_statistical_testing_001

## Evidence text
4.4.1.4 BLACK-BOX STATISTICAL TESTING

261. This topic defines the evaluation tests required to fulfill the CCN-NPTRNG- BLACKBOX evaluation task. 262. These tests apply the standard black-box statistical test suites defined in [SP 800- 90B]. It shall be noted that the results obtained in this task serve merely as a sanity check, since black-box statistical tests alone can only be considered a necessary, but not sufficient, condition for the satisfactory evaluation of an entropy source.

4.4.1.4.1 SP 800-90B Test Suite - The TOE shall [NPTRNG.09] generate raw random numbers and internal random numbers that pass the entropy estimation and statistical testing procedures described in [SP 800-90B] and follow the specific notes below: SP 800-90B Test Suite CCN Class Notes Note 68 CCN-NPTRNG Note 69

Table 30. SP 800-90B Test Suite– Notes

Note 68 [Block Assessment]

In order to obtain a black box min-entropy estimate per raw random number 𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏 bit, denoted as ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , the vendor shall perform the following steps on the output of all such noise sources: - All the min-entropy estimators described in section 6.2 of the [SP 800- 90B] document shall be applied to the collected raw random numbers. 𝑡𝑡𝑡𝑡𝑡𝑡𝑡𝑡 The lowest estimator value shall be credited as ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . - The above-mentioned shall be repeated for the different datasets generated under all admissible range of operational conditions. - Each dataset shall contain at least 1,000,000 consecutive samples of raw random numbers collected during normal operation. The same process shall be performed over the internal random numbers, in order to produce a black box min-entropy estimate per internal random 𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏 number bit, denoted as ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , according to the requirements presented in [SP 800-90B]. All the results, datasets and tools shall be presented in I_TEST_NP.

Note 69 [Restart Assessment]

The restart tests defined in Section 3.1.4 of the [SP 800-90B] document shall be applied to the raw random numbers genera

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4.4.1.4 BLACK-BOX STATISTICAL TESTING. It supports [[4.4.1.4_BLACK-BOX_STATISTICAL_TESTING|4.4.1.4 BLACK-BOX STATISTICAL TESTING]].

## Relations
- Parent: [[4.4.1.4_BLACK-BOX_STATISTICAL_TESTING|4.4.1.4 BLACK-BOX STATISTICAL TESTING]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4.4.1.4_BLACK-BOX_STATISTICAL_TESTING|4.4.1.4 BLACK-BOX STATISTICAL TESTING]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4.4.1.4_BLACK-BOX_STATISTICAL_TESTING|4.4.1.4 BLACK-BOX STATISTICAL TESTING]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4.4.1.4_BLACK-BOX_STATISTICAL_TESTING|4.4.1.4 BLACK-BOX STATISTICAL TESTING]]

## Incoming edges
- [[4.4.1.4_BLACK-BOX_STATISTICAL_TESTING|4.4.1.4 BLACK-BOX STATISTICAL TESTING]] -> `evidenced_by`
- [[4.4.1.4_BLACK-BOX_STATISTICAL_TESTING|4.4.1.4 BLACK-BOX STATISTICAL TESTING]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
