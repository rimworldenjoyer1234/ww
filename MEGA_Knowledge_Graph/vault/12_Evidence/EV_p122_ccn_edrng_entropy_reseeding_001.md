---
id: evidence-test-ccn-edrng-entropy-reseeding
title: EV_p122_ccn_edrng_entropy_reseeding_001
type: evidence_chunk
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
  - CCN-EDRNG-ENTROPY/Reseeding
---

# EV_p122_ccn_edrng_entropy_reseeding_001

## Evidence text
CCN-EDRNG-ENTROPY/Reseeding Inputs

Review I_VQ_DRNG (or I_90A) to verify that: - The resulting effective internal state contains at least I_VQ_DRNG 240 bits of min-entropy after seeding. I_90A - The TOE complies with the specific note listed in Table 46.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.2 ENTROPY ACQUISITION EVALUATION, 6.4.1.2.3 Reseeding Procedure. It supports [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]].

## Relations
- Parent: [[6.4.1.2.3_Reseeding_Procedure|6.4.1.2.3 Reseeding Procedure]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]]

## Incoming edges
- [[CCN-EDRNG-ENTROPY_Reseeding|CCN-EDRNG-ENTROPY/Reseeding]] -> `evidenced_by`
- [[6.4.1.2.3_Reseeding_Procedure|6.4.1.2.3 Reseeding Procedure]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
