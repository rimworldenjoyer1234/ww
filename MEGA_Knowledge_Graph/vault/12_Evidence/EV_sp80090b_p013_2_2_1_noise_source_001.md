---
id: evidence-sp90b-section-2-2-1-noise-source
title: EV_sp80090b_p013_2_2_1_noise_source_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 13
page_end: 14
section_refs:
  - 2.2.1 Noise Source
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
  - 2.2.1 Noise Source
---

# EV_sp80090b_p013_2_2_1_noise_source_001

## Evidence text
2.2.1 Noise Source

The noise source is the root of security for the entropy source and for the RBG as a whole. This is the component that contains the non-deterministic, entropy-providing process that is ultimately responsible for the uncertainty associated with the bitstrings output by the entropy source.

If the non-deterministic activity being sampled produces something other than binary data, the sampling process includes a digitization process that converts the output samples to bits. The output of the digitized noise source is called the raw data.

This Recommendation assumes that the sample values (i.e., the symbols) obtained from a noise source consist of fixed-length bitstrings.

Noise sources can be divided into two categories: Physical noise sources use dedicated hardware to generate randomness; whereas Non-physical noise sources use system data (such as output of Application Programming Interface (API) functions, Random Access Memory (RAM) data or system time) or human input (e.g., mouse movements) to generate randomness. If the noise source fails to generate random outputs, no other component in the RBG can compensate for the lack of entropy; hence, no security guarantees can be made for the application relying on the RBG.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 2.2.1 Noise Source. It supports [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]].

## Relations
- Parent: [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]]

## Incoming edges
- [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]] -> `evidenced_by`
- [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
