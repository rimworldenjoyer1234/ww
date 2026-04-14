---
id: note-12
title: "Note 12 [Digital Stochastic Model Definition]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 42
page_end: 42
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.2 Digital Stochastic Model
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Digital Stochastic Model Definition
  - Note 12
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 12 [Digital Stochastic Model Definition]

## Normative note
Note 12 [Digital Stochastic Model Definition]

The Digital Stochastic Model shall be defined as the composition of the Analog Stochastic Model (see Note 9) and the digitization function (see Note 11) and models the raw random numbers generation process. Formally: (𝑘𝑘) 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ) ≔ {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 with 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 , {𝑞𝑞𝑗𝑗 }� The Digital Stochastic Model shall model the sequence of raw random numbers as a discrete-time stochastic process, obtained by respecting the formulation of the Analog Stochastic Model—potentially defined over a continuous time domain—and by applying the digitization function as defined.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.2 Digital Stochastic Model.

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[CCN-PTRNG]], [[CCN-PTRNG-MODEL]], [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p042_note_12_digital_stochastic_model_definition_001]]

## Evidence
- Pages 42 to 42: Note 12 [Digital Stochastic Model Definition] The Digital Stochastic Model shall be defined as the composition of the Analog Stochastic Model (see Note 9) and the digitization function (see Note 11) and models the raw random numbers generation process. Formally: (𝑘𝑘) 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ) ≔ {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 with 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 , {𝑞𝑞𝑗𝑗 }� The Digital Stochastic Model shall model the sequence of raw random numbers as a discrete-time stochastic process, obtained by respecting the formulation of the Analog Stochastic Model—potentially defined over a continuous time domain—and by...
- Evidence notes: [[EV_p042_note_12_digital_stochastic_model_definition_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p042_note_12_digital_stochastic_model_definition_001]]
- `part_of` -> [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]

## Incoming edges
- [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]] -> `constrained_by`
- [[PTRNG.04]] -> `constrained_by`
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]] -> `has_note`
- [[EV_p042_note_12_digital_stochastic_model_definition_001]] -> `references`
