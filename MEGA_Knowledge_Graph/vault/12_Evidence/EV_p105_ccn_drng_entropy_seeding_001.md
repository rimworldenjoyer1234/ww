---
id: evidence-test-ccn-drng-entropy-seeding
title: EV_p105_ccn_drng_entropy_seeding_001
type: evidence_chunk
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
  - CCN-DRNG-ENTROPY/Seeding
---

# EV_p105_ccn_drng_entropy_seeding_001

## Evidence text
CCN-DRNG-ENTROPY/Seeding Inputs

Review I_VQ_DRNG (or I_90A) to verify that: - The resulting effective internal state contains at least I_VQ_DRNG 240 bits of min-entropy after seeding. I_90A - The TOE complies with the specific notes listed in Table 33.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.2 Seeding Procedure. It supports [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]].

## Relations
- Parent: [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]]

## Incoming edges
- [[CCN-DRNG-ENTROPY_Seeding|CCN-DRNG-ENTROPY/Seeding]] -> `evidenced_by`
- [[5.4.1.2.2_Seeding_Procedure|5.4.1.2.2 Seeding Procedure]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
