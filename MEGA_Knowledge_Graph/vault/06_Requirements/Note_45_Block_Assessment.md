---
id: note-45
title: "Note 45 [Block Assessment]"
type: note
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
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 45
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 45 [Block Assessment]

## Normative note
Note 45 [Block Assessment]

In order to obtain a black box min-entropy estimate per raw random number 𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏 bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 : - All the min-entropy estimators described in section 6.2 of the [SP 800- 90B] document shall be applied. The lowest estimator value shall be 𝑡𝑡𝑡𝑡𝑡𝑡𝑡𝑡 credited as ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . - The above-mentioned shall be repeated for different datasets generated under all admissible range of environmental conditions. - Each dataset shall contain at least 1,000,000 consecutive samples of raw random numbers collected during normal operation. The same process shall be performed over the internal random numbers, in order to produce a black box min-entropy estimate per internal random 𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏 number bit, denoted as ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , according to the requirements presented in [SP 800-90B]. All the results, datasets and tools shall be presented in I_TEST.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.6 BLACK-BOX STATISTICAL TESTING, 2.4.1.6.2 SP 800-90B Test Suite.

## Relations
- Parent: [[2.4.1.6.2_SP_800-90B_Test_Suite|2.4.1.6.2 SP 800-90B Test Suite]], [[CCN-PTRNG]], [[CCN-PTRNG-BLACKBOX]], [[Table_16_SP_800-90B_Test_Suite_Notes|Table 16. SP 800-90B Test Suite– Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p064_note_45_block_assessment_001]]

## Evidence
- Pages 64 to 64: Note 45 [Block Assessment] In order to obtain a black box min-entropy estimate per raw random number 𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏𝑏 bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 : - All the min-entropy estimators described in section 6.2 of the [SP 800- 90B] document shall be applied. The lowest estimator value shall be 𝑡𝑡𝑡𝑡𝑡𝑡𝑡𝑡 credited as ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . - The above-mentioned shall be repeated for different datasets generated under all admissible range of environmental conditions. - Each dataset shall contain at least 1,000,000 consecutive samples of raw random numbers collected during normal operation. The same process shall be performed over th...
- Evidence notes: [[EV_p064_note_45_block_assessment_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p064_note_45_block_assessment_001]]
- `part_of` -> [[2.4.1.6.2_SP_800-90B_Test_Suite|2.4.1.6.2 SP 800-90B Test Suite]]

## Incoming edges
- [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]] -> `constrained_by`
- [[PTRNG.17]] -> `constrained_by`
- [[2.4.1.6.2_SP_800-90B_Test_Suite|2.4.1.6.2 SP 800-90B Test Suite]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-BLACKBOX]] -> `has_note`
- [[Table_16_SP_800-90B_Test_Suite_Notes|Table 16. SP 800-90B Test Suite– Notes]] -> `has_note`
- [[EV_p064_note_45_block_assessment_001]] -> `references`
