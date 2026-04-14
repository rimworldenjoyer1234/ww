---
id: evidence-note-09
title: EV_p039_note_9_analog_stochastic_model_definition_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 9 [Analog Stochastic Model Definition]"
---

# EV_p039_note_9_analog_stochastic_model_definition_001

## Evidence text
Note 9 [Analog Stochastic Model Definition]

The Analog Stochastic Model shall be defined as a stochastic process that adheres to the following general formal definition: 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) ≔ {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 Where: - T ⊆ R is the time domain (discrete or continuous). - 𝑋𝑋𝑡𝑡 , the “physical random variables”, are random variables over a state space 𝑉𝑉, selected to directly model the physical random phenomenon exploited by the noise source. They shall represent non-digitalized and physically grounded quantities that evolve stochastically as a result of the identified source of randomness. - The “physical parameters”, {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1, are physical or statistical quantities associated with the truly random component of {𝑋𝑋𝑡𝑡 } and shall: o Be directly linked to the physical phenomenon as reflected in the distributions of 𝑋𝑋𝑡𝑡 . o Be measurable or estimable. All the listed elements shall be clearly identified. All in all, the objective of the Analog Stochastic Model is to provide a physically justified probabilistic description of the analog noise source, ensuring that the model originates directly from the real physical phenomenon stage and not from any derived or processed signal.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.1 Analog Stochastic Model. It supports [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]].

## Relations
- Parent: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]]

## Incoming edges
- [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]] -> `evidenced_by`
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
