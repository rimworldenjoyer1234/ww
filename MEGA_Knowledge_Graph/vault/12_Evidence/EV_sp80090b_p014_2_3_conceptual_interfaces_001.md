---
id: evidence-sp90b-section-2-3-conceptual-interfaces
title: EV_sp80090b_p014_2_3_conceptual_interfaces_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 14
page_end: 16
section_refs:
  - 2.3 Conceptual Interfaces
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
  - 2.3 Conceptual Interfaces
---

# EV_sp80090b_p014_2_3_conceptual_interfaces_001

## Evidence text
2.3 Conceptual Interfaces

This section describes three conceptual interfaces that can be used to interact with the entropy source: GetEntropy, GetNoise and HealthTest. However, it is anticipated that the actual interfaces used may depend on the entropy source employed.

These interfaces can be used when constructing an RBG as specified in SP 800-90C.

2.3.1 GetEntropy: An Interface to the Entropy Source

The GetEntropy interface can be considered to be a command interface into the outer entropy source box in Figure 1. This interface is meant to indicate the types of requests for services that an entropy source may support.

A GetEntropy call could return a bitstring containing the requested amount of entropy, along with an indication of the status of the request. Optionally, an assessment of the entropy can be provided. Note that the length of the returned bitstring may be greater than the amount of entropy requested. GetEntropy Input: bits_of_entropy: the requested amount of entropy Output: entropy_bitstring: The string that provides the requested entropy. status: A Boolean value that is TRUE if the request has been satisfied, and is FALSE otherwise.

2.3.2 GetNoise: An Interface to the Noise Source

The GetNoise interface can be considered to be a command interface into the noise source

component of an entropy source. This could be used to obtain raw, digitized outputs from the noise source for use in validation testing or for external health (i.e., testing performed external to the entropy source). While it is not required to be in this form, it is expected that an interface be available that allows noise source data to be obtained without harm to the entropy source. This interface is meant to provide test data to credit a noise source with an entropy estimate during validation or for external health testing. It is permitted that such an interface be available only in “test mode” and that it is disabled when the source is operational.

This interface is not int

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 2.3 Conceptual Interfaces. It supports [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]].

## Relations
- Parent: [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]]

## Incoming edges
- [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]] -> `evidenced_by`
- [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
