---
id: sp90a-state_component-internal-state
title: Internal State
type: state_component
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 14
page_end: 14
section_refs:
  - 7.3 The Internal State
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - state_component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Internal State

## Definition
7.3 Get the new working state values; the administrative information was not affected. 7.3.1 V = internal_state (state_handle).V. 7.3.2 Key = internal_state (state_handle).Key. 7.3.3 reseed_counter = internal_state (state_handle).reseed_counter. 7.4 additional_input = Null. 7.5 reseed_required_flag = 0. Comment: Generate bits using the generate algorithm. 8. (status, pseudorandom_bits, V, Key, reseed_counter) = CTR_DRBG_Generate_algorithm (V, Key, reseed_counter, requested_number_of_bits, additional_input). 9. If (status = “Reseed required”), then 9.1 reseed_required_flag = 1. 9.2 Go to step 7. 10. Update the internal state. 10.1 internal_state (state_handle).V = V. 10.2 internal_state (state_handle).Key = Key. 10.3 internal_state (state_handle).reseed_counter = reseed_counter. 10.4 internal_state (state_handle).security_strength = security_strength. 11. Return (“Success”, pseudorandom_bits). CTR_DRBG_Generate_algorithm: Input: bitstring (V, Key), integer (reseed_counter, requested_number_of_bits) bitstring additional_input. Output: string status, bitstring (returned_bits, V, Key), integer reseed_counter. Process: 1. If (reseed_counter > 100 000), then Return (“Reseed required”, Null, V, Key, reseed_counter). 2. If (additional_input ≠ Null), then 2.1 additional_input = Block_Cipher_df (additional_input, 256). 2.2 (Key, V) = CTR_DRBG_Update (additional_input, Key, V). Else additional_input = 0256. 3. temp = Null. 4. While (len (temp) < requested_number_of_bits) do: 4.1 V = (V + 1) mod 2128. 4.2 output_block = AES_ECB_Encrypt (Key, V). 4.3 temp = temp || output_block. 5. returned_bits = leftmost (temp, requested_number_of_bits) 6. (Key, V) = CTR_DRBG_Update (additional_input, Key, V) 7. reseed_counter = reseed_counter + 1. 8. Return (“Success”, returned_bits, V, Key, reseed_counter). B.4 CTR_DRBG Example Without a Derivation Function

This example of CTR_DRBG is the same as the previous example except that a derivation function is not used (i.e., full entropy is always available). As in Appendix B.3, the CTR_DRBG uses AES-128. The reseed and prediction resistance capabilities are available. Both a personalization string and additional input are supported. A total of five internal states are available. For this implementation, the functions and algorithms are written as separate routines. AES_ECB_Encrypt is the Block_Encrypt function (specified in Section 10.3.3) that uses AES- 128 in the ECB mode. The internal state contains the values for V, Key, reseed_counter, and security_strength, where V and Key are strings, and all other values are integers. Since prediction resistance is known to be supported, there is no need for prediction_resistance_flag in the internal state. In accordance with Table 3 in Section 10.2.1, security strengths of 112 and 128 bits may be supported. The definitions are the same as those provided in Appendix B.3, except that to be compliant with Table 3, the maximum size of the personalization_string is 256 bits. In addition,

## Role in Source Document
This state component is grounded in SP 800-90A Rev. 1 and traced to 7.3 The Internal State.

## Relations
- Parent: [[DRBG_Mechanism|DRBG Mechanism]]
- Children: [[Working_State|Working State]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p014_internal_state_001]]

## Evidence
- Pages 14 to 14: 7.3 Get the new working state values; the administrative information was not affected. 7.3.1 V = internal_state (state_handle).V. 7.3.2 Key = internal_state (state_handle).Key. 7.3.3 reseed_counter = internal_state (state_handle).reseed_counter. 7.4 additional_input = Null. 7.5 reseed_required_flag = 0. Comment: Generate bits using the generate algorithm. 8. (status, pseudorandom_bits, V, Key, reseed_counter) = CTR_DRBG_Generate_algorithm (V, Key, reseed_counter, requested_number_of_bits, additional_input). 9. If (status = “Reseed required”), then 9.1 reseed_required_flag = 1. 9.2 Go to ste...
- Evidence notes: [[EV_90A_p014_internal_state_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[7.3_The_Internal_State|7.3 The Internal State]]
- `evidenced_by` -> [[EV_90A_p014_internal_state_001]]
- `has_state_component` -> [[Working_State|Working State]]

## Incoming edges
- [[7.3_The_Internal_State|7.3 The Internal State]] -> `defines`
- [[DRBG_Mechanism|DRBG Mechanism]] -> `has_state_component`
- [[CTR_DRBG_Key|CTR_DRBG Key]] -> `part_of`
- [[CTR_DRBG_V|CTR_DRBG V]] -> `part_of`
- [[CTR_DRBG_reseed_counter|CTR_DRBG reseed_counter]] -> `part_of`
- [[HMAC_DRBG_Key|HMAC_DRBG Key]] -> `part_of`
- [[HMAC_DRBG_V|HMAC_DRBG V]] -> `part_of`
- [[HMAC_DRBG_reseed_counter|HMAC_DRBG reseed_counter]] -> `part_of`
- [[Hash_DRBG_C|Hash_DRBG C]] -> `part_of`
- [[Hash_DRBG_V|Hash_DRBG V]] -> `part_of`
- [[Hash_DRBG_reseed_counter|Hash_DRBG reseed_counter]] -> `part_of`
- [[DRBG_Mechanism_Boundary|DRBG Mechanism Boundary]] -> `protects`
- [[EV_90A_p014_internal_state_001]] -> `references`
- [[Figure_3_DRBG_Mechanism_Functions_within_a_Single_Device|Figure 3. DRBG Mechanism Functions within a Single Device]] -> `summarizes`
- [[Figure_4_Distributed_DRBG_Mechanism_Functions|Figure 4. Distributed DRBG Mechanism Functions]] -> `summarizes`
- [[Figure_6_Seed_Construction_for_Reseeding|Figure 6. Seed Construction for Reseeding]] -> `summarizes`
- [[Figure_7_Sequence_of_DRBG_States|Figure 7. Sequence of DRBG States]] -> `summarizes`
