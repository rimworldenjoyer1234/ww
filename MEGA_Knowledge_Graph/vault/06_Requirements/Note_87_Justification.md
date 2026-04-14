---
id: note-87
title: "Note 87 [Justification]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 114
page_end: 115
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.10 Statistical Inconspicuousness
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Justification
  - Note 87
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 87 [Justification]

## Normative note
Note 87 [Justification]

The statistical inconspicuousness justification shall be supported by theorical considerations supported by statistical tests, with justification of the choice. Note 87 [Justification] Usually, evidence that the DRNG fulfills this requirement can be given by theoretical arguments about the implemented cryptographic mechanisms, by leveraging widely recognized distributional assumptions.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.10 Statistical Inconspicuousness.

## Relations
- Parent: [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]], [[CCN-DRNG]], [[CCN-DRNG-ALGORITHMIC]], [[Table_42_Statistical_Inconspicuousness_Notes|Table 42. Statistical Inconspicuousness – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p114_note_87_justification_001]]

## Evidence
- Pages 114 to 115: Note 87 [Justification] The statistical inconspicuousness justification shall be supported by theorical considerations supported by statistical tests, with justification of the choice. Note 87 [Justification] Usually, evidence that the DRNG fulfills this requirement can be given by theoretical arguments about the implemented cryptographic mechanisms, by leveraging widely recognized distributional assumptions. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p114_note_87_justification_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p114_note_87_justification_001]]
- `part_of` -> [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]] -> `constrained_by`
- [[DRNG.14]] -> `constrained_by`
- [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_note`
- [[Table_42_Statistical_Inconspicuousness_Notes|Table 42. Statistical Inconspicuousness – Notes]] -> `has_note`
- [[EV_p114_note_87_justification_001]] -> `references`
