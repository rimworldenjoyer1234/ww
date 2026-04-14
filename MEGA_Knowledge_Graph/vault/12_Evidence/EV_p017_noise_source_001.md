---
id: evidence-component-noise-source
title: EV_p017_noise_source_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 17
page_end: 18
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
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
  - Noise Source
---

# EV_p017_noise_source_001

## Evidence text
86. The component of a TRNG that implements the inherently non-deterministic, entropy-producing process. The raw random numbers are the output of the noise source. 87. This document distinguishes between two types of noise sources, depending on the corresponding functionality class: physical noise sources, in the context of the CCN-PTRNG functionality class, and non-physical noise sources, in the context of the CCN-NPTRNG functionality class. a) Physical Noise Source: A physical noise source is a source of randomness that exploits physical phenomena (thermal noise, shot noise, jitter, metastability, radioactive decay, etc.) from dedicated hardware designs (using diodes, ring oscillators, etc.) or physical experiments to produce digitized random data. The noise source is composed of an Analog Noise Source in combination with a digitizer. b) Non-Physical Noise Sources: A non-physical noise source is a source of randomness that leverages nondeterministic system behavior or external interactions, such as interrupt timings, user input events, or network activity, to generate digitized random data. Although these sources are not explicitly designed for randomness generation and lie outside the NPTRNG boundary, they are actively exploited by the NPTRNG to harvest entropy. A non-physical noise source is a source of randomness that leverages nondeterministic system behavior or external interactions, such as interrupt timings, user input events, or network activity, to generate digitized random data. Although these sources are not explicitly designed for randomness generation and lie outside the NPTRNG boundary, they are actively exploited by the NPTRNG to harvest entropy. Due to their complexity and dependence on external and often unpredictable factors, non-physical noise sources cannot typically be modeled with sufficient precision using formal stochastic models. As a result, designers shall rely on heuristic analysis to justify the unpredictability of their output and to

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Noise_Source|Noise Source]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Noise_Source|Noise Source]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Noise_Source|Noise Source]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Noise_Source|Noise Source]]

## Incoming edges
- [[Noise_Source|Noise Source]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
