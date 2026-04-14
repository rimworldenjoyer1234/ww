---
id: task-ccn-hptrng-postprocessing
title: CCN-HPTRNG-POSTPROCESSING
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 69
page_end: 69
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_task
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# CCN-HPTRNG-POSTPROCESSING

## Task description
CCN-HPTRNG CCN-HPTRNG-POSTPROCESSING EVALUATION TASK

The tester shall perform an evaluation of the DRNG post-processing component in accordance with the present methodology to confirm that it belongs to the CCN-DRNG functionality class. Additionally, the tester shall verify that: - Intermediate random numbers are properly injected into the DRNG via seeding (at instantiation) and via reseeding and/or additional input for entropy refresh. - Compression is explicitly defined, guarantees that the DRNG does not expand its input, and is effectively implemented.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[CCN-HPTRNG]]
- Children: [[Note_49_Compression_Rate|Note 49 [Compression Rate]]], [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]], [[Note_51_Entropy_Injection_Justification|Note 51 [Entropy Injection Justification]]], [[HPTRNG.03]], [[HPTRNG.04]], [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]], [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[CCN-HPTRNG]]
- Tests: [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]], [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]]
- Standards: None recorded.
- Evidence: [[EV_p069_ccn_hptrng_postprocessing_001]]

## Evidence
- Pages 69 to 69: CCN-HPTRNG CCN-HPTRNG-POSTPROCESSING EVALUATION TASK The tester shall perform an evaluation of the DRNG post-processing component in accordance with the present methodology to confirm that it belongs to the CCN-DRNG functionality class. Additionally, the tester shall verify that: - Intermediate random numbers are properly injected into the DRNG via seeding (at instantiation) and via reseeding and/or additional input for entropy refresh. - Compression is explicitly defined, guarantees that the DRNG does not expand its input, and is effectively implemented.
- Evidence notes: [[EV_p069_ccn_hptrng_postprocessing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p069_ccn_hptrng_postprocessing_001]]
- `has_note` -> [[Note_49_Compression_Rate|Note 49 [Compression Rate]]]
- `has_note` -> [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]]
- `has_note` -> [[Note_51_Entropy_Injection_Justification|Note 51 [Entropy Injection Justification]]]
- `has_requirement` -> [[HPTRNG.03]]
- `has_requirement` -> [[HPTRNG.04]]
- `has_test` -> [[CCN-HPTRNG-POSTPROCESSING_DRNG|CCN-HPTRNG-POSTPROCESSING/DRNG]]
- `has_test` -> [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]]
- `part_of` -> [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]]

## Incoming edges
- [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-HPTRNG]] -> `has_task`
- [[HPTRNG.03]] -> `part_of`
- [[HPTRNG.04]] -> `part_of`
- [[EV_p069_ccn_hptrng_postprocessing_001]] -> `references`
- [[Table_57_Summary_of_CCN-HPTRNG_Evaluation_Tasks|Table 57. Summary of CCN-HPTRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
