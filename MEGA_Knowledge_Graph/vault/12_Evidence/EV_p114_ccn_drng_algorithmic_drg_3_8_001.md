---
id: evidence-test-ccn-drng-algorithmic-drg-3-8
title: EV_p114_ccn_drng_algorithmic_drg_3_8_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 114
page_end: 114
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.8 Additional Input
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
  - CCN-DRNG-ALGORITHMIC/DRG.3.8
---

# EV_p114_ccn_drng_algorithmic_drg_3_8_001

## Evidence text
CCN-DRNG-ALGORITHMIC/DRG.3.8 Inputs

Review I_VQ_DRNG and perform a source code review (using I_IMP_DRNG) to verify that: - The TOE accepts additional input that does not weaken I_VQ_DRNG the strength of the DRNG even if an attacker is able to I_IMP_DRNG control the additional input. - The TOE complies with the specific note listed in Table 41.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.8 Additional Input. It supports [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]].

## Relations
- Parent: [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]]

## Incoming edges
- [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]] -> `evidenced_by`
- [[5.4.1.3.8_Additional_Input|5.4.1.3.8 Additional Input]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
