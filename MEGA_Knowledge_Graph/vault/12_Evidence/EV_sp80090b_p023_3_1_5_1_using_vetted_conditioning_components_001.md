---
id: evidence-sp90b-section-3-1-5-1-using-vetted-conditioning-components
title: EV_sp80090b_p023_3_1_5_1_using_vetted_conditioning_components_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 23
page_end: 25
section_refs:
  - 3.1.5.1 Using Vetted Conditioning Components
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 3.1.5.1 Using Vetted Conditioning Components
---

# EV_sp80090b_p023_3_1_5_1_using_vetted_conditioning_components_001

## Evidence text
3.1.5.1 Using Vetted Conditioning Components

Both keyed and unkeyed algorithms have been vetted for conditioning. Section 3.1.5.1.1 provides a list of vetted conditioning components. Section 3.1.5.1.2 discusses the method for determining the entropy provided by a vetted conditioning component.

3.1.5.1.1 List of Vetted Conditioning Components

Three keyed algorithms have been vetted for a keyed conditioning component:

1. HMAC, as specified in FIPS 198, with any approved hash function specified in FIPS 180 or FIPS 202, 2. CMAC, as specified in SP 800-38B, with the AES block cipher (see FIPS 197), and 3. CBC-MAC, as specified in Appendix F, with the AES block cipher. This Recommendation does not approve the use of CBC-MAC for purposes other than as a conditioning component in an RBG. Three unkeyed functions have been vetted for an unkeyed conditioning component:

1. Any approved hash function specified in FIPS 180 or FIPS 202, 2. Hash_df, as specified in SP 800-90A, using any approved hash function specified in FIPS 180 or FIPS 202, and 3. Block_Cipher_df, as specified in SP800-90A using the AES block cipher (see FIPS 197).

The narrowest internal width and the output length for the vetted conditioning functions are provided in the following table. Table 1 The narrowest internal width and output lengths of the vetted conditioning functions.

Conditioning Function Narrowest Internal Width Output Length (nw) (nout) HMAC hash-function output size hash-function output size CMAC AES block size = 128 AES block size = 128 CBC-MAC AES block size = 128 AES block size = 128 Hash Function hash-function output size hash-function output size

Hash_df hash-function output size hash-function output size Block_Cipher_df AES key size AES key size

For Hash_df and Block_cipher_df, the output length indicated in the table is used as the no_of_bits_to_return input parameter for the invocation of Hash_df and Block_Cipher_df (see SP 800-90A).

3.1.5.1.2 Entropy Assessment using Vetted Co

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.5.1 Using Vetted Conditioning Components. It supports [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]].

## Relations
- Parent: [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]]

## Incoming edges
- [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]] -> `evidenced_by`
- [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
