---
id: note-09
title: "Note 9 [Analog Stochastic Model Definition]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 39
page_end: 39
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.1 Analog Stochastic Model
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Analog Stochastic Model Definition
  - Note 9
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 9 [Analog Stochastic Model Definition]

## Normative note
Note 9 [Analog Stochastic Model Definition]

The Analog Stochastic Model shall be defined as a stochastic process that adheres to the following general formal definition: 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) ≔ {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 Where: - T ⊆ R is the time domain (discrete or continuous). - 𝑋𝑋𝑡𝑡 , the “physical random variables”, are random variables over a state space 𝑉𝑉, selected to directly model the physical random phenomenon exploited by the noise source. They shall represent non-digitalized and physically grounded quantities that evolve stochastically as a result of the identified source of randomness. - The “physical parameters”, {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1, are physical or statistical quantities associated with the truly random component of {𝑋𝑋𝑡𝑡 } and shall: o Be directly linked to the physical phenomenon as reflected in the distributions of 𝑋𝑋𝑡𝑡 . o Be measurable or estimable. All the listed elements shall be clearly identified. All in all, the objective of the Analog Stochastic Model is to provide a physically justified probabilistic description of the analog noise source, ensuring that the model originates directly from the real physical phenomenon stage and not from any derived or processed signal.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.1 Analog Stochastic Model.

## Relations
- Parent: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]], [[CCN-PTRNG]], [[CCN-PTRNG-MODEL]], [[Table_3_Analog_Stochastic_Model_Notes|Table 3. Analog Stochastic Model – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p039_note_9_analog_stochastic_model_definition_001]]

## Evidence
- Pages 39 to 39: Note 9 [Analog Stochastic Model Definition] The Analog Stochastic Model shall be defined as a stochastic process that adheres to the following general formal definition: 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) ≔ {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 Where: - T ⊆ R is the time domain (discrete or continuous). - 𝑋𝑋𝑡𝑡 , the “physical random variables”, are random variables over a state space 𝑉𝑉, selected to directly model the physical random phenomenon exploited by the noise source. They shall represent non-digitalized and physically grounded quantities that evolve stochastically as a result of the identified source of randomness. -...
- Evidence notes: [[EV_p039_note_9_analog_stochastic_model_definition_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p039_note_9_analog_stochastic_model_definition_001]]
- `part_of` -> [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]

## Incoming edges
- [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]] -> `constrained_by`
- [[PTRNG.03]] -> `constrained_by`
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_3_Analog_Stochastic_Model_Notes|Table 3. Analog Stochastic Model – Notes]] -> `has_note`
- [[EV_p039_note_9_analog_stochastic_model_definition_001]] -> `references`
