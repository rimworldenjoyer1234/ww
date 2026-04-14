---
id: sp90a-mechanism-hmac-drbg
title: HMAC_DRBG
type: mechanism
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 10.1.2 HMAC_DRBG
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

# HMAC_DRBG

## Definition
10.1.2 HMAC_DRBG

HMAC_DRBG uses multiple occurrences of an approved keyed hash function, which is based on an approved hash function. This DRBG mechanism uses the HMAC_DRBG_Update function specified in Section 10.1.2.2 and the HMAC function within the HMAC_DRBG_Update function as the derivation function during instantiation and reseeding. The same hash function shall be used throughout an HMAC_DRBG instantiation. The hash function used shall meet or exceed the security strength required by the consuming application for DRBG output (see [SP 800-57]). Figure 9 depicts the HMAC_DRBG in three stages. HMAC_DRBG is specified using an internal function (HMAC_DRBG_Update). This function is called during the HMAC_DRBG instantiate, generate and reseed algorithms to adjust the internal state when new entropy or additional input is provided, as well as to update the internal state after pseudorandom bits are generated. The operations in the top portion of the figure are only performed if the additional input is not null. Figure 10 depicts the HMAC_DRBG_Update function. 10.1.2.1 HMAC_DRBG Internal State

The internal state for HMAC_DRBG consists of: 1. The working_state: a. The value V of outlen bits, which is updated each time another outlen bits of output are produced (where outlen is specified in Table 2 of Section 10.1). b. The outlen-bit Key, which is updated at least once each time that the DRBG mechanism

generates pseudorandom bits. Figure 9: HMAC_DRBG Generate Function c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since instantiation or reseeding. 2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether or not a prediction resistance capability is required for the DRBG instantiation. The values of V and Key are the critical values of the internal state upon which the security of this DRBG mechanism depends (i.e., V and Key are the “secret values” of the internal state). 10.1.2.2 The HMAC_DRBG Update Function (Update)

The HMAC_DRBG_Update function updates the internal state of HMAC_DRBG using the provided_data. Note that for this DRBG mechanism, the HMAC_DRBG_Update function also Figure 10: HMAC_DRBG_Update Function serves as a derivation function for the instantiate and reseed functions. Let HMAC be the keyed hash function specified in [FIPS 198] using the hash function selected for the DRBG mechanism from Table 2 in Section 10.1. The following or an equivalent process shall be used as the HMAC_DRBG_Update function. HMAC_DRBG_Update (provided_data, K, V): 1. provided_data: The data to be used. 2. K: The current value of Key. 3. V: The current value of V. Output: 1. K: The new value for Key. 2. V: The new value for V.

HMAC_DRBG Update Process: 1. K = HMAC (K, V || 0x00 || provided_data). 2. V = HMAC (K, V). 3. If (provided_data = Null), then return K and V. 4. K = HMAC (K, V || 0x01 || provided_data). 5. V = HMAC (K, V). 6. R

## Role in Source Document
This mechanism is grounded in SP 800-90A Rev. 1 and traced to 10.1.2 HMAC_DRBG.

## Relations
- Parent: [[DRBG_Mechanism|DRBG Mechanism]]
- Children: [[HMAC_DRBG_Key|HMAC_DRBG Key]], [[HMAC_DRBG_V|HMAC_DRBG V]], [[HMAC_DRBG_reseed_counter|HMAC_DRBG reseed_counter]]
- Related concepts: [[HMAC_DRBG_Update]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p008_hmac_drbg_001]]

## Evidence
- Pages 8 to 8: 10.1.2 HMAC_DRBG HMAC_DRBG uses multiple occurrences of an approved keyed hash function, which is based on an approved hash function. This DRBG mechanism uses the HMAC_DRBG_Update function specified in Section 10.1.2.2 and the HMAC function within the HMAC_DRBG_Update function as the derivation function during instantiation and reseeding. The same hash function shall be used throughout an HMAC_DRBG instantiation. The hash function used shall meet or exceed the security strength required by the consuming application for DRBG output (see [SP 800-57]). Figure 9 depicts the HMAC_DRBG in three s...
- Evidence notes: [[EV_90A_p008_hmac_drbg_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[10.1.2_HMAC_DRBG|10.1.2 HMAC_DRBG]]
- `evidenced_by` -> [[EV_90A_p008_hmac_drbg_001]]
- `has_state_component` -> [[HMAC_DRBG_Key|HMAC_DRBG Key]]
- `has_state_component` -> [[HMAC_DRBG_V|HMAC_DRBG V]]
- `has_state_component` -> [[HMAC_DRBG_reseed_counter|HMAC_DRBG reseed_counter]]
- `uses` -> [[HMAC_DRBG_Update]]

## Incoming edges
- [[10.1.2_HMAC_DRBG|10.1.2 HMAC_DRBG]] -> `defines`
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_mechanism`
- [[EV_90A_p008_hmac_drbg_001]] -> `references`
- [[Figure_9_HMAC_DRBG_Generate_Function|Figure 9. HMAC_DRBG Generate Function]] -> `summarizes`
- [[Table_2_Definitions_for_Hash-Based_DRBG_Mechanisms|Table 2. Definitions for Hash-Based DRBG Mechanisms]] -> `summarizes`
