---
id: test-ccn-drng-entropy-reseeding
title: CCN-DRNG-ENTROPY/Reseeding
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 106
page_end: 106
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 5.4.1.2.3 Reseeding Procedure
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

# CCN-DRNG-ENTROPY/Reseeding

## Procedural description
CCN-DRNG-ENTROPY/Reseeding Inputs

Review I_VQ_DRNG (or I_90A) to verify that: - The resulting effective internal state contains at least I_VQ_DRNG 240 bits of min-entropy after seeding. I_90A - The TOE complies with the specific notes listed in Table 34.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.3 Reseeding Procedure. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.2.3_Reseeding_Procedure|5.4.1.2.3 Reseeding Procedure]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.04]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.2.3_Reseeding_Procedure|5.4.1.2.3 Reseeding Procedure]], [[CCN-DRNG-ENTROPY]]
- Standards: None recorded.
- Evidence: [[EV_p106_ccn_drng_entropy_reseeding_001]]

## Evidence
- Pages 106 to 106: CCN-DRNG-ENTROPY/Reseeding Inputs Review I_VQ_DRNG (or I_90A) to verify that: - The resulting effective internal state contains at least I_VQ_DRNG 240 bits of min-entropy after seeding. I_90A - The TOE complies with the specific notes listed in Table 34.
- Evidence notes: [[EV_p106_ccn_drng_entropy_reseeding_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_73_Reseeding_Evidence|Note 73 [Reseeding Evidence]]]
- `evidenced_by` -> [[EV_p106_ccn_drng_entropy_reseeding_001]]
- `part_of` -> [[5.4.1.2.3_Reseeding_Procedure|5.4.1.2.3 Reseeding Procedure]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.04]]

## Incoming edges
- [[5.4.1.2.3_Reseeding_Procedure|5.4.1.2.3 Reseeding Procedure]] -> `has_test`
- [[CCN-DRNG-ENTROPY]] -> `has_test`
- [[EV_p106_ccn_drng_entropy_reseeding_001]] -> `references`
- [[Table_34_Reseeding_Procedure_Notes|Table 34. Reseeding Procedure – Notes]] -> `summarizes`
- [[DRNG.04]] -> `validated_by`
