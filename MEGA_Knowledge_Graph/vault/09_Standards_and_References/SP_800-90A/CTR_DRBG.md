---
id: sp90a-mechanism-ctr-drbg
title: CTR_DRBG
type: mechanism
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
  - mechanism
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# CTR_DRBG

## Definition
10.2.1 CTR_DRBG

CTR_DRBG uses an approved block cipher algorithm in the counter mode as specified in [SP 800-38A], but allows the counter field to be a subset of the input block, as specified in [SP 800- 38D]. Note that for TDEA, the input and output block lengths are 64 bits, and for AES, the lengths are 128 bits. The same block cipher algorithm and key length shall be used for all block cipher operations of this Figure 11: CTR_DRBG Update Function DRBG. The block cipher algorithm and key length shall meet or exceed the security requirements of the consuming application. CTR_DRBG is specified using an internal function (CTR_DRBG_Update). Figure 11 depicts the CTR_DRBG_Update function. This function is called by the instantiate, generate and reseed algorithms to adjust the internal state when new entropy or additional input is provided, as well as to update the internal state after pseudorandom bits are generated. Figure 12 depicts the CTR_DRBG in three stages. The operations in the top portion of the figure are only performed if the additional input is not null. Table 3 specifies the values that shall be used for the function envelopes and CTR_DRBG mechanism. Table 3: Definitions for the CTR_DRBG

3 Key TDEA AES- AES- AES- 128 192 256 Supported security strengths See [SP 800-57] highest_supported_security_strength See [SP 800-57] Input and output block length 64 128 128 128 (blocklen) Counter field length (ctr_len) 4 ≤ ctr_len ≤ blocklen Key length (keylen) 168 128 192 256 Required minimum entropy for security_strength instantiate and reseed Seed length (seedlen = outlen + keylen) 232 256 320 384 If a derivation function is used: Minimum entropy input length security_strength (min _length) Maximum entropy input length 235 bits (max _length) Maximum personalization string 235 bits length (max_personalization_string_length) Maximum additional_input length 235 bits (max_additional_input_length) If a derivation function is not used: Minimum entropy input length seedlen (min _length = blocklen + keylen) Maximum entropy input length seedlen (max _length = blocklen + keylen) Maximum personalization string seedlen length (max_personalization_string_length) Maximum additional_input length seedlen (max_additional_input_length) max_number_of_bits_per_request min(B, 213 ) min(B, 219) (for B = (2ctr_len - 4) × blocklen) Maximum number of requests between 232 248 reseeds (reseed_interval)

Note that the claimed security strength for CTR_DRBG depends on limiting the total number of generate requests and the bits provided per generate request according to the table above. Without these limits, it becomes possible, in principle, for an attacker to observe enough outputs from CTR_DRBG to distinguish its outputs from ideal random bits. The CTR_ DRBG may be implemented to use the block cipher derivation function specified in Section 10.3.2 during instantiation and reseeding. However, the DRBG mechanism is specified to allow an implementation tradeoff with respect

## Role in Source Document
This mechanism is grounded in SP 800-90A Rev. 1 and traced to 10.2.1 CTR_DRBG.

## Relations
- Parent: [[DRBG_Mechanism|DRBG Mechanism]]
- Children: [[CTR_DRBG_Key|CTR_DRBG Key]], [[CTR_DRBG_V|CTR_DRBG V]], [[CTR_DRBG_reseed_counter|CTR_DRBG reseed_counter]]
- Related concepts: [[Block_Cipher_df]], [[CTR_DRBG_Update]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p008_ctr_drbg_001]]

## Evidence
- Pages 8 to 8: 10.2.1 CTR_DRBG CTR_DRBG uses an approved block cipher algorithm in the counter mode as specified in [SP 800-38A], but allows the counter field to be a subset of the input block, as specified in [SP 800- 38D]. Note that for TDEA, the input and output block lengths are 64 bits, and for AES, the lengths are 128 bits. The same block cipher algorithm and key length shall be used for all block cipher operations of this Figure 11: CTR_DRBG Update Function DRBG. The block cipher algorithm and key length shall meet or exceed the security requirements of the consuming application. CTR_DRBG is specif...
- Evidence notes: [[EV_90A_p008_ctr_drbg_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[10.2.1_CTR_DRBG|10.2.1 CTR_DRBG]]
- `evidenced_by` -> [[EV_90A_p008_ctr_drbg_001]]
- `has_state_component` -> [[CTR_DRBG_Key|CTR_DRBG Key]]
- `has_state_component` -> [[CTR_DRBG_V|CTR_DRBG V]]
- `has_state_component` -> [[CTR_DRBG_reseed_counter|CTR_DRBG reseed_counter]]
- `may_use` -> [[Block_Cipher_df]]
- `uses` -> [[CTR_DRBG_Update]]

## Incoming edges
- [[10.2.1_CTR_DRBG|10.2.1 CTR_DRBG]] -> `defines`
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_mechanism`
- [[EV_90A_p008_ctr_drbg_001]] -> `references`
- [[Figure_12_CTR-DRBG|Figure 12. CTR-DRBG]] -> `summarizes`
- [[Table_3_Definitions_for_the_CTR_DRBG|Table 3. Definitions for the CTR_DRBG]] -> `summarizes`
