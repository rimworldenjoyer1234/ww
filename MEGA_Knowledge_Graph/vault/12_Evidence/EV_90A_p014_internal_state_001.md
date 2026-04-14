---
id: evidence-sp90a-state-component-internal-state
title: EV_90A_p014_internal_state_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Internal State
---

# EV_90A_p014_internal_state_001

## Evidence text
7.3 Get the new working state values; the administrative information was not affected. 7.3.1 V = internal_state (state_handle).V. 7.3.2 Key = internal_state (state_handle).Key. 7.3.3 reseed_counter = internal_state (state_handle).reseed_counter. 7.4 additional_input = Null. 7.5 reseed_required_flag = 0. Comment: Generate bits using the generate algorithm. 8. (status, pseudorandom_bits, V, Key, reseed_counter) = CTR_DRBG_Generate_algorithm (V, Key, reseed_counter, requested_number_of_bits, additional_input). 9. If (status = “Reseed required”), then 9.1 reseed_required_flag = 1. 9.2 Go to step 7. 10. Update the internal state. 10.1 internal_state (state_handle).V = V. 10.2 internal_state (state_handle).Key = Key. 10.3 internal_state (state_handle).reseed_counter = reseed_counter. 10.4 internal_state (state_handle).security_strength = security_strength. 11. Return (“Success”, pseudorandom_bits). CTR_DRBG_Generate_algorithm: Input: bitstring (V, Key), integer (reseed_counter, requested_number_of_bits) bitstring additional_input. Output: string status, bitstring (returned_bits, V, Key), integer reseed_counter. Process: 1. If (reseed_counter > 100 000), then Return (“Reseed required”, Null, V, Key, reseed_counter). 2. If (additional_input ≠ Null), then 2.1 additional_input = Block_Cipher_df (additional_input, 256). 2.2 (Key, V) = CTR_DRBG_Update (additional_input, Key, V). Else additional_input = 0256. 3. temp = Null. 4. While (len (temp) < requested_number_of_bits) do: 4.1 V = (V + 1) mod 2128. 4.2 output_block = AES_ECB_Encrypt (Key, V). 4.3 temp = temp || output_block. 5. returned_bits = leftmost (temp, requested_number_of_bits) 6. (Key, V) = CTR_DRBG_Update (additional_input, Key, V) 7. reseed_counter = reseed_counter + 1. 8. Return (“Success”, returned_bits, V, Key, reseed_counter). B.4 CTR_DRBG Example Without a Derivation Function

This example of CTR_DRBG is the same as the previous example except that a derivation function is not used (i.e., full entropy is alway

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 7.3 The Internal State. It supports [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]].

## Relations
- Parent: [[7.3_The_Internal_State|7.3 The Internal State]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]

## Incoming edges
- [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]] -> `evidenced_by`
- [[7.3_The_Internal_State|7.3 The Internal State]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
