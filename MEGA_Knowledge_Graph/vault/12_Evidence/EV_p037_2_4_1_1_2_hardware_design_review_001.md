---
id: evidence-section-2-4-1-1-2-hardware-design-review
title: EV_p037_2_4_1_1_2_hardware_design_review_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 37
page_end: 38
section_refs:
  - 2.4.1.1.2 Hardware Design Review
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
  - 2.4.1.1.2 Hardware Design Review
---

# EV_p037_2_4_1_1_2_hardware_design_review_001

## Evidence text
2.4.1.1.2 Hardware Design Review 188. A formal description of the design alone is not sufficient, since by nature, physical true random number generators (PTRNGs) critically depend on their specific physical implementation. Therefore, implementation-level evidence must be provided to substantiate that the described architecture is correctly and consistently instantiated. - The TOE design shall [PTRNG.02] be supported by implementation evidence (I_IMP) that: - Includes the full implementation files of the TOE architecture (e.g., HDL, netlist, layout, or equivalent). - Demonstrates that the actual instantiation of the PTRNG architecture faithfully corresponds to the functional design description provided in I_TDS. - The tester shall perform the following evaluation test:

CCN-PTRNG-DESIGN/HWDesign Inputs

Review I_IMP to verify that the actual instantiation of the PTRNG architecture faithfully corresponds to the functional design description provided in I_TDS. The tester shall identify any inconsistencies or undocumented I_IMP elements. I_TDS Note: If the tester considers that the evidence provided in I_IMP is insufficient to verify that the hardware implementation is consistent with the design description, the tester may request concrete enhanced evidence.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.1.2 Hardware Design Review. It supports [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]].

## Relations
- Parent: [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]]

## Incoming edges
- [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]] -> `evidenced_by`
- [[2.4.1.1.2_Hardware_Design_Review|2.4.1.1.2 Hardware Design Review]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
