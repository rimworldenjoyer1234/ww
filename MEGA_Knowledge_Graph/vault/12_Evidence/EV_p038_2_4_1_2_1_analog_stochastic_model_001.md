---
id: evidence-section-2-4-1-2-1-analog-stochastic-model
title: EV_p038_2_4_1_2_1_analog_stochastic_model_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 38
page_end: 41
section_refs:
  - 2.4.1.2.1 Analog Stochastic Model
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
  - 2.4.1.2.1 Analog Stochastic Model
---

# EV_p038_2_4_1_2_1_analog_stochastic_model_001

## Evidence text
2.4.1.2.1 Analog Stochastic Model - The TOE shall [PTRNG.03] rely on an analog noise source whose behavior can be modeled by an Analog Stochastic Model 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) which follows the specific notes listed in the table below:

Analog Stochastic Model CCN Class Notes Note 7 Note 8 CCN-PTRNG Note 9 Note 10

Table 3. Analog Stochastic Model – Notes

Note 7 [Physical Phenomenon]

The physical phenomenon exploited by the analog noise source shall be clearly identified as the origin of randomness. The Analog Stochastic Model shall be substantiated using physical or electrical engineering arguments related to this physical phenomenon. Note 8 [Deterministic Noise]

The final aim of the Stochastic Model is to provide an entropy lower bound based only on the truly random, well-characterized noise components. Thus, global deterministic or highly correlated contributions that do not add unpredictability—or for which no solid stochastic modelling exists in literature—shall be excluded from the model. As an example, in ring oscillator-based noise sources, only the thermal noise component of the jitter is known to be physically justified and modeled in the literature.

Note 9 [Analog Stochastic Model Definition]

The Analog Stochastic Model shall be defined as a stochastic process that adheres to the following general formal definition: 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) ≔ {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 Where: - T ⊆ R is the time domain (discrete or continuous). - 𝑋𝑋𝑡𝑡 , the “physical random variables”, are random variables over a state space 𝑉𝑉, selected to directly model the physical random phenomenon exploited by the noise source. They shall represent non-digitalized and physically grounded quantities that evolve stochastically as a result of the identified source of randomness. - The “physical parameters”, {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1, are physical or statistical quantities associated with the truly random component of {𝑋𝑋𝑡𝑡 } and shall: o Be directly linked to the physical phenomenon as reflected in the distr

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.2.1 Analog Stochastic Model. It supports [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]].

## Relations
- Parent: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]

## Incoming edges
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `evidenced_by`
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
