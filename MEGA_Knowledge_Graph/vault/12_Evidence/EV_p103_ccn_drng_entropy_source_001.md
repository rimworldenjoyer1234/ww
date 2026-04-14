---
id: evidence-test-ccn-drng-entropy-source
title: EV_p103_ccn_drng_entropy_source_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 103
page_end: 103
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.2 ENTROPY ACQUISITION EVALUATION
  - 5.4.1.2.1 Entropy Source Verification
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
  - CCN-DRNG-ENTROPY/Source
---

# EV_p103_ccn_drng_entropy_source_001

## Evidence text
CCN-DRNG-ENTROPY/Source Inputs

Verify, using I_VQ_DRNG (or I_90A), that the seed material used by the TOE for seeding and reseeding is obtained from a random number generator belonging to one of the allowed random number generator classes listed above, acting as I_VQ_DRNG source of randomness. I_90A Note: Of course, by definition, verify that the random number generator, employed for the seeding and (optional) reseeding of the TOE, has been successfully evaluated according to the present methodology.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.1 Entropy Source Verification. It supports [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]].

## Relations
- Parent: [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]]

## Incoming edges
- [[CCN-DRNG-ENTROPY_Source|CCN-DRNG-ENTROPY/Source]] -> `evidenced_by`
- [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
