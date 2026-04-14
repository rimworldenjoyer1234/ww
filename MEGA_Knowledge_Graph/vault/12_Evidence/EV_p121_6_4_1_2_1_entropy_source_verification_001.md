---
id: evidence-section-6-4-1-2-1-entropy-source-verification
title: EV_p121_6_4_1_2_1_entropy_source_verification_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 121
page_end: 121
section_refs:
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
  - 6.4.1.2.1 Entropy Source Verification
---

# EV_p121_6_4_1_2_1_entropy_source_verification_001

## Evidence text
6.4.1.2.1 Entropy Source Verification - The TOE shall [EDRNG.02] obtain the seed material (for the seeding procedure and reseeding procedure) from a PTRNG that belongs either to the CCN-PTRNG class or to the CCN-HPTRNG class. - The tester shall perform the following evaluation test:

CCN-EDRNG-ENTROPY/Source Inputs

Verify, using I_VQ_DRNG (or I_90A), that the seed material used by the TOE for seeding and reseeding is obtained from a random number generator belonging to one of the allowed random number generator classes listed above, acting as I_VQ_DRNG source of randomness. I_90A Note: Of course, by definition, the random number generator employed for the seeding and reseeding of the TOE, shall have been successfully evaluated according to this methodology.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6.4.1.2.1 Entropy Source Verification. It supports [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]].

## Relations
- Parent: [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]]

## Incoming edges
- [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]] -> `evidenced_by`
- [[6.4.1.2.1_Entropy_Source_Verification|6.4.1.2.1 Entropy Source Verification]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
