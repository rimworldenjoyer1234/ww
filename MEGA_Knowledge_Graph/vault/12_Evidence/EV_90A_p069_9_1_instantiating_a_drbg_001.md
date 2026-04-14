---
id: evidence-sp90a-section-9-1-instantiating-a-drbg
title: EV_90A_p069_9_1_instantiating_a_drbg_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 69
page_end: 71
section_refs:
  - 9.1 Instantiating a DRBG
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
  - 9.1 Instantiating a DRBG
---

# EV_90A_p069_9_1_instantiating_a_drbg_001

## Evidence text
9.1 IV = i || 0outlen - len (i). Comment: The 32-bit integer representation of i is padded with zeros to outlen bits. 9.2 temp = temp || BCC (K, (IV || S)). 9.3 i = i + 1. Comment: Compute the requested number of bits. 10. K = leftmost (temp, keylen). 11. X = select (temp, keylen+1, keylen+outlen). 12. temp = the Null string. 13. While len (temp) < number_of_bits_to_return, do 13.1 X = Block_Encrypt (K, X). 13.2 temp = temp || X. 14. requested_bits = leftmost (temp, number_of_bits_to_return). 15. Return (SUCCESS, requested_bits). 10.3.3 BCC and Block_Encrypt

Block_Encrypt is used for convenience in the specification of the BCC function. This function is not specifically defined in this Recommendation, but has the following meaning: Block_Encrypt: A basic encryption operation that uses the selected block cipher algorithm. The function call is: output_block = Block_Encrypt (Key, input_block) For TDEA, the basic encryption operation is called the forward cipher operation (see [SP 800-67]); for AES, the basic encryption operation is called the cipher operation (see [FIPS 197]). The basic encryption operation is equivalent to an encryption operation on a single block of data using the ECB mode. For the BCC function, let outlen be the length of the output block of the block cipher algorithm to be used. The following or an equivalent process shall be used to derive the requested number of bits. BCC (Key, data): 1. Key: The key to be used for the block cipher operation. 2. data: The data to be operated upon. Note that the length of data must be a multiple of outlen. This is guaranteed by Block_Cipher_df process steps 4 and 8.1 in Section 10.3.2. Output: 1. output_block: The result to be returned from the BCC operation. BCC Process: 1. chaining_value = 0outlen. Comment: Set the first chaining value to outlen zeros. 2. n = len (data)/outlen. 3. Starting with the leftmost bits of data, split data into n blocks of outlen bits each, forming block1 to blockn. 4. For i = 1 to n d

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 9.1 Instantiating a DRBG. It supports [[9.1_Instantiating_a_DRBG|9.1 Instantiating a DRBG]].

## Relations
- Parent: [[9.1_Instantiating_a_DRBG|9.1 Instantiating a DRBG]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[9.1_Instantiating_a_DRBG|9.1 Instantiating a DRBG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[9.1_Instantiating_a_DRBG|9.1 Instantiating a DRBG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[9.1_Instantiating_a_DRBG|9.1 Instantiating a DRBG]]

## Incoming edges
- [[9.1_Instantiating_a_DRBG|9.1 Instantiating a DRBG]] -> `evidenced_by`
- [[9.1_Instantiating_a_DRBG|9.1 Instantiating a DRBG]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
