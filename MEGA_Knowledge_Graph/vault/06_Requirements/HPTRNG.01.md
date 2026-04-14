---
id: req-hptrng-01
title: HPTRNG.01
type: requirement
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
test_ids:
  - CCN-HPTRNG-DESIGN/CompositeDesign
note_ids:
  - Note 47
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# HPTRNG.01

## Normative text
- The TOE shall [HPTRNG.01]: - Be designed as a composite construction that integrates an inner PTRNG and a DRNG post-processing component. - Comply with the specific note listed in the table below:

Composite Design CCN Class Notes CCN-HPTRNG Note 47

Table 18. Composite Design – Notes

Note 47 [Integration Evidence]

The design and implementation evidence shall describe how the PTRNG and the DRNG components are integrated within the TOE. This shall include: - A clear identification of both components and their roles. - An indication of whether they are implemented on the same platform and technology or not (e.g., the PTRNG is HW-based, but the DRNG component can be implemented in software). - A description of the internal interface between the components and how they interact at the logical level. - Implementation (source code) evidence for the internal interface.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.1 HPTRNG DESIGN, 3.4.1.1.1 Composite Design. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]], [[CCN-HPTRNG-DESIGN]], [[CCN-HPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]], [[CCN-HPTRNG-DESIGN]], [[CCN-HPTRNG]], [[I_HPTRNG]]
- Inputs: [[I_HPTRNG]]
- Tasks: None recorded.
- Tests: [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]]
- Standards: None recorded.
- Evidence: [[EV_p070_hptrng_01_001]]

## Evidence
- Pages 70 to 70: - The TOE shall [HPTRNG.01]: - Be designed as a composite construction that integrates an inner PTRNG and a DRNG post-processing component. - Comply with the specific note listed in the table below: Composite Design CCN Class Notes CCN-HPTRNG Note 47 Table 18. Composite Design – Notes Note 47 [Integration Evidence] The design and implementation evidence shall describe how the PTRNG and the DRNG components are integrated within the TOE. This shall include: - A clear identification of both components and their roles. - An indication of whether they are implemented on the same platform and tec...
- Evidence notes: [[EV_p070_hptrng_01_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_47_Integration_Evidence|Note 47 [Integration Evidence]]]
- `evidenced_by` -> [[EV_p070_hptrng_01_001]]
- `part_of` -> [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]]
- `part_of` -> [[CCN-HPTRNG-DESIGN]]
- `requires_input` -> [[I_HPTRNG]]
- `validated_by` -> [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]]

## Incoming edges
- [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]] -> `has_requirement`
- [[CCN-HPTRNG]] -> `has_requirement`
- [[CCN-HPTRNG-DESIGN]] -> `has_requirement`
- [[EV_p070_hptrng_01_001]] -> `references`
- [[Table_18_Composite_Design_Notes|Table 18. Composite Design – Notes]] -> `summarizes`
- [[I_HPTRNG]] -> `supports`
- [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]] -> `validates`
