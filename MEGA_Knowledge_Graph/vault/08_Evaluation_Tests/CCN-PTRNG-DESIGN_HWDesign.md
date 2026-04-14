---
id: test-ccn-ptrng-design-hwdesign
title: CCN-PTRNG-DESIGN/HWDesign
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 38
page_end: 38
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.1 PTRNG DESIGN
  - 2.4.1.1.2 Hardware Design Review
requirement_ids: []
task_ids:
  - CCN-PTRNG-DESIGN
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# CCN-PTRNG-DESIGN/HWDesign

## Procedural description
CCN-PTRNG-DESIGN/HWDesign Inputs

Review I_IMP to verify that the actual instantiation of the PTRNG architecture faithfully corresponds to the functional design description provided in I_TDS. The tester shall identify any inconsistencies or undocumented I_IMP elements. I_TDS Note: If the tester considers that the evidence provided in I_IMP is insufficient to verify that the hardware implementation is consistent with the design description, the tester may request concrete enhanced evidence.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.1 PTRNG DESIGN, 2.4.1.1.2 Hardware Design Review. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.02]]
- Inputs: [[I_IMP]], [[I_TDS]]
- Tasks: None recorded.
- Tests: [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]], [[CCN-PTRNG-DESIGN]]
- Standards: None recorded.
- Evidence: [[EV_p038_ccn_ptrng_design_hwdesign_001]]

## Evidence
- Pages 38 to 38: CCN-PTRNG-DESIGN/HWDesign Inputs Review I_IMP to verify that the actual instantiation of the PTRNG architecture faithfully corresponds to the functional design description provided in I_TDS. The tester shall identify any inconsistencies or undocumented I_IMP elements. I_TDS Note: If the tester considers that the evidence provided in I_IMP is insufficient to verify that the hardware implementation is consistent with the design description, the tester may request concrete enhanced evidence.
- Evidence notes: [[EV_p038_ccn_ptrng_design_hwdesign_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p038_ccn_ptrng_design_hwdesign_001]]
- `part_of` -> [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]]
- `requires_input` -> [[I_IMP]]
- `requires_input` -> [[I_TDS]]
- `validates` -> [[PTRNG.02]]

## Incoming edges
- [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]] -> `has_test`
- [[CCN-PTRNG-DESIGN]] -> `has_test`
- [[EV_p038_ccn_ptrng_design_hwdesign_001]] -> `references`
- [[PTRNG.02]] -> `validated_by`
