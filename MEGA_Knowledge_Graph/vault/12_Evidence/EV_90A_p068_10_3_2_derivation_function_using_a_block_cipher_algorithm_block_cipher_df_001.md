---
id: evidence-sp90a-section-10-3-2-derivation-function-using-a-block-cipher-algorithm-block-cipher-df
title: EV_90A_p068_10_3_2_derivation_function_using_a_block_cipher_algorithm_block_cipher_df_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 68
page_end: 69
section_refs:
  - 10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)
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
  - 10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)
---

# EV_90A_p068_10_3_2_derivation_function_using_a_block_cipher_algorithm_block_cipher_df_001

## Evidence text
10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)

This derivation function is used by the CTR_DRBG that is specified in Section 10.2. BCC and Block_Encrypt are discussed in Section 10.3.3. Let outlen be its output block length, which is a multiple of eight bits for the approved block cipher algorithms, and let keylen be the key length. The following or an equivalent process shall be used to derive the requested number of bits. Block_Cipher_df (input_string, no_of_bits_to_return): 1. input_string: The string to be operated on. This string shall be a multiple of eight bits. 2. no_of_bits_to_return: The number of bits to be returned by Block_Cipher_df. The maximum length (max_number_of_bits) is 512 bits for the currently approved block cipher algorithms. Output: 1. status: The status returned from Block_Cipher_df. The status will indicate SUCCESS or ERROR_FLAG. 2. requested_bits: The result of performing the Block_Cipher_df. Block_Cipher_df Process: 1. If (number_of_bits_to_return > max_number_of_bits), then return an ERROR_FLAG and a Null string. 2. L = len (input_string)/8. Comment: L is the bitstring representation of the integer resulting from len (input_string)/8. L shall be represented as a 32-bit integer. 3. N = number_of_bits_to_return/8. Comment: N is the bitstring representation of the integer resulting from number_of_bits_to_return/8. N shall be represented as a 32-bit integer. Comment: Prepend the string length and the requested length of the output to the input_string. 4. S = L || N || input_string || 0x80. Comment: Pad S with zeros, if necessary. 5. While (len (S) mod outlen) ≠ 0, do S = S || 0x00. Comment: Compute the starting value. 6. temp = the Null string. 7. i = 0. Comment: i shall be represented as a 32-bit integer, i.e., len (i) = 32. 8. K = leftmost (0x00010203...1D1E1F, keylen). 9. While len (temp) < keylen + outlen, do

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df). It supports [[10.3.2_Derivation_Function_Using_a_Block_Cipher_Algorithm_Block_Cipher_df|10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)]].

## Relations
- Parent: [[10.3.2_Derivation_Function_Using_a_Block_Cipher_Algorithm_Block_Cipher_df|10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.3.2_Derivation_Function_Using_a_Block_Cipher_Algorithm_Block_Cipher_df|10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.3.2_Derivation_Function_Using_a_Block_Cipher_Algorithm_Block_Cipher_df|10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.3.2_Derivation_Function_Using_a_Block_Cipher_Algorithm_Block_Cipher_df|10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)]]

## Incoming edges
- [[10.3.2_Derivation_Function_Using_a_Block_Cipher_Algorithm_Block_Cipher_df|10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)]] -> `evidenced_by`
- [[10.3.2_Derivation_Function_Using_a_Block_Cipher_Algorithm_Block_Cipher_df|10.3.2 Derivation Function Using a Block Cipher Algorithm (Block_Cipher_df)]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
