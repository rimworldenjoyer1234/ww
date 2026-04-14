---
id: sp90b-concept-getnoise
title: GetNoise
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 14
page_end: 14
section_refs:
  - "2.3.2 GetNoise: An Interface to the Noise Source"
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# GetNoise

## Definition
2.3.2 GetNoise: An Interface to the Noise Source

The GetNoise interface can be considered to be a command interface into the noise source

component of an entropy source. This could be used to obtain raw, digitized outputs from the noise source for use in validation testing or for external health (i.e., testing performed external to the entropy source). While it is not required to be in this form, it is expected that an interface be available that allows noise source data to be obtained without harm to the entropy source. This interface is meant to provide test data to credit a noise source with an entropy estimate during validation or for external health testing. It is permitted that such an interface be available only in “test mode” and that it is disabled when the source is operational.

This interface is not intended to constrain real-world implementations, but to provide a consistent notation to describe the data collection from noise sources.

A GetNoise call returns raw, digitized samples from the noise source, along with an indication of the status of the request.

GetNoise Input: number_of_samples_requested: An integer value that indicates the requested number of samples to be returned from the noise source. Output: noise_source_data: The sequence of samples from the noise source with a length of number_of_samples_requested. status: A Boolean value that is TRUE if the request has been satisfied, and is FALSE otherwise.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to 2.3.2 GetNoise: An Interface to the Noise Source.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[SP800-90B_Noise_source|Noise source]], [[SP800-90B_Raw_data|Raw data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p014_getnoise_001]]

## Evidence
- Pages 14 to 14: 2.3.2 GetNoise: An Interface to the Noise Source The GetNoise interface can be considered to be a command interface into the noise source component of an entropy source. This could be used to obtain raw, digitized outputs from the noise source for use in validation testing or for external health (i.e., testing performed external to the entropy source). While it is not required to be in this form, it is expected that an interface be available that allows noise source data to be obtained without harm to the entropy source. This interface is meant to provide test data to credit a noise source...
- Evidence notes: [[EV_sp80090b_p014_getnoise_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]]
- `evidenced_by` -> [[EV_sp80090b_p014_getnoise_001]]
- `outputs` -> [[SP800-90B_Raw_data|Raw data]]
- `uses` -> [[SP800-90B_Noise_source|Noise source]]

## Incoming edges
- [[SP800-90B_2.3.2_GetNoise_An_Interface_to_the_Noise_Source|2.3.2 GetNoise: An Interface to the Noise Source]] -> `defines`
- [[EV_sp80090b_p014_getnoise_001]] -> `references`
