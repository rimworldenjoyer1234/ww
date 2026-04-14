---
id: evidence-sp90b-section-3-entropy-source-validation
title: EV_sp80090b_p017_3_entropy_source_validation_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 17
page_end: 29
section_refs:
  - 3 Entropy Source Validation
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
  - 3 Entropy Source Validation
---

# EV_sp80090b_p017_3_entropy_source_validation_001

## Evidence text
3 Entropy Source Validation

Entropy source validation is necessary in order to obtain assurance that all relevant requirements of this Recommendation are met. This Recommendation provides requirements for validating an entropy source at a stated entropy rate. Validation consists of testing by an NVLAP-accredited laboratory against the requirements of SP 800-90B, followed by a review of the results by CAVP and CMVP. Validation provides additional assurance that adequate entropy is provided by the source and may be necessary to satisfy some legal restrictions, policies, and/or directives of various organizations.

The validation of an entropy source presents many challenges. No other part of an RBG is so dependent on the technological and environmental details of an implementation. At the same time,

the proper operation of the entropy source is essential to the security of an RBG. The developer should make every effort to design an entropy source that can be shown to serve as a consistent source of entropy, producing bitstrings that can provide entropy at a rate that meets (or exceeds) a specified value. In order to design an entropy source that provides an adequate amount of entropy per output bitstring, the developer must be able to accurately estimate the amount of entropy that can be provided by sampling its (digitized) noise source. The developer must also understand the behavior of the other components included in the entropy source, since the interactions between the various components may affect any assessment of the entropy that can be provided by an implementation of the design. For example, if it is known that the raw noise-source output is biased, appropriate conditioning components can be included in the design to reduce the bias of the entropy source output to a tolerable level before any bits are output from the entropy source.

3.1 Validation Process

An entropy source may be submitted to an accredited lab for validation testing by the developer or a

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3 Entropy Source Validation. It supports [[SP800-90B_3_Entropy_Source_Validation|3 Entropy Source Validation]].

## Relations
- Parent: [[SP800-90B_3_Entropy_Source_Validation|3 Entropy Source Validation]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3_Entropy_Source_Validation|3 Entropy Source Validation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3_Entropy_Source_Validation|3 Entropy Source Validation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3_Entropy_Source_Validation|3 Entropy Source Validation]]

## Incoming edges
- [[SP800-90B_3_Entropy_Source_Validation|3 Entropy Source Validation]] -> `evidenced_by`
- [[SP800-90B_3_Entropy_Source_Validation|3 Entropy Source Validation]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
