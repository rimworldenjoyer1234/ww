---
id: note-81
title: "Note 81 [Algorithmic Properties.1]"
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
  - 5.4.1.3.5 Forward Secrecy
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Algorithmic Properties.1
  - Note 81
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 81 [Algorithmic Properties.1]

## Normative note
Note 81 [Algorithmic Properties.1]

Forward secrecy and backward secrecy requirements shall be guaranteed by the algorithmic properties of the DRNG, i.e., by the interaction of the state transition function and the output function. A lack of algorithmic properties cannot be compensated for by other measures, e.g., by high-entropy additional input.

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
- Evidence: [[EV_p110_note_81_algorithmic_properties_1_001]]

## Evidence
- Pages 110 to 110: Note 81 [Algorithmic Properties.1] Forward secrecy and backward secrecy requirements shall be guaranteed by the algorithmic properties of the DRNG, i.e., by the interaction of the state transition function and the output function. A lack of algorithmic properties cannot be compensated for by other measures, e.g., by high-entropy additional input.
- Evidence notes: [[EV_p110_note_81_algorithmic_properties_1_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p110_note_81_algorithmic_properties_1_001]]
- `part_of` -> [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]] -> `constrained_by`
- [[DRNG.09]] -> `constrained_by`
- [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_note`
- [[Table_38_Forward_Secrecy_Notes|Table 38. Forward Secrecy – Notes]] -> `has_note`
- [[EV_p110_note_81_algorithmic_properties_1_001]] -> `references`
