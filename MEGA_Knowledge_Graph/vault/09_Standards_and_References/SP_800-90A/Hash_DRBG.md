---
id: sp90a-mechanism-hash-drbg
title: Hash_DRBG
type: mechanism
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 10.1.1 Hash_DRBG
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

# Hash_DRBG

## Definition
10.1.1 Hash_DRBG

Figure 8 presents the normal operation of the Hash_DRBG generate algorithm. The Hash_DRBG requires the use of a hash function during the instantiate, reseed and generate functions; the same hash function shall be used throughout a Hash_DRBG instantiation. Hash_DRBG uses the derivation function specified in Section 10.3.1 during instantiation and reseeding. The security strength of the hash function to be used shall meet or exceed the desired security strength required by the consuming application for DRBG output (see [SP 800-57]). 10.1.1.1 Hash_DRBG Internal State

The internal_state for Hash_DRBG consists of: 1. The working_state: a. A value (V) of seedlen bits that is updated during each call to the DRBG. b. A constant (C) of seedlen bits that depends on the seed. c. A counter (reseed_counter) that indicates the number of requests for pseudorandom bits since new entropy_input was obtained during instantiation or reseeding.

2. Administrative information: a. The security_strength of the DRBG instantiation. b. A prediction_resistance_flag that indicates whether or not a prediction resistance capability is available for the DRBG instantiation. The values of V and C are the critical values of the internal state upon which the security of this DRBG mechanism depends (i.e., V and C are the “secret values” of the internal state). 10.1.1.2 Instantiation of Hash_DRBG Figure 8: Hash_DRBG

Notes for the instantiate function specified in Section 9.1: The instantiation of Hash_DRBG requires a call to the Instantiate_function specified in Section 9.1. Process step 9 of that function calls the instantiate algorithm in this section. The values of highest_supported_security_strength and min_length are provided in Table 2 of Section 10.1. The contents of the internal state are provided in Section 10.1.1.1. The instantiate algorithm: Let Hash_df be the hash derivation function specified in Section 10.3.1 using the selected hash function. The output block length (outlen), seed length (seedlen) and appropriate security_strengths for the implemented hash function are provided in Table 2 of Section 10.1. The following process or its equivalent shall be used as the instantiate algorithm for this DRBG mechanism (see step 9 of the instantiate process in Section 9.1). Hash_DRBG_Instantiate_algorithm (entropy_input, nonce, personalization_string, security_strength): 1. entropy_input: The string of bits obtained from the randomness source. 2. nonce: A string of bits as specified in Section 8.6.7. 3. personalization_string: The personalization string received from the consuming application. Note that the length of the personalization_string may be zero. 4. security_strength: The security strength for the instantiation. This parameter is optional for Hash_DRBG, since it is not used. Output: 1. initial_working_state: The initial values for V, C, and reseed_counter (see Section 10.1.1.1). Hash_DRBG Instantiate Process: 1. seed_material = entropy_input || nonc

## Role in Source Document
This mechanism is grounded in SP 800-90A Rev. 1 and traced to 10.1.1 Hash_DRBG.

## Relations
- Parent: [[DRBG_Mechanism|DRBG Mechanism]]
- Children: [[Hash_DRBG_C|Hash_DRBG C]], [[Hash_DRBG_V|Hash_DRBG V]], [[Hash_DRBG_reseed_counter|Hash_DRBG reseed_counter]]
- Related concepts: [[Hash_df]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p008_hash_drbg_001]]

## Evidence
- Pages 8 to 8: 10.1.1 Hash_DRBG Figure 8 presents the normal operation of the Hash_DRBG generate algorithm. The Hash_DRBG requires the use of a hash function during the instantiate, reseed and generate functions; the same hash function shall be used throughout a Hash_DRBG instantiation. Hash_DRBG uses the derivation function specified in Section 10.3.1 during instantiation and reseeding. The security strength of the hash function to be used shall meet or exceed the desired security strength required by the consuming application for DRBG output (see [SP 800-57]). 10.1.1.1 Hash_DRBG Internal State The inter...
- Evidence notes: [[EV_90A_p008_hash_drbg_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[10.1.1_Hash_DRBG|10.1.1 Hash_DRBG]]
- `evidenced_by` -> [[EV_90A_p008_hash_drbg_001]]
- `has_state_component` -> [[Hash_DRBG_C|Hash_DRBG C]]
- `has_state_component` -> [[Hash_DRBG_V|Hash_DRBG V]]
- `has_state_component` -> [[Hash_DRBG_reseed_counter|Hash_DRBG reseed_counter]]
- `uses` -> [[Hash_df]]

## Incoming edges
- [[10.1.1_Hash_DRBG|10.1.1 Hash_DRBG]] -> `defines`
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_mechanism`
- [[EV_90A_p008_hash_drbg_001]] -> `references`
- [[Figure_8_Hash_DRBG|Figure 8. Hash_DRBG]] -> `summarizes`
- [[Table_2_Definitions_for_Hash-Based_DRBG_Mechanisms|Table 2. Definitions for Hash-Based DRBG Mechanisms]] -> `summarizes`
