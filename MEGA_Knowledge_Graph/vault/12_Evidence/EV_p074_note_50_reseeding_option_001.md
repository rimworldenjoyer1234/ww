---
id: evidence-note-50
title: EV_p074_note_50_reseeding_option_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 74
page_end: 74
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.3 POST-PROCESSING EVALUATION
  - 3.4.1.3.2 Entropy Injection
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
  - "Note 50 [Reseeding Option]"
---

# EV_p074_note_50_reseeding_option_001

## Evidence text
Note 50 [Reseeding Option]

If the reseeding procedure is used to incorporate the intermediate random numbers, the state transition function of the DRNG shall be applied after the last internal random number has been generated. When the PTRNG starts, the internal state of the DRNG (used as the cryptographic post-processing component) has not yet received any entropy from the intermediate random numbers. Thus, only during start-up may a seeding procedure be used instead of a reseeding procedure.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.3 POST-PROCESSING EVALUATION, 3.4.1.3.2 Entropy Injection. It supports [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]].

## Relations
- Parent: [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]]

## Incoming edges
- [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]] -> `evidenced_by`
- [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
