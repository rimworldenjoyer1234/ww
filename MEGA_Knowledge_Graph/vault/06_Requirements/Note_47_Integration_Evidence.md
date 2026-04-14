---
id: note-47
title: "Note 47 [Integration Evidence]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 70
page_end: 70
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.1 HPTRNG DESIGN
  - 3.4.1.1.1 Composite Design
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Integration Evidence
  - Note 47
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 47 [Integration Evidence]

## Normative note
Note 47 [Integration Evidence]

The design and implementation evidence shall describe how the PTRNG and the DRNG components are integrated within the TOE. This shall include: - A clear identification of both components and their roles. - An indication of whether they are implemented on the same platform and technology or not (e.g., the PTRNG is HW-based, but the DRNG component can be implemented in software). - A description of the internal interface between the components and how they interact at the logical level. - Implementation (source code) evidence for the internal interface.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.1 HPTRNG DESIGN, 3.4.1.1.1 Composite Design.

## Relations
- Parent: [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]], [[CCN-HPTRNG]], [[CCN-HPTRNG-DESIGN]], [[Table_18_Composite_Design_Notes|Table 18. Composite Design – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p070_note_47_integration_evidence_001]]

## Evidence
- Pages 70 to 70: Note 47 [Integration Evidence] The design and implementation evidence shall describe how the PTRNG and the DRNG components are integrated within the TOE. This shall include: - A clear identification of both components and their roles. - An indication of whether they are implemented on the same platform and technology or not (e.g., the PTRNG is HW-based, but the DRNG component can be implemented in software). - A description of the internal interface between the components and how they interact at the logical level. - Implementation (source code) evidence for the internal interface. - The te...
- Evidence notes: [[EV_p070_note_47_integration_evidence_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p070_note_47_integration_evidence_001]]
- `part_of` -> [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]]

## Incoming edges
- [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]] -> `constrained_by`
- [[HPTRNG.01]] -> `constrained_by`
- [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]] -> `has_note`
- [[CCN-HPTRNG]] -> `has_note`
- [[CCN-HPTRNG-DESIGN]] -> `has_note`
- [[Table_18_Composite_Design_Notes|Table 18. Composite Design – Notes]] -> `has_note`
- [[EV_p070_note_47_integration_evidence_001]] -> `references`
