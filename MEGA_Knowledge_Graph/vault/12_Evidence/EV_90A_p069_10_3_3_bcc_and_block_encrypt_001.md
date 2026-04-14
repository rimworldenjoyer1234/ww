---
id: evidence-sp90a-section-10-3-3-bcc-and-block-encrypt
title: EV_90A_p069_10_3_3_bcc_and_block_encrypt_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 69
page_end: 71
section_refs:
  - 10.3.3 BCC and Block_Encrypt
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
  - 10.3.3 BCC and Block_Encrypt
---

# EV_90A_p069_10_3_3_bcc_and_block_encrypt_001

## Evidence text
10.3.3 BCC and Block_Encrypt

Block_Encrypt is used for convenience in the specification of the BCC function. This function is not specifically defined in this Recommendation, but has the following meaning: Block_Encrypt: A basic encryption operation that uses the selected block cipher algorithm. The function call is: output_block = Block_Encrypt (Key, input_block) For TDEA, the basic encryption operation is called the forward cipher operation (see [SP 800-67]); for AES, the basic encryption operation is called the cipher operation (see [FIPS 197]). The basic encryption operation is equivalent to an encryption operation on a single block of data using the ECB mode. For the BCC function, let outlen be the length of the output block of the block cipher algorithm to be used. The following or an equivalent process shall be used to derive the requested number of bits. BCC (Key, data): 1. Key: The key to be used for the block cipher operation. 2. data: The data to be operated upon. Note that the length of data must be a multiple of outlen. This is guaranteed by Block_Cipher_df process steps 4 and 8.1 in Section 10.3.2. Output: 1. output_block: The result to be returned from the BCC operation. BCC Process: 1. chaining_value = 0outlen. Comment: Set the first chaining value to outlen zeros. 2. n = len (data)/outlen. 3. Starting with the leftmost bits of data, split data into n blocks of outlen bits each, forming block1 to blockn. 4. For i = 1 to n do 4.1 input_block = chaining_value ⊕ blocki. 4.2 chaining_value = Block_Encrypt (Key, input_block). 5. output_block = chaining_value. 6. Return (output_block). 11 Assurance A user of a DRBG employed for cryptographic purposes requires assurance that the generator actually produces (pseudo) random and unpredictable bits. The user needs assurance that the design of the generator, its implementation and its use to support cryptographic services are adequate to protect the user's information. In addition, the user requires assurance t

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 10.3.3 BCC and Block_Encrypt. It supports [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]].

## Relations
- Parent: [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]]

## Incoming edges
- [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]] -> `evidenced_by`
- [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
