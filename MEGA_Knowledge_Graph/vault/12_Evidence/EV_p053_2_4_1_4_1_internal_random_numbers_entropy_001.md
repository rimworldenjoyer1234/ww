---
id: evidence-section-2-4-1-4-1-internal-random-numbers-entropy
title: EV_p053_2_4_1_4_1_internal_random_numbers_entropy_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 53
page_end: 55
section_refs:
  - 2.4.1.4.1 Internal Random Numbers Entropy
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 2.4.1.4.1 Internal Random Numbers Entropy
---

# EV_p053_2_4_1_4_1_internal_random_numbers_entropy_001

## Evidence text
2.4.1.4.1 Internal Random Numbers Entropy - The TOE shall [PTRNG.10]: - Generate internal numbers that can be interpreted as realizations of random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 .for which the min-entropy per internal random number bit, ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , shall be greater than or equal to 0.98. - Comply with the following specific notes listed in the table below:

Internal Random Numbers Entropy CCN Class Notes Note 27 Note 28 CCN-PTRNG Note 29 Note 30

Table 10. Internal Random Numbers Entropy – Notes

Note 27 [PTG.2.2]

If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 are binary-valued, it shall be 𝑃𝑃𝑃𝑃�𝑌𝑌𝑗𝑗 = 1� ∈ (0.493, 0.507). If the random variables {𝑌𝑌𝑖𝑖 }𝑖𝑖∈𝑁𝑁 assume binary vectors, this condition shall be met by the projections onto the particular bits.

Note 28 [Post-Processing Types]

To verify the above-mentioned requirements ([PTRNG.10] and Note 27) the effect of the post-processing function (applied to the raw random numbers) on the entropy of the internal random numbers shall be justified. The post-processing function shall be algorithmically defined and belong to one of the following types: - No post-processing: this requires that the raw random numbers have 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 enough min-entropy (ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ≥ 0.98) In this case, the post-processing shall be defined as the identity function. - Algorithmic post-processing: in this case, the post-processing function can be defined as a simple mapping such as XORing consecutive raw random numbers. - Cryptographic post-processing. A demonstration that ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98 shall be provided. If the raw random numbers already provide sufficient entropy, it suffices to show that the post- processing function does not decrease it. Note 28 [Post-Processing Types] Note: The post-processing function can be defined as a composition of several post-processing steps. In that case, each step shall be analyzed on its own.

Note 29 [Algorithmic Post-Processing]

If the TOE implements an algorithmic post-processing function, it shall be tailored to the Digital S

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.4.1 Internal Random Numbers Entropy. It supports [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]].

## Relations
- Parent: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]

## Incoming edges
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `evidenced_by`
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
