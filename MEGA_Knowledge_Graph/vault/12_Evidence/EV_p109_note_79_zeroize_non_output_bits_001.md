---
id: evidence-note-79
title: EV_p109_note_79_zeroize_non_output_bits_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 79 [Zeroize Non-Output Bits]"
---

# EV_p109_note_79_zeroize_non_output_bits_001

## Evidence text
Note 79 [Zeroize Non-Output Bits]

Any internal random number bits not included in the response to the request shall not be stored and must be securely destroyed.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.3 Request Length. It supports [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]].

## Relations
- Parent: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]]

## Incoming edges
- [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]] -> `evidenced_by`
- [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
