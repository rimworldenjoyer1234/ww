---
id: evidence-sp90b-section-6-4-reducing-the-symbol-space
title: EV_sp80090b_p066_6_4_reducing_the_symbol_space_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 66
page_end: 84
section_refs:
  - 6.4 Reducing the Symbol Space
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
  - 6.4 Reducing the Symbol Space
---

# EV_sp80090b_p066_6_4_reducing_the_symbol_space_001

## Evidence text
6.4 Reducing the Symbol Space

It is often the case that the data requirements for a test on noise source samples depends on the number of possible different symbols from the noise source (i.e., the size of the alphabet A, denoted k). For example, consider two different noise sources. The first source outputs 4-bit samples, and thus has a possible total of 24 = 16 different symbols, and the second source outputs 32-bit samples, for a possible total of 232 different symbols.

In many cases, the variability in the output that contributes to the entropy in a sample may be concentrated among some portion of the bits in the sample. For example, consider a noise source that outputs 32-bit high-precision clock samples that represent the time it takes to perform some system process. Suppose that the bits in a sample are ordered in the conventional way, so that the

lower-order bits of the sample correspond to the higher resolution measurements of the clock. It is easy to imagine that in this case, the low-order bits would contain most of the variability. In fact, it would seem likely that some of the high-order bits may be constantly 0. For this example, it would be reasonable to truncate the 32-bit sample to a 4-bit string by taking the lower 4 bits, and perform the tests on the 4-bit strings. Of course, it must be noted that in this case, only a maximum of 4 bits of min-entropy per sample could be credited to the noise source.

The algorithm given below provides an example of a method for mapping the n-bit samples, collected as specified in Section 3.1.1, to m-bit samples, where n ≥ m. The resulting strings can be used as input to tests that may have infeasible data requirements if the mapping were not performed. Note that after the mapping is performed, the maximum amount of entropy possible per n-bit sample is m bits.

Given a noise source that produces n-bit samples, where n exceeds the bit-length that can be handled by the test, the submitter may provide the tester wi

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 6.4 Reducing the Symbol Space. It supports [[SP800-90B_6.4_Reducing_the_Symbol_Space|6.4 Reducing the Symbol Space]].

## Relations
- Parent: [[SP800-90B_6.4_Reducing_the_Symbol_Space|6.4 Reducing the Symbol Space]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_6.4_Reducing_the_Symbol_Space|6.4 Reducing the Symbol Space]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_6.4_Reducing_the_Symbol_Space|6.4 Reducing the Symbol Space]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_6.4_Reducing_the_Symbol_Space|6.4 Reducing the Symbol Space]]

## Incoming edges
- [[SP800-90B_6.4_Reducing_the_Symbol_Space|6.4 Reducing the Symbol Space]] -> `evidenced_by`
- [[SP800-90B_6.4_Reducing_the_Symbol_Space|6.4 Reducing the Symbol Space]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
