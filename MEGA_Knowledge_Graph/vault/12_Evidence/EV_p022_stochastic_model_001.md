---
id: evidence-model-stochastic-model
title: EV_p022_stochastic_model_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 22
page_end: 24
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
  - Stochastic Model
---

# EV_p022_stochastic_model_001

## Evidence text
128. A stochastic model provides a partial mathematical description (of the relevant properties) of a physical noise source using random variables. It allows the verification of a lower entropy bound for the raw random numbers during the lifetime of the physical RNG. The stochastic model is based on and justified by an understanding of the noise source and validated for the concrete physical implementation of the noise source. 129. This document divides the stochastic model into two parts in order to facilitate its understanding and evaluation: the analog stochastic model, which corresponds to the analog noise source, and the digital stochastic model, which corresponds to the entire physical noise source, including the digitization component. The latter coincides with the overall stochastic model. a) Analog Stochastic Model: The analog stochastic model provides a mathematical characterization—based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generation process. This model shall begin at the physical phenomenon that gives rise to randomness and extends up to, but not including, the digitization stage. In other words, it describes how the raw random signal emerges from the underlying physical mechanism, without relying on any derived or post- processed signals. The analog stochastic model provides a mathematical characterization— based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generation process. This model shall begin at the physical phenomenon that gives rise to randomness and extends up to, but not including, the digitization stage. In other words, it describes how the raw random signal emerges from the underlying physical mechanism, without relying on any derived or post-processed signals. It is acceptable to model only the components that contribute to entropy (i.e., the truly random noise components), provided it is demonstrated that an

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY. It supports [[Stochastic_Model|Stochastic Model]].

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Stochastic_Model|Stochastic Model]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Stochastic_Model|Stochastic Model]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Stochastic_Model|Stochastic Model]]

## Incoming edges
- [[Stochastic_Model|Stochastic Model]] -> `evidenced_by`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
