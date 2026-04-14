---
id: evidence-note-53
title: EV_p084_note_53_entropy_counter_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 84
page_end: 84
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.1 DESIGN REVIEW
  - 4.4.1.1.2 Entropy Pool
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
  - "Note 53 [Entropy Counter]"
---

# EV_p084_note_53_entropy_counter_001

## Evidence text
Note 53 [Entropy Counter]

The entropy counter, which can be implicit or explicit, shall comply with the following conditions: - It shall be initialized to zero. - It shall be incremented by the estimated amount of entropy contributed by each block of raw random numbers mixed into the entropy pool. - It shall be decremented by the number of bits extracted from the pool as internal random numbers. - Its updates shall be consistent with the behavior of the mixing function. - Its value shall never exceed the maximum amount of entropy that the pool can store, determined by the data size of the entropy pool. - Most importantly, the TOE shall never output more internal random number bits than indicated by the current value of the entropy counter. Note: Any entropy estimation for the raw random numbers shall be derived from structured heuristic analysis of the noise sources, that have been successfully verified by the CCN-NPTRNG-ENTROPY/HeuristicAnalysis evaluation test.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.2 Entropy Pool. It supports [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]].

## Relations
- Parent: [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]]

## Incoming edges
- [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]] -> `evidenced_by`
- [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
