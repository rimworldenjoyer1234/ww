---
id: test-ccn-edrng-entropy-reseeding
title: CCN-EDRNG-ENTROPY/Reseeding
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 122
page_end: 122
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 6.4.1.2.3 Reseeding Procedure
requirement_ids: []
task_ids:
  - CCN-EDRNG-ENTROPY
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# CCN-EDRNG-ENTROPY/Reseeding

## Procedural description
CCN-EDRNG-ENTROPY/Reseeding Inputs

Review I_VQ_DRNG (or I_90A) to verify that: - The resulting effective internal state contains at least I_VQ_DRNG 240 bits of min-entropy after seeding. I_90A - The TOE complies with the specific note listed in Table 46.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.2 ENTROPY ACQUISITION EVALUATION, 6.4.1.2.3 Reseeding Procedure. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.2.3_Reseeding_Procedure|6.4.1.2.3 Reseeding Procedure]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.04]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.2.3_Reseeding_Procedure|6.4.1.2.3 Reseeding Procedure]], [[CCN-EDRNG-ENTROPY]]
- Standards: None recorded.
- Evidence: [[EV_p122_ccn_edrng_entropy_reseeding_001]]

## Evidence
- Pages 122 to 122: CCN-EDRNG-ENTROPY/Reseeding Inputs Review I_VQ_DRNG (or I_90A) to verify that: - The resulting effective internal state contains at least I_VQ_DRNG 240 bits of min-entropy after seeding. I_90A - The TOE complies with the specific note listed in Table 46.
- Evidence notes: [[EV_p122_ccn_edrng_entropy_reseeding_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p122_ccn_edrng_entropy_reseeding_001]]
- `part_of` -> [[6.4.1.2.3_Reseeding_Procedure|6.4.1.2.3 Reseeding Procedure]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.04]]

## Incoming edges
- [[6.4.1.2.3_Reseeding_Procedure|6.4.1.2.3 Reseeding Procedure]] -> `has_test`
- [[CCN-EDRNG-ENTROPY]] -> `has_test`
- [[EV_p122_ccn_edrng_entropy_reseeding_001]] -> `references`
- [[Table_46_Reseeding_Procedure_Notes|Table 46. Reseeding Procedure – Notes]] -> `summarizes`
- [[EDRNG.04]] -> `validated_by`
