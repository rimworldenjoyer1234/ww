---
id: task-ccn-drng-entropy
title: CCN-DRNG-ENTROPY
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 100
page_end: 100
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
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
owner_class: CCN-DRNG
extraction_confidence: high
---

# CCN-DRNG-ENTROPY

## Task description
CCN-DRNG CCN-DRNG-ENTROPY EVALUATION TASK

The tester shall review I_VQ_DRNG (or I_90A), to verify that the TOE obtains its seed material from a valid entropy source. The tester shall also verify that the seeding and, if implemented, the reseeding procedures are sufficient to ensure that the resulting internal state contains at least 240 bits of min-entropy.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[CCN-DRNG]]
- Children: [[Note_71_DRG.3.4|Note 71 [DRG.3.4]]], [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]], [[Note_73_Reseeding_Evidence|Note 73 [Reseeding Evidence]]], [[DRNG.02]], [[DRNG.03]], [[DRNG.04]], [[CCN-DRNG-ENTROPY_Reseeding|CCN-DRNG-ENTROPY/Reseeding]], [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]], [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[CCN-DRNG]]
- Tests: [[CCN-DRNG-ENTROPY_Reseeding|CCN-DRNG-ENTROPY/Reseeding]], [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]], [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]]
- Standards: None recorded.
- Evidence: [[EV_p100_ccn_drng_entropy_001]]

## Evidence
- Pages 100 to 100: CCN-DRNG CCN-DRNG-ENTROPY EVALUATION TASK The tester shall review I_VQ_DRNG (or I_90A), to verify that the TOE obtains its seed material from a valid entropy source. The tester shall also verify that the seeding and, if implemented, the reseeding procedures are sufficient to ensure that the resulting internal state contains at least 240 bits of min-entropy.
- Evidence notes: [[EV_p100_ccn_drng_entropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p100_ccn_drng_entropy_001]]
- `has_note` -> [[Note_71_DRG.3.4|Note 71 [DRG.3.4]]]
- `has_note` -> [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]]
- `has_note` -> [[Note_73_Reseeding_Evidence|Note 73 [Reseeding Evidence]]]
- `has_requirement` -> [[DRNG.02]]
- `has_requirement` -> [[DRNG.03]]
- `has_requirement` -> [[DRNG.04]]
- `has_test` -> [[CCN-DRNG-ENTROPY_Reseeding|CCN-DRNG-ENTROPY/Reseeding]]
- `has_test` -> [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]]
- `has_test` -> [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]]
- `part_of` -> [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]]

## Incoming edges
- [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-DRNG]] -> `has_task`
- [[DRNG.02]] -> `part_of`
- [[DRNG.03]] -> `part_of`
- [[DRNG.04]] -> `part_of`
- [[EV_p100_ccn_drng_entropy_001]] -> `references`
- [[Table_59_Summary_of_CCN-DRNG_Evaluation_Tasks|Table 59. Summary of CCN-DRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
