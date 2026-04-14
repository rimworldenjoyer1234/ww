---
id: sp90b-concept-vetted-conditioning-component
title: Vetted Conditioning Component
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 23
page_end: 23
section_refs:
  - 3.1.5.1 Using Vetted Conditioning Components
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Vetted Conditioning Component

## Definition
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

3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components

When using a conditioning component listed in Section 3.1.5.1.1 (given the assurance of correct implementation by CAVP testing), the entropy of the output is estimated as

ℎ𝑜𝑜𝑜𝑜𝑜𝑜 = Output_Entropy(𝑛𝑛𝑖𝑖𝑖𝑖 , 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛, ℎ𝑖𝑖𝑖𝑖 )

where Output_Entropy(𝑛𝑛𝑖𝑖𝑖𝑖 , 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛, ℎ𝑖𝑖𝑖𝑖 ) is described as follows 4: (1−𝑃𝑃 ) 1. Let 𝑃𝑃ℎ𝑖𝑖𝑖𝑖ℎ = 2−ℎ𝑖𝑖𝑖𝑖 and 𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 = 𝑛𝑛𝑖𝑖𝑖𝑖ℎ𝑖𝑖𝑖𝑖ℎ . 2 −1 2. 𝑛𝑛 = min( 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛). 3. 𝜓𝜓 = 2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 + 𝑃𝑃ℎ𝑖𝑖𝑖𝑖ℎ 4. U = 2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 + �2 𝑛𝑛(2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 ) ln(2) 5. 𝜔𝜔 = 𝑈𝑈 ×𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 6. Return − log 2 (max(𝜓𝜓, 𝜔𝜔))

The entropy source will be assessed at the min-entropy per conditioned output, hout, computed above. Vetted conditioning components are permitted to claim full entropy outputs.

4 The formula used to generate Output_Entropy() is adapted from the formula 𝑘𝑘 𝑚𝑚 𝑚𝑚 𝛼𝛼 = 𝑛𝑛 + 𝛼𝛼�2 𝑛𝑛 ln 𝑛𝑛 provided in Theorem 1 of

[RaSt98], such that m is equal to 2𝑛𝑛𝑖𝑖𝑖𝑖 , n is equal to 2𝑛𝑛 and 𝛼𝛼 is equal to 1. Note that it is acceptabl

## Role in Source Document
This concept is grounded in SP 800-90B and traced to 3.1.5.1 Using Vetted Conditioning Components.

## Relations
- Parent: [[SP800-90B_Validation_Process|Validation Process]]
- Children: None recorded.
- Related concepts: [[SP800-90B_Conditioning_Component|Conditioning Component]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p023_vetted_conditioning_component_001]]

## Evidence
- Pages 23 to 23: 3.1.5.1 Using Vetted Conditioning Components Both keyed and unkeyed algorithms have been vetted for conditioning. Section 3.1.5.1.1 provides a list of vetted conditioning components. Section 3.1.5.1.2 discusses the method for determining the entropy provided by a vetted conditioning component. 3.1.5.1.1 List of Vetted Conditioning Components Three keyed algorithms have been vetted for a keyed conditioning component: 1. HMAC, as specified in FIPS 198, with any approved hash function specified in FIPS 180 or FIPS 202, 2. CMAC, as specified in SP 800-38B, with the AES block cipher (see FIPS 19...
- Evidence notes: [[EV_sp80090b_p023_vetted_conditioning_component_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]]
- `evidenced_by` -> [[EV_sp80090b_p023_vetted_conditioning_component_001]]
- `related_to` -> [[SP800-90B_Conditioning_Component|Conditioning Component]]

## Incoming edges
- [[SP800-90B_3.1.5.1_Using_Vetted_Conditioning_Components|3.1.5.1 Using Vetted Conditioning Components]] -> `defines`
- [[SP800-90B_Validation_Process|Validation Process]] -> `includes`
- [[EV_sp80090b_p023_vetted_conditioning_component_001]] -> `references`
- [[Block_Cipher_df]] -> `related_to`
- [[Hash_df]] -> `related_to`
- [[SP800-90B_Figure_2_Entropy_Estimation_Strategy|Figure 2. Entropy Estimation Strategy]] -> `summarizes`
- [[SP800-90B_Table_1_The_narrowest_internal_width_and_output_lengths_of_the_vetted_conditioning_functions.|Table 1. The narrowest internal width and output lengths of the vetted conditioning functions.]] -> `summarizes`
