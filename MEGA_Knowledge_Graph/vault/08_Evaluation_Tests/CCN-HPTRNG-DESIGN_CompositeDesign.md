---
id: test-ccn-hptrng-design-compositedesign
title: CCN-HPTRNG-DESIGN/CompositeDesign
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 71
page_end: 71
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.1 HPTRNG DESIGN
  - 3.4.1.1.1 Composite Design
requirement_ids: []
task_ids:
  - CCN-HPTRNG-DESIGN
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# CCN-HPTRNG-DESIGN/CompositeDesign

## Procedural description
CCN-HPTRNG-DESIGN/CompositeDesign Inputs

Review I_HPTRNG in order to: - Verify that it provides a consistent and complete description and implementation evidence of the integration between the CCN-PTRNG and CCN-DRNG components that form the TOE. - Confirm that the composite structure is clearly explained I_HPTRNG in the design documentation, including the interface between both components, and that the actual implementation corresponds faithfully to this description. - Verify that the evidence complies with the specific note listed in Table 18.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.1 HPTRNG DESIGN, 3.4.1.1.1 Composite Design. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[HPTRNG.01]]
- Inputs: [[I_HPTRNG]]
- Tasks: None recorded.
- Tests: [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]], [[CCN-HPTRNG-DESIGN]]
- Standards: None recorded.
- Evidence: [[EV_p071_ccn_hptrng_design_compositedesign_001]]

## Evidence
- Pages 71 to 71: CCN-HPTRNG-DESIGN/CompositeDesign Inputs Review I_HPTRNG in order to: - Verify that it provides a consistent and complete description and implementation evidence of the integration between the CCN-PTRNG and CCN-DRNG components that form the TOE. - Confirm that the composite structure is clearly explained I_HPTRNG in the design documentation, including the interface between both components, and that the actual implementation corresponds faithfully to this description. - Verify that the evidence complies with the specific note listed in Table 18.
- Evidence notes: [[EV_p071_ccn_hptrng_design_compositedesign_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_47_Integration_Evidence|Note 47 [Integration Evidence]]]
- `evidenced_by` -> [[EV_p071_ccn_hptrng_design_compositedesign_001]]
- `part_of` -> [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]]
- `requires_input` -> [[I_HPTRNG]]
- `validates` -> [[HPTRNG.01]]

## Incoming edges
- [[3.4.1.1.1_Composite_Design|3.4.1.1.1 Composite Design]] -> `has_test`
- [[CCN-HPTRNG-DESIGN]] -> `has_test`
- [[EV_p071_ccn_hptrng_design_compositedesign_001]] -> `references`
- [[Table_18_Composite_Design_Notes|Table 18. Composite Design – Notes]] -> `summarizes`
- [[HPTRNG.01]] -> `validated_by`
