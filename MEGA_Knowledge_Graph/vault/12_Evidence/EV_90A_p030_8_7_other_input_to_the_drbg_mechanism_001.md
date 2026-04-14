---
id: evidence-sp90a-section-8-7-other-input-to-the-drbg-mechanism
title: EV_90A_p030_8_7_other_input_to_the_drbg_mechanism_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 30
page_end: 31
section_refs:
  - 8.7 Other Input to the DRBG Mechanism
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 8.7 Other Input to the DRBG Mechanism
---

# EV_90A_p030_8_7_other_input_to_the_drbg_mechanism_001

## Evidence text
8.7 Other Input to the DRBG Mechanism

Other input may be provided during DRBG instantiation, generation and reseeding. This input may contain entropy, but this is not required. During instantiation, a personalization string may be provided and combined with entropy input and a nonce to derive a seed (see Section 8.6.1). When pseudorandom bits are requested and when reseeding is performed, additional input may be provided (see Section 8.7.2). Depending on the method for acquiring the input, the exact value of the input may or may not be known to the user or consuming application. For example, the input could be derived directly from values entered by the user or consuming application, or the input could be derived from information introduced by the user or consuming application (e.g., from timing statistics based on key strokes), or the input could be the output of another RBG. 8.7.1 Personalization String

A personalization string is an optional (but recommended) input to the instantiate function and is used to derive the seed (see Section 8.6.1). The personalization string may be obtained from inside or outside a cryptographic module, and may be an empty string. Note that a DRBG does not rely on a personalization string to provide entropy, even though entropy could be provided in the personalization string, and knowledge of the personalization string by an adversary does not degrade the security strength of a DRBG instantiation, as long as the entropy input is unknown. When used within a cryptographic module, a personalization string is not considered to be a critical security parameter. The personalization string may contain secret information, but shall not include secret information that requires protection at a higher security strength than the DRBG being instantiated will support. For example, a personalization string to be used to instantiate a DRBG at 112 bits of security strength shall not include information requiring 128 bits of protection. A given imple

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.7 Other Input to the DRBG Mechanism. It supports [[8.7_Other_Input_to_the_DRBG_Mechanism|8.7 Other Input to the DRBG Mechanism]].

## Relations
- Parent: [[8.7_Other_Input_to_the_DRBG_Mechanism|8.7 Other Input to the DRBG Mechanism]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[8.7_Other_Input_to_the_DRBG_Mechanism|8.7 Other Input to the DRBG Mechanism]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[8.7_Other_Input_to_the_DRBG_Mechanism|8.7 Other Input to the DRBG Mechanism]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[8.7_Other_Input_to_the_DRBG_Mechanism|8.7 Other Input to the DRBG Mechanism]]

## Incoming edges
- [[8.7_Other_Input_to_the_DRBG_Mechanism|8.7 Other Input to the DRBG Mechanism]] -> `evidenced_by`
- [[8.7_Other_Input_to_the_DRBG_Mechanism|8.7 Other Input to the DRBG Mechanism]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
