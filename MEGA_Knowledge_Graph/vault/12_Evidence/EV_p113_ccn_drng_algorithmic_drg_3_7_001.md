---
id: evidence-test-ccn-drng-algorithmic-drg-3-7
title: EV_p113_ccn_drng_algorithmic_drg_3_7_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 113
page_end: 113
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.7 Enhanced Backward Secrecy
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
  - CCN-DRNG-ALGORITHMIC/DRG.3.7
---

# EV_p113_ccn_drng_algorithmic_drg_3_7_001

## Evidence text
CCN-DRNG-ALGORITHMIC/DRG.3.7 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE provides enhanced backward secrecy on the granularity level of internal random numbers. I_VQ_DRNG - The TOE complies with the specific notes listed in Table I_IMP_DRNG 40. Note: For the analysis of enhanced backward secrecy, the tester shall not only consider the formal model, but also the TOE implementation.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.7 Enhanced Backward Secrecy. It supports [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]].

## Relations
- Parent: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]] -> `evidenced_by`
- [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
