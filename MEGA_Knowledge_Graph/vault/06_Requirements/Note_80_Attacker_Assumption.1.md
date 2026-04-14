---
id: note-80
title: "Note 80 [Attacker Assumption.1]"
type: note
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
aliases:
  - Attacker Assumption.1
  - Note 80
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 80 [Attacker Assumption.1]

## Normative note
Note 80 [Attacker Assumption.1]

The effective internal state and its size shall be determined under the assumption that the attacker knows a large number of internal random numbers. For the reseeding procedure, the least favorable scenario shall be assumed where an attacker knows the previous internal state. In particular, the following (conceivable) reasoning will not be accepted for verifying this requirement: since immediately after the seeding procedure/reseeding procedure an attacker did not have a chance to collect any information about the DRNG, any part of the internal state (apart from publicly known input) is unknown and thus effective.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.4 Effective Internal State.

## Relations
- Parent: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]], [[CCN-DRNG]], [[CCN-DRNG-ALGORITHMIC]], [[Table_37_Effective_Internal_State_Notes|Table 37. Effective Internal State – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p110_note_80_attacker_assumption_1_001]]

## Evidence
- Pages 110 to 110: Note 80 [Attacker Assumption.1] The effective internal state and its size shall be determined under the assumption that the attacker knows a large number of internal random numbers. For the reseeding procedure, the least favorable scenario shall be assumed where an attacker knows the previous internal state. In particular, the following (conceivable) reasoning will not be accepted for verifying this requirement: since immediately after the seeding procedure/reseeding procedure an attacker did not have a chance to collect any information about the DRNG, any part of the internal state (apart...
- Evidence notes: [[EV_p110_note_80_attacker_assumption_1_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p110_note_80_attacker_assumption_1_001]]
- `part_of` -> [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]] -> `constrained_by`
- [[DRNG.08]] -> `constrained_by`
- [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_note`
- [[Table_37_Effective_Internal_State_Notes|Table 37. Effective Internal State – Notes]] -> `has_note`
- [[EV_p110_note_80_attacker_assumption_1_001]] -> `references`
