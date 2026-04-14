---
id: evidence-section-5-4-1-3-algorithmic-security-properties
title: EV_p106_5_4_1_3_algorithmic_security_properties_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 106
page_end: 115
section_refs:
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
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
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
---

# EV_p106_5_4_1_3_algorithmic_security_properties_001

## Evidence text
5.4.1.3 ALGORITHMIC SECURITY PROPERTIES

293. This topic defines the cryptographic evaluation tests required to fulfill the CCN- DRNG-ALGORITHMIC evaluation task. 294. Any DRNG belonging to the CCN-DRNG functionality class must fulfill a set of algorithmic security requirements related to forward secrecy, backward secrecy and enhanced backward secrecy in the presence of different adversarial models. These properties, which aim to lessen the impact of a compromise of the internal state, shall be properly demonstrated relying on a formal mathematical description of the DRNG’s algorithmic structure and its seeding and reseeding procedures. The technical reference [FCRNG] provides a framework for this endeavor. 295. In practice, evaluating these algorithmic properties from a formal mathematical model can be challenging. However, for some DRNGs based on certain standardized schemes, some of this work has already been done and published. Specifically, [FCRNG], in section 5.3, already provides formal conformity proofs for the Hash_DRBG and HMAC_DRBG constructions defined in [SP 800-90A], which demonstrate that they meet the algorithmic requirements presented in this evaluation task. 296. As a result, when evaluating a DRNG based on Hash_DRBG or HMAC_DRBG, the mentioned conformity proof streamlines its evaluation. However, this only applies if the implementation is shown to fully comply with all requirements of [SP 800-90A]. If the DRNG scheme does not meet these conditions, the full set of algorithmic evaluation tests within this task shall be performed. 297. A paradigmatic example is CTR_DRBG, for which no pre-approved formal mathematical conformity proof exists. Moreover, its variants based on AES-128 or AES-192 are known not to meet the algorithmic requirements defined in this evaluation task.

5.4.1.3.1 Hash-Based DRBGs 298. In order to verify that the implementation of a DRNG based on the Hash_DRBG or HMAC_DRBG schemes complies with the specification defined in [SP 80

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES. It supports [[5.4.1.3_ALGORITHMIC_SECURITY_PROPERTIES|5.4.1.3 ALGORITHMIC SECURITY PROPERTIES]].

## Relations
- Parent: [[5.4.1.3_ALGORITHMIC_SECURITY_PROPERTIES|5.4.1.3 ALGORITHMIC SECURITY PROPERTIES]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1.3_ALGORITHMIC_SECURITY_PROPERTIES|5.4.1.3 ALGORITHMIC SECURITY PROPERTIES]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1.3_ALGORITHMIC_SECURITY_PROPERTIES|5.4.1.3 ALGORITHMIC SECURITY PROPERTIES]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1.3_ALGORITHMIC_SECURITY_PROPERTIES|5.4.1.3 ALGORITHMIC SECURITY PROPERTIES]]

## Incoming edges
- [[5.4.1.3_ALGORITHMIC_SECURITY_PROPERTIES|5.4.1.3 ALGORITHMIC SECURITY PROPERTIES]] -> `evidenced_by`
- [[5.4.1.3_ALGORITHMIC_SECURITY_PROPERTIES|5.4.1.3 ALGORITHMIC SECURITY PROPERTIES]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
