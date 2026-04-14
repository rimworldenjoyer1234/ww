---
id: evidence-test-ccn-edrng-algorithmic-drg-3-8
title: EV_p128_ccn_edrng_algorithmic_drg_3_8_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 128
page_end: 128
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.8 Additional Input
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
  - CCN-EDRNG-ALGORITHMIC/DRG.3.8
---

# EV_p128_ccn_edrng_algorithmic_drg_3_8_001

## Evidence text
CCN-EDRNG-ALGORITHMIC/DRG.3.8 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE accepts additional input that does not weaken I_VQ_DRNG the strength of the EDRNG even if an attacker is able I_IMP_DRNG to control the additional input. - The TOE complies with the specific note listed in Table 53.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.8 Additional Input. It supports [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]].

## Relations
- Parent: [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]]

## Incoming edges
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]] -> `evidenced_by`
- [[6.4.1.3.8_Additional_Input|6.4.1.3.8 Additional Input]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
