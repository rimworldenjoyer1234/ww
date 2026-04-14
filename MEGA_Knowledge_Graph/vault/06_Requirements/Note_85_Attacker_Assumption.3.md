---
id: note-85
title: "Note 85 [Attacker Assumption.3]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 112
page_end: 113
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.7 Enhanced Backward Secrecy
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Attacker Assumption.3
  - Note 85
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 85 [Attacker Assumption.3]

## Normative note
Note 85 [Attacker Assumption.3]

When providing enhanced backward secrecy property, it shall be assumed that an attacker knows the current internal state of the DRNG (after the request is performed) and (if relevant) the last additional input. In contrast to forward secrecy and backward secrecy, the size of the effective internal state is not relevant for enhanced backward secrecy—assuming that Note 85 [Attacker Assumption.3] sufficient entropy has been injected—since the attacker is assumed to have full knowledge of the internal state in any case.

## Role in Source Document
This note is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.7 Enhanced Backward Secrecy.

## Relations
- Parent: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]], [[CCN-DRNG]], [[CCN-DRNG-ALGORITHMIC]], [[Table_40_Enhanced_Backward_Secrecy_Notes|Table 40. Enhanced Backward Secrecy – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p112_note_85_attacker_assumption_3_001]]

## Evidence
- Pages 112 to 113: Note 85 [Attacker Assumption.3] When providing enhanced backward secrecy property, it shall be assumed that an attacker knows the current internal state of the DRNG (after the request is performed) and (if relevant) the last additional input. In contrast to forward secrecy and backward secrecy, the size of the effective internal state is not relevant for enhanced backward secrecy—assuming that Note 85 [Attacker Assumption.3] sufficient entropy has been injected—since the attacker is assumed to have full knowledge of the internal state in any case.
- Evidence notes: [[EV_p112_note_85_attacker_assumption_3_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p112_note_85_attacker_assumption_3_001]]
- `part_of` -> [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]] -> `constrained_by`
- [[DRNG.11]] -> `constrained_by`
- [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_note`
- [[Table_40_Enhanced_Backward_Secrecy_Notes|Table 40. Enhanced Backward Secrecy – Notes]] -> `has_note`
- [[EV_p112_note_85_attacker_assumption_3_001]] -> `references`
