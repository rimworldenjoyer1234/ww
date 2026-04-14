---
id: evidence-note-44
title: EV_p062_note_44_evaluation_rules_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 44 [Evaluation Rules]"
---

# EV_p062_note_44_evaluation_rules_001

## Evidence text
Note 44 [Evaluation Rules]

For each dataset (corresponding to each value of the admissible range of environmental conditions), the test suite requires 2040000 bits. Note 44 [Evaluation Rules] The internal random bits for each dataset shall be acquired during normal operation and should be consecutive. The following rules apply: a) The 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is passed if all individual statistical tests have been passed. b) If at least one individual statistical test has failed, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 test suite is failed. c) If the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite has failed, it shall be applied a second time. If the second trial is successful, the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is viewed as passed. Another repetition of the 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 black box test suite is not allowed. d) Rules (a) to (c) apply separately for all admissible range of environmental conditions, for which 𝑇𝑇𝑖𝑖𝑖𝑖𝑖𝑖 is applied. All the results, datasets and tools shall be presented in I_TEST.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.6 BLACK-BOX STATISTICAL TESTING, 2.4.1.6.1 AIS-31 Test Suite. It supports [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]].

## Relations
- Parent: [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]]

## Incoming edges
- [[Note_44_Evaluation_Rules|Note 44 [Evaluation Rules]]] -> `evidenced_by`
- [[2.4.1.6.1_AIS-31_Test_Suite|2.4.1.6.1 AIS-31 Test Suite]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
