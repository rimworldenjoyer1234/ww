---
id: evidence-sp90b-section-2-3-1-getentropy-an-interface-to-the-entropy-source
title: EV_sp80090b_p014_2_3_1_getentropy_an_interface_to_the_entropy_source_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 14
page_end: 15
section_refs:
  - "2.3.1 GetEntropy: An Interface to the Entropy Source"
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
  - "2.3.1 GetEntropy: An Interface to the Entropy Source"
---

# EV_sp80090b_p014_2_3_1_getentropy_an_interface_to_the_entropy_source_001

## Evidence text
2.3.1 GetEntropy: An Interface to the Entropy Source

The GetEntropy interface can be considered to be a command interface into the outer entropy source box in Figure 1. This interface is meant to indicate the types of requests for services that an entropy source may support.

A GetEntropy call could return a bitstring containing the requested amount of entropy, along with an indication of the status of the request. Optionally, an assessment of the entropy can be provided. Note that the length of the returned bitstring may be greater than the amount of entropy requested. GetEntropy Input: bits_of_entropy: the requested amount of entropy Output: entropy_bitstring: The string that provides the requested entropy. status: A Boolean value that is TRUE if the request has been satisfied, and is FALSE otherwise.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 2.3.1 GetEntropy: An Interface to the Entropy Source. It supports [[SP800-90B_2.3.1_GetEntropy_An_Interface_to_the_Entropy_Source|2.3.1 GetEntropy: An Interface to the Entropy Source]].

## Relations
- Parent: [[SP800-90B_2.3.1_GetEntropy_An_Interface_to_the_Entropy_Source|2.3.1 GetEntropy: An Interface to the Entropy Source]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_2.3.1_GetEntropy_An_Interface_to_the_Entropy_Source|2.3.1 GetEntropy: An Interface to the Entropy Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_2.3.1_GetEntropy_An_Interface_to_the_Entropy_Source|2.3.1 GetEntropy: An Interface to the Entropy Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_2.3.1_GetEntropy_An_Interface_to_the_Entropy_Source|2.3.1 GetEntropy: An Interface to the Entropy Source]]

## Incoming edges
- [[SP800-90B_2.3.1_GetEntropy_An_Interface_to_the_Entropy_Source|2.3.1 GetEntropy: An Interface to the Entropy Source]] -> `evidenced_by`
- [[SP800-90B_2.3.1_GetEntropy_An_Interface_to_the_Entropy_Source|2.3.1 GetEntropy: An Interface to the Entropy Source]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
