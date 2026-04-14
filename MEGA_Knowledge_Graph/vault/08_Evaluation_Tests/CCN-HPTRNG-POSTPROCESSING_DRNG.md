---
id: test-ccn-hptrng-postprocessing-drng
title: CCN-HPTRNG-POSTPROCESSING/DRNG
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 73
page_end: 73
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.3 POST-PROCESSING EVALUATION
  - 3.4.1.3.1 DRNG Evaluation
requirement_ids: []
task_ids:
  - CCN-HPTRNG-POSTPROCESSING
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

# CCN-HPTRNG-POSTPROCESSING/DRNG

## Procedural description
CCN-HPTRNG-POSTPROCESSING/DRNG Inputs

Perform tasks CCN-DRNG-IMPLEMENTATION and CCN-DRNG- ALGORITHMIC to confirm that the DRNG post-processing I_VQ_DRNG component implemented by the TOE complies with the I_90A corresponding requirements of the CCN-DRNG functionality I_IMP_DRNG class.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.3 POST-PROCESSING EVALUATION, 3.4.1.3.1 DRNG Evaluation. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4.1.3.1_DRNG_Evaluation|3.4.1.3.1 DRNG Evaluation]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[HPTRNG.03]]
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[3.4.1.3.1_DRNG_Evaluation|3.4.1.3.1 DRNG Evaluation]], [[CCN-HPTRNG-POSTPROCESSING]]
- Standards: None recorded.
- Evidence: [[EV_p073_ccn_hptrng_postprocessing_drng_001]]

## Evidence
- Pages 73 to 73: CCN-HPTRNG-POSTPROCESSING/DRNG Inputs Perform tasks CCN-DRNG-IMPLEMENTATION and CCN-DRNG- ALGORITHMIC to confirm that the DRNG post-processing I_VQ_DRNG component implemented by the TOE complies with the I_90A corresponding requirements of the CCN-DRNG functionality I_IMP_DRNG class.
- Evidence notes: [[EV_p073_ccn_hptrng_postprocessing_drng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p073_ccn_hptrng_postprocessing_drng_001]]
- `part_of` -> [[3.4.1.3.1_DRNG_Evaluation|3.4.1.3.1 DRNG Evaluation]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[HPTRNG.03]]

## Incoming edges
- [[3.4.1.3.1_DRNG_Evaluation|3.4.1.3.1 DRNG Evaluation]] -> `has_test`
- [[CCN-HPTRNG-POSTPROCESSING]] -> `has_test`
- [[EV_p073_ccn_hptrng_postprocessing_drng_001]] -> `references`
- [[HPTRNG.03]] -> `validated_by`
