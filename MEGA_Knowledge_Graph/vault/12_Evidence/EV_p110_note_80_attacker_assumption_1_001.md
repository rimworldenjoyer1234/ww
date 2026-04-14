---
id: evidence-note-80
title: EV_p110_note_80_attacker_assumption_1_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 110
page_end: 110
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.4 Effective Internal State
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
  - "Note 80 [Attacker Assumption.1]"
---

# EV_p110_note_80_attacker_assumption_1_001

## Evidence text
Note 80 [Attacker Assumption.1]

The effective internal state and its size shall be determined under the assumption that the attacker knows a large number of internal random numbers. For the reseeding procedure, the least favorable scenario shall be assumed where an attacker knows the previous internal state. In particular, the following (conceivable) reasoning will not be accepted for verifying this requirement: since immediately after the seeding procedure/reseeding procedure an attacker did not have a chance to collect any information about the DRNG, any part of the internal state (apart from publicly known input) is unknown and thus effective.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.4 Effective Internal State. It supports [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]].

## Relations
- Parent: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]]

## Incoming edges
- [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]] -> `evidenced_by`
- [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
