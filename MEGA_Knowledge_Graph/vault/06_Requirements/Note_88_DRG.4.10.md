---
id: note-88
title: "Note 88 [DRG.4.10]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 129
page_end: 129
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.10 Enhanced Forward Secrecy
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - DRG.4.10
  - Note 88
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 88 [DRG.4.10]

## Normative note
Note 88 [DRG.4.10]

Enhanced forward secrecy shall be achieved by the reseeding procedure or by high-entropy additional input such as that the effective internal state has a min-entropy of, at least, 240 bits. Both methods can be applied by the EDRNG. By employing the above-mentioned methods, enhanced forward secrecy can be provided on demand, based on a designated condition or by following a time-based policy. As a minimum requirement, until the next reseeding procedure, or the next high-entropy additional input is injected, at most 217 internal random number bits shall be generated. The concrete procedure followed by the TOE to achieve enhanced forward secrecy shall be documented and justified.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.10 Enhanced Forward Secrecy.

## Relations
- Parent: [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]], [[CCN-EDRNG]], [[CCN-EDRNG-ALGORITHMIC]], [[Table_54_Enhanced_Forward_Secrecy_Notes|Table 54. Enhanced Forward Secrecy – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p129_note_88_drg_4_10_001]]

## Evidence
- Pages 129 to 129: Note 88 [DRG.4.10] Enhanced forward secrecy shall be achieved by the reseeding procedure or by high-entropy additional input such as that the effective internal state has a min-entropy of, at least, 240 bits. Both methods can be applied by the EDRNG. By employing the above-mentioned methods, enhanced forward secrecy can be provided on demand, based on a designated condition or by following a time-based policy. As a minimum requirement, until the next reseeding procedure, or the next high-entropy additional input is injected, at most 217 internal random number bits shall be generated. The co...
- Evidence notes: [[EV_p129_note_88_drg_4_10_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p129_note_88_drg_4_10_001]]
- `part_of` -> [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]]

## Incoming edges
- [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]] -> `constrained_by`
- [[EDRNG.14]] -> `constrained_by`
- [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]] -> `has_note`
- [[CCN-EDRNG]] -> `has_note`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_note`
- [[Table_54_Enhanced_Forward_Secrecy_Notes|Table 54. Enhanced Forward Secrecy – Notes]] -> `has_note`
- [[EV_p129_note_88_drg_4_10_001]] -> `references`
