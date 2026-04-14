---
id: req-edrng-11
title: EDRNG.11
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 127
page_end: 127
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.7 Enhanced Backward Secrecy
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/DRG.3.7
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# EDRNG.11

## Normative text
- The TOE shall [EDRNG.11] provide enhanced backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below: - Alternatively, provide enhanced backward secrecy on the granularity level of requests, provided that the requests meet the condition of conceptual atomicity.

Enhanced Backward Secrecy CCN Class Notes Note 81 Note 83 CCN-EDRNG Note 84 Note 85 Note 86

Table 52. Enhanced Backward Secrecy – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.7 Enhanced Backward Secrecy. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]]
- Standards: None recorded.
- Evidence: [[EV_p127_edrng_11_001]]

## Evidence
- Pages 127 to 127: - The TOE shall [EDRNG.11] provide enhanced backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below: - Alternatively, provide enhanced backward secrecy on the granularity level of requests, provided that the requests meet the condition of conceptual atomicity. Enhanced Backward Secrecy CCN Class Notes Note 81 Note 83 CCN-EDRNG Note 84 Note 85 Note 86 Table 52. Enhanced Backward Secrecy – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p127_edrng_11_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p127_edrng_11_001]]
- `part_of` -> [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]]

## Incoming edges
- [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p127_edrng_11_001]] -> `references`
- [[Table_52_Enhanced_Backward_Secrecy_Notes|Table 52. Enhanced Backward Secrecy – Notes]] -> `summarizes`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]] -> `validates`
