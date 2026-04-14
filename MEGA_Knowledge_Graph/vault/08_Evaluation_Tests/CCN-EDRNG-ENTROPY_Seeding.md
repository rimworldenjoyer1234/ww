---
id: test-ccn-edrng-entropy-seeding
title: CCN-EDRNG-ENTROPY/Seeding
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 121
page_end: 121
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 6.4.1.2.2 Seeding Procedure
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

# CCN-EDRNG-ENTROPY/Seeding

## Procedural description
CCN-EDRNG-ENTROPY/Seeding Inputs

I_VQ_DRNG Review I_VQ_DRNG (or I_90A) to verify that: I_90A

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.2 ENTROPY ACQUISITION EVALUATION, 6.4.1.2.2 Seeding Procedure. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.2.2_Seeding_Procedure|6.4.1.2.2 Seeding Procedure]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.03]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.2.2_Seeding_Procedure|6.4.1.2.2 Seeding Procedure]], [[CCN-EDRNG-ENTROPY]]
- Standards: None recorded.
- Evidence: [[EV_p121_ccn_edrng_entropy_seeding_001]]

## Evidence
- Pages 121 to 121: CCN-EDRNG-ENTROPY/Seeding Inputs I_VQ_DRNG Review I_VQ_DRNG (or I_90A) to verify that: I_90A
- Evidence notes: [[EV_p121_ccn_edrng_entropy_seeding_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p121_ccn_edrng_entropy_seeding_001]]
- `part_of` -> [[6.4.1.2.2_Seeding_Procedure|6.4.1.2.2 Seeding Procedure]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.03]]

## Incoming edges
- [[6.4.1.2.2_Seeding_Procedure|6.4.1.2.2 Seeding Procedure]] -> `has_test`
- [[CCN-EDRNG-ENTROPY]] -> `has_test`
- [[EV_p121_ccn_edrng_entropy_seeding_001]] -> `references`
- [[Table_45_Seeding_Procedure_Notes|Table 45. Seeding Procedure – Notes]] -> `summarizes`
- [[EDRNG.03]] -> `validated_by`
