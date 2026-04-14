---
id: note-06
title: "Note 6 [Interfaces Identification]"
type: note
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
aliases:
  - Interfaces Identification
  - Note 6
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 6 [Interfaces Identification]

## Normative note
Note 6 [Interfaces Identification]

The functional design description shall clearly identify and describe all interfaces of the TOE. Internal interfaces shall be defined for each connection between the main blocks (Analog Noise Source, Digitizer, Post-Processing Block, Health Tests Block). External interfaces shall include, at minimum: - Power Interface, employed to power the TOE, which may influence the noise components. - Output Interface, which provides the internal random numbers to the consuming application. - Any Testing Interface which allows to gather data from the TOE for evaluation purposes. The method of interaction with each external interface shall be described.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.1 PTRNG DESIGN, 2.4.1.1.1 Functional Design Review.

## Relations
- Parent: [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]], [[CCN-PTRNG]], [[CCN-PTRNG-DESIGN]], [[Table_2_Functional_Design_Review_Notes|Table 2. Functional Design Review – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p037_note_6_interfaces_identification_001]]

## Evidence
- Pages 37 to 37: Note 6 [Interfaces Identification] The functional design description shall clearly identify and describe all interfaces of the TOE. Internal interfaces shall be defined for each connection between the main blocks (Analog Noise Source, Digitizer, Post-Processing Block, Health Tests Block). External interfaces shall include, at minimum: - Power Interface, employed to power the TOE, which may influence the noise components. - Output Interface, which provides the internal random numbers to the consuming application. - Any Testing Interface which allows to gather data from the TOE for evaluation...
- Evidence notes: [[EV_p037_note_6_interfaces_identification_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p037_note_6_interfaces_identification_001]]
- `part_of` -> [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]]

## Incoming edges
- [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]] -> `constrained_by`
- [[PTRNG.01]] -> `constrained_by`
- [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-DESIGN]] -> `has_note`
- [[Table_2_Functional_Design_Review_Notes|Table 2. Functional Design Review – Notes]] -> `has_note`
- [[EV_p037_note_6_interfaces_identification_001]] -> `references`
