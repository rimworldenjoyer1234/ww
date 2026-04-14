---
id: evidence-note-68
title: EV_p095_note_68_block_assessment_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 95
page_end: 95
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.4 BLACK-BOX STATISTICAL TESTING
  - 4.4.1.4.1 SP 800-90B Test Suite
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
  - "Note 68 [Block Assessment]"
---

# EV_p095_note_68_block_assessment_001

## Evidence text
Note 68 [Block Assessment]

In order to obtain a black box min-entropy estimate per raw random number 𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏 bit, denoted as ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , the vendor shall perform the following steps on the output of all such noise sources: - All the min-entropy estimators described in section 6.2 of the [SP 800- 90B] document shall be applied to the collected raw random numbers. 𝑡𝑡𝑡𝑡𝑡𝑡𝑡𝑡 The lowest estimator value shall be credited as ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . - The above-mentioned shall be repeated for the different datasets generated under all admissible range of operational conditions. - Each dataset shall contain at least 1,000,000 consecutive samples of raw random numbers collected during normal operation. The same process shall be performed over the internal random numbers, in order to produce a black box min-entropy estimate per internal random 𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏 number bit, denoted as ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , according to the requirements presented in [SP 800-90B]. All the results, datasets and tools shall be presented in I_TEST_NP.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.4 BLACK-BOX STATISTICAL TESTING, 4.4.1.4.1 SP 800-90B Test Suite. It supports [[Note_68_Block_Assessment|Note 68 [Block Assessment]]].

## Relations
- Parent: [[4.4.1.4.1_SP_800-90B_Test_Suite|4.4.1.4.1 SP 800-90B Test Suite]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_68_Block_Assessment|Note 68 [Block Assessment]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_68_Block_Assessment|Note 68 [Block Assessment]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_68_Block_Assessment|Note 68 [Block Assessment]]]

## Incoming edges
- [[Note_68_Block_Assessment|Note 68 [Block Assessment]]] -> `evidenced_by`
- [[4.4.1.4.1_SP_800-90B_Test_Suite|4.4.1.4.1 SP 800-90B Test Suite]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
