---
id: evidence-test-ccn-edrng-algorithmic-drg-3-7
title: EV_p127_ccn_edrng_algorithmic_drg_3_7_001
type: evidence_chunk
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
  - CCN-EDRNG-ALGORITHMIC/DRG.3.7
---

# EV_p127_ccn_edrng_algorithmic_drg_3_7_001

## Evidence text
CCN-EDRNG-ALGORITHMIC/DRG.3.7 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE provides enhanced backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table I_IMP_DRNG 52. Note: For the analysis of enhanced backward secrecy, the tester shall not only consider the formal model, but also the TOE implementation.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.7 Enhanced Backward Secrecy. It supports [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]].

## Relations
- Parent: [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]]

## Incoming edges
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.7|CCN-EDRNG-ALGORITHMIC/DRG.3.7]] -> `evidenced_by`
- [[6.4.1.3.7_Enhanced_Backward_Secrecy|6.4.1.3.7 Enhanced Backward Secrecy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
