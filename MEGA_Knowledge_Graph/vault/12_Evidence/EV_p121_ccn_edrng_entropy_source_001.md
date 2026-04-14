---
id: evidence-test-ccn-edrng-entropy-source
title: EV_p121_ccn_edrng_entropy_source_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 121
page_end: 121
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 6.4.1.2.1 Entropy Source Verification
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
  - CCN-EDRNG-ENTROPY/Source
---

# EV_p121_ccn_edrng_entropy_source_001

## Evidence text
CCN-EDRNG-ENTROPY/Source Inputs

Verify, using I_VQ_DRNG (or I_90A), that the seed material used by the TOE for seeding and reseeding is obtained from a random number generator belonging to one of the allowed random number generator classes listed above, acting as I_VQ_DRNG source of randomness. I_90A Note: Of course, by definition, the random number generator employed for the seeding and reseeding of the TOE, shall have been successfully evaluated according to this methodology.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.2 ENTROPY ACQUISITION EVALUATION, 6.4.1.2.1 Entropy Source Verification. It supports [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]].

## Relations
- Parent: [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]]

## Incoming edges
- [[CCN-EDRNG-ENTROPY_Source|CCN-EDRNG-ENTROPY/Source]] -> `evidenced_by`
- [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
