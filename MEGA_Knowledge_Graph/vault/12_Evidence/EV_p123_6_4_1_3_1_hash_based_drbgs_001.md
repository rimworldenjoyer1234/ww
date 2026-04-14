---
id: evidence-section-6-4-1-3-1-hash-based-drbgs
title: EV_p123_6_4_1_3_1_hash_based_drbgs_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 123
page_end: 124
section_refs:
  - 6.4.1.3.1 Hash-Based DRBGs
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
  - 6.4.1.3.1 Hash-Based DRBGs
---

# EV_p123_6_4_1_3_1_hash_based_drbgs_001

## Evidence text
6.4.1.3.1 Hash-Based DRBGs 324. In order to verify that the implementation of a EDRNG based on the Hash_DRBG or HMAC_DRBG schemes complies with the specification defined in [SP 800- 90A], the [CCN-MEMeC] evaluation required by the CCN-EDRNG- IMPLEMENTATION task ensures compliance with many of the relevant requirements—but not all. Therefore, the present evaluation test has been defined to assess those specific requirements of [SP 800-90A] that are not covered by the cryptographic evaluation tasks of the [CCN-MEMeC] methodology. 325. Thus, in case the TOE is based on the Hash_DRBG or HMAC_DRBG from [SP 800- 90A]: - The TOE shall [EDRNG.05] comply with all applicable requirements defined in [SP 800-90A], based on the DRBG scheme it implements (e.g., Hash_DRBG or HMAC_DRBG). - The tester shall perform the following evaluation test:

CCN-EDRNG-ALGORITHMIC/90A Inputs

Using I_90A, verify that all listed requirements are satisfied. This shall be done by reviewing that the evidence provided by the I_90A vendor in I_90A adequately supports compliance with each of the referenced [SP 800-90A] requirements. CCN-EDRNG-ALGORITHMIC/90A Inputs Note: The successful verification of this test and of CCN-DRNG- IMPLEMENTATION/MEMeC implies the successful verification of the CCN-DRNG-ALGORITHMIC/FormalModel test and the nine CCN-DRNG-ALGORITHMIC/DRG.3.X tests.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6.4.1.3.1 Hash-Based DRBGs. It supports [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]].

## Relations
- Parent: [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]]

## Incoming edges
- [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]] -> `evidenced_by`
- [[6.4.1.3.1_Hash-Based_DRBGs|6.4.1.3.1 Hash-Based DRBGs]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
