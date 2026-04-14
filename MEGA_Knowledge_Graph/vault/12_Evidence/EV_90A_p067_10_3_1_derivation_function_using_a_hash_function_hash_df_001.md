---
id: evidence-sp90a-section-10-3-1-derivation-function-using-a-hash-function-hash-df
title: EV_90A_p067_10_3_1_derivation_function_using_a_hash_function_hash_df_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 67
page_end: 68
section_refs:
  - 10.3.1 Derivation Function Using a Hash Function (Hash_df)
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
  - 10.3.1 Derivation Function Using a Hash Function (Hash_df)
---

# EV_90A_p067_10_3_1_derivation_function_using_a_hash_function_hash_df_001

## Evidence text
10.3.1 Derivation Function Using a Hash Function (Hash_df)

This derivation function is used by the Hash_DRBG specified Section 10.1.1. The hash-based derivation function hashes an input string and returns the requested number of bits. Let Hash be the hash function used by the DRBG mechanism, and let outlen be its output length. The following or an equivalent process shall be used to derive the requested number of bits: Hash_df (input_string, no_of_bits_to_return): 1. input_string: The string to be hashed. 2. no_of_bits_to_return: The number of bits to be returned by Hash_df. The maximum length (max_number_of_bits) is implementation dependent, but shall be less than or equal to (255 × outlen). no_of_bits_to_return is represented as a 32-bit integer. Output: 1. status: The status returned from Hash_df. The status will indicate SUCCESS or ERROR_FLAG. 2. requested_bits: The result of performing the Hash_df. Hash_df Process: 1. temp = the Null string.  no _ of _ bits _ to _ return  2. len =   .  outlen 3. counter = 0x01. Comment: An 8-bit binary value representing the integer "1". € 4. For i = 1 to len do Comment : In step 4.1, no_of_bits_to_return is used as a 32-bit string. 4.1 temp = temp || Hash (counter || no_of_bits_to_return || input_string). 4.2 counter = counter + 1. 5. requested_bits = leftmost (temp, no_of_bits_to_return). 6. Return (SUCCESS, requested_bits).

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.3.1 Derivation Function Using a Hash Function (Hash_df). It supports [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]].

## Relations
- Parent: [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]]

## Incoming edges
- [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]] -> `evidenced_by`
- [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
