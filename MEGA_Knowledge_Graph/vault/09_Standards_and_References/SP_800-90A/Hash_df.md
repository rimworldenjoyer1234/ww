---
id: sp90a-function-hash-df
title: Hash_df
type: function
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 48
page_end: 48
section_refs:
  - 10.3.1 Derivation Function Using a Hash Function (Hash_df)
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - function
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Hash_df

## Definition
10.3.1 Derivation Function Using a Hash Function (Hash_df)

This derivation function is used by the Hash_DRBG specified Section 10.1.1. The hash-based derivation function hashes an input string and returns the requested number of bits. Let Hash be the hash function used by the DRBG mechanism, and let outlen be its output length. The following or an equivalent process shall be used to derive the requested number of bits: Hash_df (input_string, no_of_bits_to_return): 1. input_string: The string to be hashed. 2. no_of_bits_to_return: The number of bits to be returned by Hash_df. The maximum length (max_number_of_bits) is implementation dependent, but shall be less than or equal to (255 × outlen). no_of_bits_to_return is represented as a 32-bit integer. Output: 1. status: The status returned from Hash_df. The status will indicate SUCCESS or ERROR_FLAG. 2. requested_bits: The result of performing the Hash_df. Hash_df Process: 1. temp = the Null string.  no _ of _ bits _ to _ return  2. len =   .  outlen 3. counter = 0x01. Comment: An 8-bit binary value representing the integer "1". € 4. For i = 1 to len do Comment : In step 4.1, no_of_bits_to_return is used as a 32-bit string. 4.1 temp = temp || Hash (counter || no_of_bits_to_return || input_string). 4.2 counter = counter + 1. 5. requested_bits = leftmost (temp, no_of_bits_to_return). 6. Return (SUCCESS, requested_bits).

## Role in Source Document
This function is grounded in SP 800-90A Rev. 1 and traced to 10.3.1 Derivation Function Using a Hash Function (Hash_df).

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[SP800-90B_Vetted_Conditioning_Component|Vetted Conditioning Component]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p048_hash_df_001]]

## Evidence
- Pages 48 to 48: 10.3.1 Derivation Function Using a Hash Function (Hash_df) This derivation function is used by the Hash_DRBG specified Section 10.1.1. The hash-based derivation function hashes an input string and returns the requested number of bits. Let Hash be the hash function used by the DRBG mechanism, and let outlen be its output length. The following or an equivalent process shall be used to derive the requested number of bits: Hash_df (input_string, no_of_bits_to_return): 1. input_string: The string to be hashed. 2. no_of_bits_to_return: The number of bits to be returned by Hash_df. The maximum len...
- Evidence notes: [[EV_90A_p048_hash_df_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]]
- `evidenced_by` -> [[EV_90A_p048_hash_df_001]]
- `related_to` -> [[SP800-90B_Vetted_Conditioning_Component|Vetted Conditioning Component]]

## Incoming edges
- [[10.3.1_Derivation_Function_Using_a_Hash_Function_Hash_df|10.3.1 Derivation Function Using a Hash Function (Hash_df)]] -> `defines`
- [[EV_90A_p048_hash_df_001]] -> `references`
- [[Hash_DRBG]] -> `uses`
