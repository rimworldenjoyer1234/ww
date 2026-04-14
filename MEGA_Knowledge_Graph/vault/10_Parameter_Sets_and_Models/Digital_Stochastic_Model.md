---
id: model-digital-stochastic-model
title: Digital Stochastic Model
type: model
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
  - model
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Digital Stochastic Model

## Definition
129. This document divides the stochastic model into two parts in order to facilitate its understanding and evaluation: the analog stochastic model, which corresponds to the analog noise source, and the digital stochastic model, which corresponds to the entire physical noise source, including the digitization component. The latter coincides with the overall stochastic model. a) Analog Stochastic Model: The analog stochastic model provides a mathematical characterization—based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generation process. This model shall begin at the physical phenomenon that gives rise to randomness and extends up to, but not including, the digitization stage. In other words, it describes how the raw random signal emerges from the underlying physical mechanism, without relying on any derived or post- processed signals. The analog stochastic model provides a mathematical characterization— based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generation process. This model shall begin at the physical phenomenon that gives rise to randomness and extends up to, but not including, the digitization stage. In other words, it describes how the raw random signal emerges from the underlying physical mechanism, without relying on any derived or post-processed signals. It is acceptable to model only the components that contribute to entropy (i.e., the truly random noise components), provided it is demonstrated that any omitted effects—such as global deterministic or correlated noise—do not significantly diminish the overall entropy. Note 9 [Analog Stochastic Model Definition] provides a formal mathematical description of the analog stochastic model. b) Digital Stochastic Model: The digital stochastic model provides a mathematical description—based on random variables—of the noise source that spans from the underlying physical phenomenon up to the point just before post-processing, capturing the effects of digitization. It does not include any derived or processed output beyond the raw random numbers. In essence, it characterizes the generation process of raw random numbers, grounded in a clear understanding of the physical noise source and its digitization. Ideally, the digital stochastic model consists of a family of probability distributions that contains the true distribution of the digital noise source output (raw random numbers). The digital stochastic model provides a mathematical description—based on random variables—of the noise source that spans from the underlying physical phenomenon up to the point just before post-processing, capturing the effects of digitization. It does not include any derived or processed output beyond the raw random numbers. In essence, it characterizes the generation process of raw random numbers, grounded in a clear understanding of the physical noise source and its digitization. Ideally, the digital stochastic model

## Role in Source Document
This model is grounded in MEGA.

## Relations
- Parent: None recorded.
- Children: [[A_bad]], [[A_good]], [[A_real]]
- Related concepts: [[Analog_Stochastic_Model|Analog Stochastic Model]], [[Digitizer]], [[Stochastic_Model|Stochastic Model]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p023_digital_stochastic_model_001]]

## Evidence
- Pages 23 to 23: 129. This document divides the stochastic model into two parts in order to facilitate its understanding and evaluation: the analog stochastic model, which corresponds to the analog noise source, and the digital stochastic model, which corresponds to the entire physical noise source, including the digitization component. The latter coincides with the overall stochastic model. a) Analog Stochastic Model: The analog stochastic model provides a mathematical characterization—based on random variables—of the analog noise source, capturing the relevant properties of the raw random signal generatio...
- Evidence notes: [[EV_p023_digital_stochastic_model_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `based_on` -> [[Digitizer]]
- `evidenced_by` -> [[EV_p023_digital_stochastic_model_001]]
- `has_parameter_set` -> [[A_bad]]
- `has_parameter_set` -> [[A_good]]
- `has_parameter_set` -> [[A_real]]
- `related_to` -> [[Analog_Stochastic_Model|Analog Stochastic Model]]
- `related_to` -> [[Stochastic_Model|Stochastic Model]]

## Incoming edges
- [[CCN-PTRNG]] -> `has_model`
- [[EV_p023_digital_stochastic_model_001]] -> `references`
- [[Analog_Stochastic_Model|Analog Stochastic Model]] -> `related_to`
- [[Failure_Mode_Analysis|Failure Mode Analysis]] -> `related_to`
- [[Stochastic_Model|Stochastic Model]] -> `related_to`
