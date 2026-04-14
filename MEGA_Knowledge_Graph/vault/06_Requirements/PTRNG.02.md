---
id: req-ptrng-02
title: PTRNG.02
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 37
page_end: 38
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.1 PTRNG DESIGN
  - 2.4.1.1.2 Hardware Design Review
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-DESIGN/HWDesign
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# PTRNG.02

## Normative text
- The TOE design shall [PTRNG.02] be supported by implementation evidence (I_IMP) that: - Includes the full implementation files of the TOE architecture (e.g., HDL, netlist, layout, or equivalent). - Demonstrates that the actual instantiation of the PTRNG architecture faithfully corresponds to the functional design description provided in I_TDS. - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.1 PTRNG DESIGN, 2.4.1.1.2 Hardware Design Review. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]], [[CCN-PTRNG-DESIGN]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]], [[CCN-PTRNG-DESIGN]], [[CCN-PTRNG]], [[I_IMP]]
- Inputs: [[I_IMP]], [[I_TDS]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]]
- Standards: None recorded.
- Evidence: [[EV_p037_ptrng_02_001]]

## Evidence
- Pages 37 to 38: - The TOE design shall [PTRNG.02] be supported by implementation evidence (I_IMP) that: - Includes the full implementation files of the TOE architecture (e.g., HDL, netlist, layout, or equivalent). - Demonstrates that the actual instantiation of the PTRNG architecture faithfully corresponds to the functional design description provided in I_TDS. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p037_ptrng_02_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p037_ptrng_02_001]]
- `part_of` -> [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]]
- `part_of` -> [[CCN-PTRNG-DESIGN]]
- `requires_input` -> [[I_IMP]]
- `requires_input` -> [[I_TDS]]
- `validated_by` -> [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]]

## Incoming edges
- [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-DESIGN]] -> `has_requirement`
- [[EV_p037_ptrng_02_001]] -> `references`
- [[I_IMP]] -> `supports`
- [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]] -> `validates`
