---
id: evidence-sp90b-section-2-3-2-getnoise-an-interface-to-the-noise-source
title: EV_sp80090b_p015_2_3_2_getnoise_an_interface_to_the_noise_source_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 15
page_end: 15
section_refs:
  - "2.3.2 GetNoise: An Interface to the Noise Source"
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
  - "2.3.2 GetNoise: An Interface to the Noise Source"
---

# EV_sp80090b_p015_2_3_2_getnoise_an_interface_to_the_noise_source_001

## Evidence text
2.3.2 GetNoise: An Interface to the Noise Source

The GetNoise interface can be considered to be a command interface into the noise source

component of an entropy source. This could be used to obtain raw, digitized outputs from the noise source for use in validation testing or for external health (i.e., testing performed external to the entropy source). While it is not required to be in this form, it is expected that an interface be available that allows noise source data to be obtained without harm to the entropy source. This interface is meant to provide test data to credit a noise source with an entropy estimate during validation or for external health testing. It is permitted that such an interface be available only in “test mode” and that it is disabled when the source is operational.

This interface is not intended to constrain real-world implementations, but to provide a consistent notation to describe the data collection from noise sources.

A GetNoise call returns raw, digitized samples from the noise source, along with an indication of the status of the request.

GetNoise Input: number_of_samples_requested: An integer value that indicates the requested number of samples to be returned from the noise source. Output: noise_source_data: The sequence of samples from the noise source with a length of number_of_samples_requested. status: A Boolean value that is TRUE if the request has been satisfied, and is FALSE otherwise.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 2.3.2 GetNoise: An Interface to the Noise Source. It supports [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]].

## Relations
- Parent: [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]]

## Incoming edges
- [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]] -> `evidenced_by`
- [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
