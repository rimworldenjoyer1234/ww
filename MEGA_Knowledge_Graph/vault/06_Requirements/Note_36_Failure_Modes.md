---
id: note-36
title: "Note 36 [Failure Modes]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 59
page_end: 59
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.2 Total Failure Test
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 36
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 36 [Failure Modes]

## Normative note
Note 36 [Failure Modes]

The design of the Total Failure Test shall be justified by a detailed study of the noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random signal and the resulting internal random numbers entropy, and explain how each scenario is reliably detected by the Total Failure Test. As an example (for a ring oscillator-based noise source): a ring oscillator may become locked due to aging or supply voltage failure, producing a static output signal with zero oscillation frequency.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.2 Total Failure Test.

## Relations
- Parent: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]], [[CCN-PTRNG]], [[CCN-PTRNG-HEALTH]], [[Table_12_Total_Failure_Test_Notes|Table 12. Total Failure Test – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p059_note_36_failure_modes_001]]

## Evidence
- Pages 59 to 59: Note 36 [Failure Modes] The design of the Total Failure Test shall be justified by a detailed study of the noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random signal and the resulting internal random numbers entropy, and explain how each scenario is reliably detected by the Total Failure Test. As an example (for a ring oscillator-based noise source): a ring oscillator may become locked due to aging or supply voltage failure, producing a static output signal with zero oscillation frequency.
- Evidence notes: [[EV_p059_note_36_failure_modes_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p059_note_36_failure_modes_001]]
- `part_of` -> [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]]

## Incoming edges
- [[CCN-PTRNG-HEALTH_TotalFailure|CCN-PTRNG-HEALTH/TotalFailure]] -> `constrained_by`
- [[PTRNG.13]] -> `constrained_by`
- [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-HEALTH]] -> `has_note`
- [[Table_12_Total_Failure_Test_Notes|Table 12. Total Failure Test – Notes]] -> `has_note`
- [[EV_p059_note_36_failure_modes_001]] -> `references`
