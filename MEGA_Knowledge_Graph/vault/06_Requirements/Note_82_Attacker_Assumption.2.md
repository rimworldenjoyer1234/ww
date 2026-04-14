---
id: note-82
title: "Note 82 [Attacker Assumption.2]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 111
page_end: 111
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.5 Forward Secrecy
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Attacker Assumption.2
  - Note 82
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 82 [Attacker Assumption.2]

## Normative note
Note 82 [Attacker Assumption.2]

When providing the forward secrecy and the backward secrecy properties, it shall be assumed that an attacker knows a sequence of internal random numbers generated within one or several requests.

## Role in Source Document
This note is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.5 Forward Secrecy.

## Relations
- Parent: [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]], [[CCN-DRNG]], [[CCN-DRNG-ALGORITHMIC]], [[Table_38_Forward_Secrecy_Notes|Table 38. Forward Secrecy – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p111_note_82_attacker_assumption_2_001]]

## Evidence
- Pages 111 to 111: Note 82 [Attacker Assumption.2] When providing the forward secrecy and the backward secrecy properties, it shall be assumed that an attacker knows a sequence of internal random numbers generated within one or several requests.
- Evidence notes: [[EV_p111_note_82_attacker_assumption_2_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p111_note_82_attacker_assumption_2_001]]
- `part_of` -> [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]] -> `constrained_by`
- [[DRNG.09]] -> `constrained_by`
- [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_note`
- [[Table_38_Forward_Secrecy_Notes|Table 38. Forward Secrecy – Notes]] -> `has_note`
- [[EV_p111_note_82_attacker_assumption_2_001]] -> `references`
