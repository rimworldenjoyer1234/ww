---
id: test-ccn-drng-entropy-source
title: CCN-DRNG-ENTROPY/Source
type: evaluation_test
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

# CCN-DRNG-ENTROPY/Source

## Procedural description
CCN-DRNG-ENTROPY/Source Inputs

Verify, using I_VQ_DRNG (or I_90A), that the seed material used by the TOE for seeding and reseeding is obtained from a random number generator belonging to one of the allowed random number generator classes listed above, acting as I_VQ_DRNG source of randomness. I_90A Note: Of course, by definition, verify that the random number generator, employed for the seeding and (optional) reseeding of the TOE, has been successfully evaluated according to the present methodology.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.2 ENTROPY ACQUISITION EVALUATION, 5.4.1.2.1 Entropy Source Verification. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.02]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]], [[CCN-DRNG-ENTROPY]]
- Standards: None recorded.
- Evidence: [[EV_p103_ccn_drng_entropy_source_001]]

## Evidence
- Pages 103 to 103: CCN-DRNG-ENTROPY/Source Inputs Verify, using I_VQ_DRNG (or I_90A), that the seed material used by the TOE for seeding and reseeding is obtained from a random number generator belonging to one of the allowed random number generator classes listed above, acting as I_VQ_DRNG source of randomness. I_90A Note: Of course, by definition, verify that the random number generator, employed for the seeding and (optional) reseeding of the TOE, has been successfully evaluated according to the present methodology.
- Evidence notes: [[EV_p103_ccn_drng_entropy_source_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p103_ccn_drng_entropy_source_001]]
- `part_of` -> [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.02]]

## Incoming edges
- [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]] -> `has_test`
- [[CCN-DRNG-ENTROPY]] -> `has_test`
- [[EV_p103_ccn_drng_entropy_source_001]] -> `references`
- [[DRNG.02]] -> `validated_by`
