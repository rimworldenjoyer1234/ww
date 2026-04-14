---
id: test-ccn-edrng-algorithmic-drg-4-10
title: CCN-EDRNG-ALGORITHMIC/DRG.4.10
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 129
page_end: 129
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.10 Enhanced Forward Secrecy
requirement_ids: []
task_ids:
  - CCN-EDRNG-ALGORITHMIC
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# CCN-EDRNG-ALGORITHMIC/DRG.4.10

## Procedural description
CCN-EDRNG-ALGORITHMIC/DRG.4.10 Inputs

Review I_VQ_DRNG (or I_90A) to verify that: I_VQ_DRNG - The TOE provides enhanced forward secrecy. I_90A - The TOE complies with the specific note listed in Table 54.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.10 Enhanced Forward Secrecy. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.13]], [[EDRNG.14]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p129_ccn_edrng_algorithmic_drg_4_10_001]]

## Evidence
- Pages 129 to 129: CCN-EDRNG-ALGORITHMIC/DRG.4.10 Inputs Review I_VQ_DRNG (or I_90A) to verify that: I_VQ_DRNG - The TOE provides enhanced forward secrecy. I_90A - The TOE complies with the specific note listed in Table 54.
- Evidence notes: [[EV_p129_ccn_edrng_algorithmic_drg_4_10_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_88_DRG.4.10|Note 88 [DRG.4.10]]]
- `evidenced_by` -> [[EV_p129_ccn_edrng_algorithmic_drg_4_10_001]]
- `part_of` -> [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.13]]
- `validates` -> [[EDRNG.14]]

## Incoming edges
- [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p129_ccn_edrng_algorithmic_drg_4_10_001]] -> `references`
- [[Table_54_Enhanced_Forward_Secrecy_Notes|Table 54. Enhanced Forward Secrecy – Notes]] -> `summarizes`
- [[EDRNG.13]] -> `validated_by`
- [[EDRNG.14]] -> `validated_by`
