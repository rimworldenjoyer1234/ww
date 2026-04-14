---
id: req-hptrng-03
title: HPTRNG.03
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 72
page_end: 72
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.3 POST-PROCESSING EVALUATION
  - 3.4.1.3.1 DRNG Evaluation
requirement_ids: []
task_ids: []
test_ids:
  - CCN-HPTRNG-POSTPROCESSING/DRNG
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# HPTRNG.03

## Normative text
- The TOE shall [HPTRNG.03] employ a DRNG that is algorithmically compliant to the CCN-DRNG functionality class acting as its post-processing component which takes the intermediate random numbers as input and outputs the internal random numbers. - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.3 POST-PROCESSING EVALUATION, 3.4.1.3.1 DRNG Evaluation. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4.1.3.1_DRNG_Evaluation|3.4.1.3.1 DRNG Evaluation]], [[CCN-HPTRNG-POSTPROCESSING]], [[CCN-HPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[3.4.1.3.1_DRNG_Evaluation|3.4.1.3.1 DRNG Evaluation]], [[CCN-HPTRNG-POSTPROCESSING]], [[CCN-HPTRNG]]
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]]
- Standards: None recorded.
- Evidence: [[EV_p072_hptrng_03_001]]

## Evidence
- Pages 72 to 72: - The TOE shall [HPTRNG.03] employ a DRNG that is algorithmically compliant to the CCN-DRNG functionality class acting as its post-processing component which takes the intermediate random numbers as input and outputs the internal random numbers. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p072_hptrng_03_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p072_hptrng_03_001]]
- `part_of` -> [[3.4.1.3.1_DRNG_Evaluation|3.4.1.3.1 DRNG Evaluation]]
- `part_of` -> [[CCN-HPTRNG-POSTPROCESSING]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]]

## Incoming edges
- [[3.4.1.3.1_DRNG_Evaluation|3.4.1.3.1 DRNG Evaluation]] -> `has_requirement`
- [[CCN-HPTRNG]] -> `has_requirement`
- [[CCN-HPTRNG-POSTPROCESSING]] -> `has_requirement`
- [[EV_p072_hptrng_03_001]] -> `references`
- [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]] -> `validates`
