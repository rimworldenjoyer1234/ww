---
id: evidence-section-5-4-1-2-1-entropy-source-verification
title: EV_p103_5_4_1_2_1_entropy_source_verification_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 103
page_end: 103
section_refs:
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
  - 5.4.1.2.1 Entropy Source Verification
---

# EV_p103_5_4_1_2_1_entropy_source_verification_001

## Evidence text
5.4.1.2.1 Entropy Source Verification - The TOE shall [DRNG.02] obtain the seed material (for the seeding procedure and reseeding procedure) from: - a PTRNG of class CCN-PTRNG, - a PTRNG of class CCN-HPTRNG, - an NPTRNG of class CCN-NPTRNG, - a DRNG of class CCN-EDRNG. - The tester shall perform the following evaluation test:

CCN-DRNG-ENTROPY/Source Inputs

Verify, using I_VQ_DRNG (or I_90A), that the seed material used by the TOE for seeding and reseeding is obtained from a random number generator belonging to one of the allowed random number generator classes listed above, acting as I_VQ_DRNG source of randomness. I_90A Note: Of course, by definition, verify that the random number generator, employed for the seeding and (optional) reseeding of the TOE, has been successfully evaluated according to the present methodology.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1.2.1 Entropy Source Verification. It supports [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]].

## Relations
- Parent: [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]]

## Incoming edges
- [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]] -> `evidenced_by`
- [[5.4.1.2.1_Entropy_Source_Verification|5.4.1.2.1 Entropy Source Verification]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
