---
id: model-stochastic-model
title: Stochastic Model
type: model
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
  - model
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Stochastic Model

## Definition
128. A stochastic model provides a partial mathematical description (of the relevant properties) of a physical noise source using random variables. It allows the verification of a lower entropy bound for the raw random numbers during the lifetime of the physical RNG. The stochastic model is based on and justified by an understanding of the noise source and validated for the concrete physical implementation of the noise source. 129. This document divides the stochastic model into two parts in order to facilitate its understanding and evaluation: the analog stochastic model, which corresponds to the analog noise source, and the digital stochastic model, which corresponds to the entire physical noise source, including the digitization component. The latter coincides with the overall stochastic model. a) Analog Stochastic Model: The analog stochastic model provides a mathematical characterization—based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generation process. This model shall begin at the physical phenomenon that gives rise to randomness and extends up to, but not including, the digitization stage. In other words, it describes how the raw random signal emerges from the underlying physical mechanism, without relying on any derived or post- processed signals. The analog stochastic model provides a mathematical characterization— based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generation process. This model shall begin at the physical phenomenon that gives rise to randomness and extends up to, but not including, the digitization stage. In other words, it describes how the raw random signal emerges from the underlying physical mechanism, without relying on any derived or post-processed signals. It is acceptable to model only the components that contribute to entropy (i.e., the truly random noise components), provided it is demonstrated that any omitted effects—such as global deterministic or correlated noise—do not significantly diminish the overall entropy. Note 9 [Analog Stochastic Model Definition] provides a formal mathematical description of the analog stochastic model. b) Digital Stochastic Model: The digital stochastic model provides a mathematical description—based on random variables—of the noise source that spans from the underlying physical phenomenon up to the point just before post-processing, capturing the effects of digitization. It does not include any derived or processed output beyond the raw random numbers. In essence, it characterizes the generation process of raw random numbers, grounded in a clear understanding of the physical noise source and its digitization. Ideally, the digital stochastic model consists of a family of probability distributions that contains the true distribution of the digital noise source output (raw random numbers). The digital stochastic model provides a mathematical description—based on random variables—of the noise source that spans from the underlying physical phenomenon up to the point just before post-processing, capturing the effects of digitization. It does not include any derived or processed output beyond the raw random numbers. In essence, it characterizes the generation process of raw random numbers, grounded in a clear understanding of the physical noise source and its digitization. Ideally, the digital stochastic model consists of a family of probability distributions that contains the true distribution of the digital noise source output (raw random numbers). The Digital Stochastic Model integrates the Analog Stochastic Model with the Digitization Function, forming a unified mathematical description of how the physical noise source produces raw random numbers through the digitization process. Unless explicitly stated otherwise, when "stochastic model" is mentioned in this methodology, it refers to the Digital Stochastic Model. Note 12 [Digital Stochastic Model Definition] provides a formal mathematical description of the Digital stochastic Model.

## Role in Source Document
This model is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]]
- Children: None recorded.
- Related concepts: [[Analog_Stochastic_Model|Analog Stochastic Model]], [[Digital_Stochastic_Model|Digital Stochastic Model]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p022_stochastic_model_001]]

## Evidence
- Pages 22 to 24: 128. A stochastic model provides a partial mathematical description (of the relevant properties) of a physical noise source using random variables. It allows the verification of a lower entropy bound for the raw random numbers during the lifetime of the physical RNG. The stochastic model is based on and justified by an understanding of the noise source and validated for the concrete physical implementation of the noise source. 129. This document divides the stochastic model into two parts in order to facilitate its understanding and evaluation: the analog stochastic model, which corresponds...
- Evidence notes: [[EV_p022_stochastic_model_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p022_stochastic_model_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `related_to` -> [[Analog_Stochastic_Model|Analog Stochastic Model]]
- `related_to` -> [[Digital_Stochastic_Model|Digital Stochastic Model]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[EV_p022_stochastic_model_001]] -> `references`
- [[Analog_Stochastic_Model|Analog Stochastic Model]] -> `related_to`
- [[Digital_Stochastic_Model|Digital Stochastic Model]] -> `related_to`
- [[Online_Test|Online Test]] -> `tailored_to`
