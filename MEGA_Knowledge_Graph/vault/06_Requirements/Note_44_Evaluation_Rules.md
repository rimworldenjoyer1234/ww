---
id: note-44
title: "Note 44 [Evaluation Rules]"
type: note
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
test_ids: []
note_ids: []
aliases:
  - Evaluation Rules
  - Note 44
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 44 [Evaluation Rules]

## Normative note
Note 44 [Evaluation Rules]

For each dataset (corresponding to each value of the admissible range of environmental conditions), the test suite requires 2040000 bits. Note 44 [Evaluation Rules] The internal random bits for each dataset shall be acquired during normal operation and should be consecutive. The following rules apply: a) The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is passed if all individual statistical tests have been passed. b) If at least one individual statistical test has failed, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 test suite is failed. c) If the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite has failed, it shall be applied a second time. If the second trial is successful, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is viewed as passed. Another repetition of the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is not allowed. d) Rules (a) to (c) apply separately for all admissible range of environmental conditions, for which 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 is applied. All the results, datasets and tools shall be presented in I_TEST.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.6 BLACK-BOX STATISTICAL TESTING, 2.4.1.6.1 AIS-31 Test Suite.

## Relations
- Parent: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]], [[CCN-PTRNG]], [[CCN-PTRNG-BLACKBOX]], [[Table_15_AIS-31_Testing_Notes|Table 15. AIS-31 Testing – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p062_note_44_evaluation_rules_001]]

## Evidence
- Pages 62 to 63: Note 44 [Evaluation Rules] For each dataset (corresponding to each value of the admissible range of environmental conditions), the test suite requires 2040000 bits. Note 44 [Evaluation Rules] The internal random bits for each dataset shall be acquired during normal operation and should be consecutive. The following rules apply: a) The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is passed if all individual statistical tests have been passed. b) If at least one individual statistical test has failed, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 test suite is failed. c) If the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite has failed, it shall be applied...
- Evidence notes: [[EV_p062_note_44_evaluation_rules_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p062_note_44_evaluation_rules_001]]
- `part_of` -> [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]]

## Incoming edges
- [[CCN-PTRNG-BLACKBOX_AIS31|CCN-PTRNG-BLACKBOX/AIS31]] -> `constrained_by`
- [[PTRNG.16]] -> `constrained_by`
- [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-BLACKBOX]] -> `has_note`
- [[Table_15_AIS-31_Testing_Notes|Table 15. AIS-31 Testing – Notes]] -> `has_note`
- [[EV_p062_note_44_evaluation_rules_001]] -> `references`
