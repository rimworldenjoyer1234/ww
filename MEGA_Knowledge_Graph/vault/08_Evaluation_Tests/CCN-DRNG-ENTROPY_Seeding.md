---
id: test-ccn-drng-entropy-seeding
title: CCN-DRNG-ENTROPY/Seeding
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 105
page_end: 105
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 5.4.1.2.2 Seeding Procedure
requirement_ids: []
task_ids:
  - CCN-DRNG-ENTROPY
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# CCN-DRNG-ENTROPY/Seeding

## Procedural description
CCN-DRNG-ENTROPY/Seeding Inputs

Review I_VQ_DRNG (or I_90A) to verify that: - The resulting effective internal state contains at least I_VQ_DRNG 240 bits of min-entropy after seeding. I_90A - The TOE complies with the specific notes listed in Table 33.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.2 Seeding Procedure. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.03]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]], [[CCN-DRNG-ENTROPY]]
- Standards: None recorded.
- Evidence: [[EV_p105_ccn_drng_entropy_seeding_001]]

## Evidence
- Pages 105 to 105: CCN-DRNG-ENTROPY/Seeding Inputs Review I_VQ_DRNG (or I_90A) to verify that: - The resulting effective internal state contains at least I_VQ_DRNG 240 bits of min-entropy after seeding. I_90A - The TOE complies with the specific notes listed in Table 33.
- Evidence notes: [[EV_p105_ccn_drng_entropy_seeding_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_71_DRG.3.4|Note 71 [DRG.3.4]]]
- `constrained_by` -> [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]]
- `evidenced_by` -> [[EV_p105_ccn_drng_entropy_seeding_001]]
- `part_of` -> [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.03]]

## Incoming edges
- [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]] -> `has_test`
- [[CCN-DRNG-ENTROPY]] -> `has_test`
- [[EV_p105_ccn_drng_entropy_seeding_001]] -> `references`
- [[Table_33_Seeding_Procedure_Notes|Table 33. Seeding Procedure – Notes]] -> `summarizes`
- [[DRNG.03]] -> `validated_by`
