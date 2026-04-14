---
id: evidence-sp90a-mechanism-ctr-drbg
title: EV_90A_p008_ctr_drbg_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 10.2.1 CTR_DRBG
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
  - CTR_DRBG
---

# EV_90A_p008_ctr_drbg_001

## Evidence text
10.2.1 CTR_DRBG

CTR_DRBG uses an approved block cipher algorithm in the counter mode as specified in [SP 800-38A], but allows the counter field to be a subset of the input block, as specified in [SP 800- 38D]. Note that for TDEA, the input and output block lengths are 64 bits, and for AES, the lengths are 128 bits. The same block cipher algorithm and key length shall be used for all block cipher operations of this Figure 11: CTR_DRBG Update Function DRBG. The block cipher algorithm and key length shall meet or exceed the security requirements of the consuming application. CTR_DRBG is specified using an internal function (CTR_DRBG_Update). Figure 11 depicts the CTR_DRBG_Update function. This function is called by the instantiate, generate and reseed algorithms to adjust the internal state when new entropy or additional input is provided, as well as to update the internal state after pseudorandom bits are generated. Figure 12 depicts the CTR_DRBG in three stages. The operations in the top portion of the figure are only performed if the additional input is not null. Table 3 specifies the values that shall be used for the function envelopes and CTR_DRBG mechanism. Table 3: Definitions for the CTR_DRBG

3 Key TDEA AES- AES- AES- 128 192 256 Supported security strengths See [SP 800-57] highest_supported_security_strength See [SP 800-57] Input and output block length 64 128 128 128 (blocklen) Counter field length (ctr_len) 4 ≤ ctr_len ≤ blocklen Key length (keylen) 168 128 192 256 Required minimum entropy for security_strength instantiate and reseed Seed length (seedlen = outlen + keylen) 232 256 320 384 If a derivation function is used: Minimum entropy input length security_strength (min _length) Maximum entropy input length 235 bits (max _length) Maximum personalization string 235 bits length (max_personalization_string_length) Maximum additional_input length 235 bits (max_additional_input_length) If a derivation function is not used: Minimum entropy input length seedle

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.2.1 CTR_DRBG. It supports [[CTR_DRBG]].

## Relations
- Parent: [[10.2.1_CTR_DRBG|10.2.1 CTR_DRBG]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[CTR_DRBG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CTR_DRBG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CTR_DRBG]]

## Incoming edges
- [[CTR_DRBG]] -> `evidenced_by`
- [[10.2.1_CTR_DRBG|10.2.1 CTR_DRBG]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
