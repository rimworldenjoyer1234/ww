---
id: evidence-sp90b-section-3-1-6-additional-noise-sources
title: EV_sp80090b_p025_3_1_6_additional_noise_sources_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 25
page_end: 25
section_refs:
  - 3.1.6 Additional Noise Sources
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
  - 3.1.6 Additional Noise Sources
---

# EV_sp80090b_p025_3_1_6_additional_noise_sources_001

## Evidence text
3.1.6 Additional Noise Sources

In this Recommendation, it is assumed that the entropy sources have a unique primary noise source that is responsible to generate randomness. It should be noted that multiple copies of the same physical noise source are considered as a single noise source (e.g., a source with eight ring oscillators, where the sampled bits are concatenated to get an eight-bit output, or where the samples bits are XORed together).

In addition to the primary noise source outputs, outputs of other noise sources may be available to the entropy source, and their outputs may be used to increase security. However, the joint entropy of these outputs may be hard to estimate, especially when there are dependencies between the sources (e.g., packet arrival times in a communication network and hard drive access times).

This Recommendation allows one to concatenate the outputs of the additional noise sources to the primary noise source to generate input to the conditioning component. In such cases, vetted conditioning components shall be used. No entropy is credited from the outputs of the additional noise sources.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.6 Additional Noise Sources. It supports [[SP800-90B_3.1.6_Additional_Noise_Sources|3.1.6 Additional Noise Sources]].

## Relations
- Parent: [[SP800-90B_3.1.6_Additional_Noise_Sources|3.1.6 Additional Noise Sources]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.6_Additional_Noise_Sources|3.1.6 Additional Noise Sources]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.6_Additional_Noise_Sources|3.1.6 Additional Noise Sources]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.6_Additional_Noise_Sources|3.1.6 Additional Noise Sources]]

## Incoming edges
- [[SP800-90B_3.1.6_Additional_Noise_Sources|3.1.6 Additional Noise Sources]] -> `evidenced_by`
- [[SP800-90B_3.1.6_Additional_Noise_Sources|3.1.6 Additional Noise Sources]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
