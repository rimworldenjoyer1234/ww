---
id: sp90a-function-block-encrypt
title: Block_Encrypt
type: function
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 60
page_end: 60
section_refs:
  - 10.3.3 BCC and Block_Encrypt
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

# Block_Encrypt

## Definition
10.3.3 BCC and Block_Encrypt

Block_Encrypt is used for convenience in the specification of the BCC function. This function is not specifically defined in this Recommendation, but has the following meaning: Block_Encrypt: A basic encryption operation that uses the selected block cipher algorithm. The function call is: output_block = Block_Encrypt (Key, input_block) For TDEA, the basic encryption operation is called the forward cipher operation (see [SP 800-67]); for AES, the basic encryption operation is called the cipher operation (see [FIPS 197]). The basic encryption operation is equivalent to an encryption operation on a single block of data using the ECB mode. For the BCC function, let outlen be the length of the output block of the block cipher algorithm to be used. The following or an equivalent process shall be used to derive the requested number of bits. BCC (Key, data): 1. Key: The key to be used for the block cipher operation. 2. data: The data to be operated upon. Note that the length of data must be a multiple of outlen. This is guaranteed by Block_Cipher_df process steps 4 and 8.1 in Section 10.3.2. Output: 1. output_block: The result to be returned from the BCC operation. BCC Process: 1. chaining_value = 0outlen. Comment: Set the first chaining value to outlen zeros. 2. n = len (data)/outlen. 3. Starting with the leftmost bits of data, split data into n blocks of outlen bits each, forming block1 to blockn. 4. For i = 1 to n do 4.1 input_block = chaining_value ⊕ blocki. 4.2 chaining_value = Block_Encrypt (Key, input_block). 5. output_block = chaining_value. 6. Return (output_block). 11 Assurance A user of a DRBG employed for cryptographic purposes requires assurance that the generator actually produces (pseudo) random and unpredictable bits. The user needs assurance that the design of the generator, its implementation and its use to support cryptographic services are adequate to protect the user's information. In addition, the user requires assurance that the generator continues to operate correctly. The design of each DRBG mechanism in this Recommendation has received an evaluation of its security properties prior to its selection for inclusion in this Recommendation. An implementer selects a DRBG mechanism (e.g., HMAC_DRBG), an appropriate cryptographic primitive (e.g., SHA-256 or SHA-512), the DRBG functions to be used (i.e., instantiate, generate and/or reseed), and will determine whether or not the DRBG will be distributed (see Section 8.5). Each choice of components effectively defines a different DRBG type. For example, an implementation of HMAC_DRBG using SHA-256 is considered to be a different DRBG than HMAC_DRBG using SHA-512. An implementation shall be validated for conformance to this Recommendation by a NVLAP- accredited laboratory (see Section 11.2). Such validations provide a higher level of assurance that the DRBG mechanism is correctly implemented. Health tests on the DRBG mechanism shall be implemented within a DRB

## Role in Source Document
This function is grounded in SP 800-90A Rev. 1 and traced to 10.3.3 BCC and Block_Encrypt.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p060_block_encrypt_001]]

## Evidence
- Pages 60 to 60: 10.3.3 BCC and Block_Encrypt Block_Encrypt is used for convenience in the specification of the BCC function. This function is not specifically defined in this Recommendation, but has the following meaning: Block_Encrypt: A basic encryption operation that uses the selected block cipher algorithm. The function call is: output_block = Block_Encrypt (Key, input_block) For TDEA, the basic encryption operation is called the forward cipher operation (see [SP 800-67]); for AES, the basic encryption operation is called the cipher operation (see [FIPS 197]). The basic encryption operation is equivale...
- Evidence notes: [[EV_90A_p060_block_encrypt_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]]
- `evidenced_by` -> [[EV_90A_p060_block_encrypt_001]]

## Incoming edges
- [[10.3.3_BCC_and_Block_Encrypt|10.3.3 BCC and Block_Encrypt]] -> `defines`
- [[EV_90A_p060_block_encrypt_001]] -> `references`
- [[BCC]] -> `uses`
