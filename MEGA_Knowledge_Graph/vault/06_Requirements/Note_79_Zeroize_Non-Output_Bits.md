---
id: note-79
title: "Note 79 [Zeroize Non-Output Bits]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 109
page_end: 109
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.3 Request Length
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 79
  - Zeroize Non-Output Bits
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 79 [Zeroize Non-Output Bits]

## Normative note
Note 79 [Zeroize Non-Output Bits]

Any internal random number bits not included in the response to the request shall not be stored and must be securely destroyed.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.3 Request Length.

## Relations
- Parent: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]], [[CCN-DRNG]], [[CCN-DRNG-ALGORITHMIC]], [[Table_36_Request_Length_Notes|Table 36. Request Length – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p109_note_79_zeroize_non_output_bits_001]]

## Evidence
- Pages 109 to 109: Note 79 [Zeroize Non-Output Bits] Any internal random number bits not included in the response to the request shall not be stored and must be securely destroyed. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p109_note_79_zeroize_non_output_bits_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p109_note_79_zeroize_non_output_bits_001]]
- `part_of` -> [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]] -> `constrained_by`
- [[DRNG.07]] -> `constrained_by`
- [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]] -> `has_note`
- [[CCN-DRNG]] -> `has_note`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_note`
- [[Table_36_Request_Length_Notes|Table 36. Request Length – Notes]] -> `has_note`
- [[EV_p109_note_79_zeroize_non_output_bits_001]] -> `references`
