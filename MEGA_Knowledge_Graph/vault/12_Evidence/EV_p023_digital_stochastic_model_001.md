---
id: evidence-model-digital-stochastic-model
title: EV_p023_digital_stochastic_model_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 23
page_end: 23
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
  - Digital Stochastic Model
---

# EV_p023_digital_stochastic_model_001

## Evidence text
129. This document divides the stochastic model into two parts in order to facilitate its understanding and evaluation: the analog stochastic model, which corresponds to the analog noise source, and the digital stochastic model, which corresponds to the entire physical noise source, including the digitization component. The latter coincides with the overall stochastic model. a) Analog Stochastic Model: The analog stochastic model provides a mathematical characterization—based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generation process. This model shall begin at the physical phenomenon that gives rise to randomness and extends up to, but not including, the digitization stage. In other words, it describes how the raw random signal emerges from the underlying physical mechanism, without relying on any derived or post- processed signals. The analog stochastic model provides a mathematical characterization— based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generation process. This model shall begin at the physical phenomenon that gives rise to randomness and extends up to, but not including, the digitization stage. In other words, it describes how the raw random signal emerges from the underlying physical mechanism, without relying on any derived or post-processed signals. It is acceptable to model only the components that contribute to entropy (i.e., the truly random noise components), provided it is demonstrated that any omitted effects—such as global deterministic or correlated noise—do not significantly diminish the overall entropy. Note 9 [Analog Stochastic Model Definition] provides a formal mathematical description of the analog stochastic model. b) Digital Stochastic Model: The digital stochastic model provides a mathematical description—based on random variables—of the noise source that spans from the underlying physical phenomenon up

## Role in Source Document
This evidence chunk is grounded in MEGA. It supports [[Digital_Stochastic_Model|Digital Stochastic Model]].

## Relations
- Parent: [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Digital_Stochastic_Model|Digital Stochastic Model]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Digital_Stochastic_Model|Digital Stochastic Model]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Digital_Stochastic_Model|Digital Stochastic Model]]

## Incoming edges
- [[Digital_Stochastic_Model|Digital Stochastic Model]] -> `evidenced_by`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
