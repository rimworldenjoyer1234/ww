---
id: evidence-sp90a-section-10-2-drbg-mechanism-based-on-block-ciphers
title: EV_90A_p057_10_2_drbg_mechanism_based_on_block_ciphers_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 57
page_end: 60
section_refs:
  - 10.2 DRBG Mechanism Based on Block Ciphers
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
  - 10.2 DRBG Mechanism Based on Block Ciphers
---

# EV_90A_p057_10_2_drbg_mechanism_based_on_block_ciphers_001

## Evidence text
10.2 DRBG Mechanism Based on Block Ciphers

A block cipher DRBG is based on a block cipher algorithm. The block cipher DRBG mechanism specified in this Recommendation has been designed to use any approved block cipher algorithm and may be used by consuming applications requiring various security strengths, providing that the appropriate block cipher algorithm and key length are used, and sufficient entropy is obtained for the seed. The maximum security strength that can be supported by the DRBG depends on the block cipher and key size used; the security strengths that can be supported by the block ciphers and key sizes are provided in [SP 800-57]. 10.2.1 CTR_DRBG

CTR_DRBG uses an approved block cipher algorithm in the counter mode as specified in [SP 800-38A], but allows the counter field to be a subset of the input block, as specified in [SP 800- 38D]. Note that for TDEA, the input and output block lengths are 64 bits, and for AES, the lengths are 128 bits. The same block cipher algorithm and key length shall be used for all block cipher operations of this Figure 11: CTR_DRBG Update Function DRBG. The block cipher algorithm and key length shall meet or exceed the security requirements of the consuming application. CTR_DRBG is specified using an internal function (CTR_DRBG_Update). Figure 11 depicts the CTR_DRBG_Update function. This function is called by the instantiate, generate and reseed algorithms to adjust the internal state when new entropy or additional input is provided, as well as to update the internal state after pseudorandom bits are generated. Figure 12 depicts the CTR_DRBG in three stages. The operations in the top portion of the figure are only performed if the additional input is not null. Table 3 specifies the values that shall be used for the function envelopes and CTR_DRBG mechanism. Table 3: Definitions for the CTR_DRBG

3 Key TDEA AES- AES- AES- 128 192 256 Supported security strengths See [SP 800-57] highest_supported_security_strength See [S

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.2 DRBG Mechanism Based on Block Ciphers. It supports [[10.2_DRBG_Mechanism_Based_on_Block_Ciphers|10.2 DRBG Mechanism Based on Block Ciphers]].

## Relations
- Parent: [[10.2_DRBG_Mechanism_Based_on_Block_Ciphers|10.2 DRBG Mechanism Based on Block Ciphers]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.2_DRBG_Mechanism_Based_on_Block_Ciphers|10.2 DRBG Mechanism Based on Block Ciphers]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.2_DRBG_Mechanism_Based_on_Block_Ciphers|10.2 DRBG Mechanism Based on Block Ciphers]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.2_DRBG_Mechanism_Based_on_Block_Ciphers|10.2 DRBG Mechanism Based on Block Ciphers]]

## Incoming edges
- [[10.2_DRBG_Mechanism_Based_on_Block_Ciphers|10.2 DRBG Mechanism Based on Block Ciphers]] -> `evidenced_by`
- [[10.2_DRBG_Mechanism_Based_on_Block_Ciphers|10.2 DRBG Mechanism Based on Block Ciphers]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
