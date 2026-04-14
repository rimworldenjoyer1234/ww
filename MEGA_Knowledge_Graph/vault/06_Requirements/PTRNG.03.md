---
id: req-ptrng-03
title: PTRNG.03
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 38
page_end: 40
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.1 Analog Stochastic Model
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-MODEL/AnalogModel
note_ids:
  - Note 7
  - Note 8
  - Note 9
  - Note 10
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# PTRNG.03

## Normative text
- The TOE shall [PTRNG.03] rely on an analog noise source whose behavior can be modeled by an Analog Stochastic Model 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) which follows the specific notes listed in the table below:

Analog Stochastic Model CCN Class Notes Note 7 Note 8 CCN-PTRNG Note 9 Note 10

Table 3. Analog Stochastic Model – Notes

Note 7 [Physical Phenomenon]

The physical phenomenon exploited by the analog noise source shall be clearly identified as the origin of randomness. The Analog Stochastic Model shall be substantiated using physical or electrical engineering arguments related to this physical phenomenon. Note 8 [Deterministic Noise]

The final aim of the Stochastic Model is to provide an entropy lower bound based only on the truly random, well-characterized noise components. Thus, global deterministic or highly correlated contributions that do not add unpredictability—or for which no solid stochastic modelling exists in literature—shall be excluded from the model. As an example, in ring oscillator-based noise sources, only the thermal noise component of the jitter is known to be physically justified and modeled in the literature.

Note 9 [Analog Stochastic Model Definition]

The Analog Stochastic Model shall be defined as a stochastic process that adheres to the following general formal definition: 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) ≔ {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 Where: - T ⊆ R is the time domain (discrete or continuous). - 𝑋𝑋𝑡𝑡 , the “physical random variables”, are random variables over a state space 𝑉𝑉, selected to directly model the physical random phenomenon exploited by the noise source. They shall represent non-digitalized and physically grounded quantities that evolve stochastically as a result of the identified source of randomness. - The “physical parameters”, {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1, are physical or statistical quantities associated with the truly random component of {𝑋𝑋𝑡𝑡 } and shall: o Be directly linked to the physical phenomenon as reflected in the distributions of 𝑋𝑋𝑡𝑡 . o Be measurable or estimable. All the listed elements shall be clearly identified. All in all, the objective of the Analog Stochastic Model is to provide a physically justified probabilistic description of the analog noise source, ensuring that the model originates directly from the real physical phenomenon stage and not from any derived or processed signal. Note 10 [Assumptions]

All assumptions on which the model is built should be clearly listed. In particular: - Any assumption related to the random variables 𝑋𝑋𝑡𝑡 (e.g., 𝑋𝑋𝑡𝑡 are iid, are distributed according to 𝒟𝒟…). - Any assumption related to the knowledge that, under the Kerkhoff hypothesis, a potential attacker might have. Even in the case that the Analog Noise Source is based on a well-studied model from the literature, all assumptions shall be identified and a justification that the design of the analog noise source is consistent with them shall be provided.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.1 Analog Stochastic Model. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG]], [[I_SM]]
- Inputs: [[I_SM]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]]
- Standards: None recorded.
- Evidence: [[EV_p038_ptrng_03_001]]

## Evidence
- Pages 38 to 40: - The TOE shall [PTRNG.03] rely on an analog noise source whose behavior can be modeled by an Analog Stochastic Model 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) which follows the specific notes listed in the table below: Analog Stochastic Model CCN Class Notes Note 7 Note 8 CCN-PTRNG Note 9 Note 10 Table 3. Analog Stochastic Model – Notes Note 7 [Physical Phenomenon] The physical phenomenon exploited by the analog noise source shall be clearly identified as the origin of randomness. The Analog Stochastic Model shall be substantiated using physical or electrical engineering arguments related to this physical p...
- Evidence notes: [[EV_p038_ptrng_03_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_10_Assumptions|Note 10 [Assumptions]]]
- `constrained_by` -> [[Note_07_Physical_Phenomenon|Note 7 [Physical Phenomenon]]]
- `constrained_by` -> [[Note_08_Deterministic_Noise|Note 8 [Deterministic Noise]]]
- `constrained_by` -> [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]]
- `evidenced_by` -> [[EV_p038_ptrng_03_001]]
- `part_of` -> [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]
- `part_of` -> [[CCN-PTRNG-MODEL]]
- `requires_input` -> [[I_SM]]
- `validated_by` -> [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]]

## Incoming edges
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-MODEL]] -> `has_requirement`
- [[EV_p038_ptrng_03_001]] -> `references`
- [[Table_3_Analog_Stochastic_Model_Notes|Table 3. Analog Stochastic Model – Notes]] -> `summarizes`
- [[I_SM]] -> `supports`
- [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]] -> `validates`
