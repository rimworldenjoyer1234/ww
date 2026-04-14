---
id: test-ccn-ptrng-design-blockdesign
title: CCN-PTRNG-DESIGN/BlockDesign
type: evaluation_test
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

# CCN-PTRNG-DESIGN/BlockDesign

## Procedural description
CCN-PTRNG-DESIGN/BlockDesign Inputs

Review I_TDS to confirm that it provides a functional description identifying all CCN-PTRNG blocks and interfaces which comply to I_TDS the specific notes listed in Table 2.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.1 PTRNG DESIGN, 2.4.1.1.1 Functional Design Review. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.01]]
- Inputs: [[I_TDS]]
- Tasks: None recorded.
- Tests: [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]], [[CCN-PTRNG-DESIGN]]
- Standards: None recorded.
- Evidence: [[EV_p037_ccn_ptrng_design_blockdesign_001]]

## Evidence
- Pages 37 to 37: CCN-PTRNG-DESIGN/BlockDesign Inputs Review I_TDS to confirm that it provides a functional description identifying all CCN-PTRNG blocks and interfaces which comply to I_TDS the specific notes listed in Table 2.
- Evidence notes: [[EV_p037_ccn_ptrng_design_blockdesign_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_01_Functional_Design_Description|Note 1 [Functional Design Description]]]
- `constrained_by` -> [[Note_02_Analog_Noise_Source|Note 2 [Analog Noise Source]]]
- `constrained_by` -> [[Note_03_Digitizer|Note 3 [Digitizer]]]
- `constrained_by` -> [[Note_04_Post-Processing_Block|Note 4 [Post-Processing Block]]]
- `constrained_by` -> [[Note_05_Health_Tests_Block|Note 5 [Health Tests Block]]]
- `constrained_by` -> [[Note_06_Interfaces_Identification|Note 6 [Interfaces Identification]]]
- `evidenced_by` -> [[EV_p037_ccn_ptrng_design_blockdesign_001]]
- `part_of` -> [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]]
- `requires_input` -> [[I_TDS]]
- `validates` -> [[PTRNG.01]]

## Incoming edges
- [[2.4.1.1.1_Functional_Design_Review|2.4.1.1.1 Functional Design Review]] -> `has_test`
- [[CCN-PTRNG-DESIGN]] -> `has_test`
- [[EV_p037_ccn_ptrng_design_blockdesign_001]] -> `references`
- [[Table_2_Functional_Design_Review_Notes|Table 2. Functional Design Review – Notes]] -> `summarizes`
- [[PTRNG.01]] -> `validated_by`
