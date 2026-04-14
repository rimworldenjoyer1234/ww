---
id: sp90b-section-the-narrowest-internal-width
title: The Narrowest Internal Width
type: section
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
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# The Narrowest Internal Width

## Definition
The Narrowest Internal Width

The narrowest internal width of a conditioning component is the minimum number of bits of the state that is dependent on the input to the functions, and influences the output of the function (across all steps of making up the conditioning function). It can also be considered as the logarithm of an upper bound on the number of distinct outputs, based on the size of the internal state.

Example: Let F(X) be a function defined as follows:

1. Let h1 be the output of SHA-256(X) truncated to 64 bits. 2. Return SHA-256(h1|| h1) truncated to 128 bits.

This function takes an arbitrarily-long input X and will yield 128-bit output value, but its internal width is only 64 bits, because the value of the output only depends on the value of 64-bit h1.

## Role in Source Document
This section is grounded in SP 800-90B and traced to The Narrowest Internal Width.

## Relations
- Parent: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: [[EV_sp80090b_p008_narrowest_internal_width_001]], [[EV_sp80090b_p080_the_narrowest_internal_width_001]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p080_the_narrowest_internal_width_001]]

## Evidence
- Pages 80 to 80: The Narrowest Internal Width The narrowest internal width of a conditioning component is the minimum number of bits of the state that is dependent on the input to the functions, and influences the output of the function (across all steps of making up the conditioning function). It can also be considered as the logarithm of an upper bound on the number of distinct outputs, based on the size of the internal state. Example: Let F(X) be a function defined as follows: 1. Let h1 be the output of SHA-256(X) truncated to 64 bits. 2. Return SHA-256(h1|| h1) truncated to 128 bits. This function takes...
- Evidence notes: [[EV_sp80090b_p080_the_narrowest_internal_width_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `defines` -> [[SP800-90B_Narrowest_internal_width|Narrowest internal width]]
- `described_in` -> [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- `evidenced_by` -> [[EV_sp80090b_p080_the_narrowest_internal_width_001]]
- `includes` -> [[EV_sp80090b_p008_narrowest_internal_width_001]]
- `includes` -> [[EV_sp80090b_p080_the_narrowest_internal_width_001]]

## Incoming edges
- [[SP800-90B_Narrowest_internal_width|Narrowest internal width]] -> `described_in`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_section`
- [[EV_sp80090b_p080_the_narrowest_internal_width_001]] -> `references`
