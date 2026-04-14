---
id: test-ccn-edrng-entropy-source
title: CCN-EDRNG-ENTROPY/Source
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
  - 6.4.1.2.1 Entropy Source Verification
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

# CCN-EDRNG-ENTROPY/Source

## Procedural description
CCN-EDRNG-ENTROPY/Source Inputs

Verify, using I_VQ_DRNG (or I_90A), that the seed material used by the TOE for seeding and reseeding is obtained from a random number generator belonging to one of the allowed random number generator classes listed above, acting as I_VQ_DRNG source of randomness. I_90A Note: Of course, by definition, the random number generator employed for the seeding and reseeding of the TOE, shall have been successfully evaluated according to this methodology.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.2 ENTROPY ACQUISITION EVALUATION, 6.4.1.2.1 Entropy Source Verification. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.02]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]], [[CCN-EDRNG-ENTROPY]]
- Standards: None recorded.
- Evidence: [[EV_p121_ccn_edrng_entropy_source_001]]

## Evidence
- Pages 121 to 121: CCN-EDRNG-ENTROPY/Source Inputs Verify, using I_VQ_DRNG (or I_90A), that the seed material used by the TOE for seeding and reseeding is obtained from a random number generator belonging to one of the allowed random number generator classes listed above, acting as I_VQ_DRNG source of randomness. I_90A Note: Of course, by definition, the random number generator employed for the seeding and reseeding of the TOE, shall have been successfully evaluated according to this methodology.
- Evidence notes: [[EV_p121_ccn_edrng_entropy_source_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p121_ccn_edrng_entropy_source_001]]
- `part_of` -> [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.02]]

## Incoming edges
- [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]] -> `has_test`
- [[CCN-EDRNG-ENTROPY]] -> `has_test`
- [[EV_p121_ccn_edrng_entropy_source_001]] -> `references`
- [[EDRNG.02]] -> `validated_by`
