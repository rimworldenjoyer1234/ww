---
id: evidence-note-85
title: EV_p112_note_85_attacker_assumption_3_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 85 [Attacker Assumption.3]"
---

# EV_p112_note_85_attacker_assumption_3_001

## Evidence text
Note 85 [Attacker Assumption.3]

When providing enhanced backward secrecy property, it shall be assumed that an attacker knows the current internal state of the DRNG (after the request is performed) and (if relevant) the last additional input. In contrast to forward secrecy and backward secrecy, the size of the effective internal state is not relevant for enhanced backward secrecy—assuming that Note 85 [Attacker Assumption.3] sufficient entropy has been injected—since the attacker is assumed to have full knowledge of the internal state in any case.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.7 Enhanced Backward Secrecy. It supports [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]].

## Relations
- Parent: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]]

## Incoming edges
- [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]] -> `evidenced_by`
- [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
