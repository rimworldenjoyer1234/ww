---
id: evidence-concept-non-physical-noise-source
title: EV_p014_non_physical_noise_source_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 14
page_end: 14
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - Non-Physical Noise Source
---

# EV_p014_non_physical_noise_source_001

## Evidence text
48. The entropy counter is capped by both the maximum amount of entropy that the mixing function can insert into the entropy pool and the maximum amount of entropy that the entropy pool can store. 49. The NPTRNG shall never generate more internal random number bits than indicated by the entropy counter. Entropy Pool 50. The entropy pool is an essential component of the CCN-NPTRNG architecture that accumulates and mixes the entropy extracted from raw random numbers produced by non-physical noise sources. It serves as a reservoir of entropy, ensuring that sufficient randomness is available before generating internal random numbers. 51. The entropy pool can either coincide with the internal state of the DRNG component or operate as a distinct component that periodically reseeds a separate DRNG. Environmental Conditions 52. Environmental conditions represent the subset of external and non-controllable parameters within the overall operational conditions. (e.g., temperature, power supply variations, and related factors) under which the RNG operates as intended and provides the claimed entropy. 53. Representative environmental conditions are used for testing and entropy estimation to verify that the behavior of the raw random numbers remains valid across the admissible operating range of these parameters. 54. Environmental conditions are relevant in the context of PTRNGs, as entropy depends on the physical behavior of the hardware, which can be affected by temperature, voltage, and other environmental factors. In contrast, NPTRNGs do not depend directly on physical parameters to the same extent, but rather on software factors and the operating system. Forward Secrecy 55. In the context of the DRNG functionality classes, forward secrecy ensures that knowledge about subsequent output values cannot be derived with practical computational effort from the knowledge of current or previous output values. Together with the backward secrecy property, this ensures that a DRNG remai

## Role in Source Document
This evidence chunk is grounded in MEGA. It supports [[Non-Physical_Noise_Source|Non-Physical Noise Source]].

## Relations
- Parent: [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Non-Physical_Noise_Source|Non-Physical Noise Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Non-Physical_Noise_Source|Non-Physical Noise Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Non-Physical_Noise_Source|Non-Physical Noise Source]]

## Incoming edges
- [[Non-Physical_Noise_Source|Non-Physical Noise Source]] -> `evidenced_by`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
