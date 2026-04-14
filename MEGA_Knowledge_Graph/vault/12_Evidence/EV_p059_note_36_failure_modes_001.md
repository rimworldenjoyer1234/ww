---
id: evidence-note-36
title: EV_p059_note_36_failure_modes_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 36 [Failure Modes]"
---

# EV_p059_note_36_failure_modes_001

## Evidence text
Note 36 [Failure Modes]

The design of the Total Failure Test shall be justified by a detailed study of the noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random signal and the resulting internal random numbers entropy, and explain how each scenario is reliably detected by the Total Failure Test. As an example (for a ring oscillator-based noise source): a ring oscillator may become locked due to aging or supply voltage failure, producing a static output signal with zero oscillation frequency.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.2 Total Failure Test. It supports [[Note_36_Failure_Modes|Note 36 [Failure Modes]]].

## Relations
- Parent: [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_36_Failure_Modes|Note 36 [Failure Modes]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_36_Failure_Modes|Note 36 [Failure Modes]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_36_Failure_Modes|Note 36 [Failure Modes]]]

## Incoming edges
- [[Note_36_Failure_Modes|Note 36 [Failure Modes]]] -> `evidenced_by`
- [[2.4.1.5.2_Total_Failure_Test|2.4.1.5.2 Total Failure Test]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
