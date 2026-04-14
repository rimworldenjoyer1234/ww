---
id: evidence-sp90b-section-the-narrowest-internal-width
title: EV_sp80090b_p080_the_narrowest_internal_width_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 80
page_end: 80
section_refs:
  - The Narrowest Internal Width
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
  - The Narrowest Internal Width
---

# EV_sp80090b_p080_the_narrowest_internal_width_001

## Evidence text
The Narrowest Internal Width

The narrowest internal width of a conditioning component is the minimum number of bits of the state that is dependent on the input to the functions, and influences the output of the function (across all steps of making up the conditioning function). It can also be considered as the logarithm of an upper bound on the number of distinct outputs, based on the size of the internal state.

Example: Let F(X) be a function defined as follows:

1. Let h1 be the output of SHA-256(X) truncated to 64 bits. 2. Return SHA-256(h1|| h1) truncated to 128 bits.

This function takes an arbitrarily-long input X and will yield 128-bit output value, but its internal width is only 64 bits, because the value of the output only depends on the value of 64-bit h1.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to The Narrowest Internal Width. It supports [[SP800-90B_The_Narrowest_Internal_Width|The Narrowest Internal Width]].

## Relations
- Parent: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]], [[SP800-90B_The_Narrowest_Internal_Width|The Narrowest Internal Width]]
- Children: None recorded.
- Related concepts: [[SP800-90B_The_Narrowest_Internal_Width|The Narrowest Internal Width]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_The_Narrowest_Internal_Width|The Narrowest Internal Width]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_The_Narrowest_Internal_Width|The Narrowest Internal Width]]

## Incoming edges
- [[SP800-90B_The_Narrowest_Internal_Width|The Narrowest Internal Width]] -> `evidenced_by`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
- [[SP800-90B_The_Narrowest_Internal_Width|The Narrowest Internal Width]] -> `includes`
