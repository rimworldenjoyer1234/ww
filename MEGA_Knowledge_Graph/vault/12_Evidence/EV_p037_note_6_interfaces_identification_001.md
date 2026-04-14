---
id: evidence-note-06
title: EV_p037_note_6_interfaces_identification_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 37
page_end: 37
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.1 PTRNG DESIGN
  - 2.4.1.1.1 Functional Design Review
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
  - "Note 6 [Interfaces Identification]"
---

# EV_p037_note_6_interfaces_identification_001

## Evidence text
Note 6 [Interfaces Identification]

The functional design description shall clearly identify and describe all interfaces of the TOE. Internal interfaces shall be defined for each connection between the main blocks (Analog Noise Source, Digitizer, Post-Processing Block, Health Tests Block). External interfaces shall include, at minimum: - Power Interface, employed to power the TOE, which may influence the noise components. - Output Interface, which provides the internal random numbers to the consuming application. - Any Testing Interface which allows to gather data from the TOE for evaluation purposes. The method of interaction with each external interface shall be described.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.1 PTRNG DESIGN, 2.4.1.1.1 Functional Design Review. It supports [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]].

## Relations
- Parent: [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]]

## Incoming edges
- [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]] -> `evidenced_by`
- [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
