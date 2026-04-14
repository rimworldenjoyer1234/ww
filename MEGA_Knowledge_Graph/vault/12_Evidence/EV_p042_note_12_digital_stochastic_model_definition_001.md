---
id: evidence-note-12
title: EV_p042_note_12_digital_stochastic_model_definition_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 12 [Digital Stochastic Model Definition]"
---

# EV_p042_note_12_digital_stochastic_model_definition_001

## Evidence text
Note 12 [Digital Stochastic Model Definition]

The Digital Stochastic Model shall be defined as the composition of the Analog Stochastic Model (see Note 9) and the digitization function (see Note 11) and models the raw random numbers generation process. Formally: (𝑘𝑘) 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ) ≔ {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 with 𝑅𝑅𝑖𝑖 = 𝑓𝑓dig �𝑋𝑋𝑖𝑖 , {𝑞𝑞𝑗𝑗 }� The Digital Stochastic Model shall model the sequence of raw random numbers as a discrete-time stochastic process, obtained by respecting the formulation of the Analog Stochastic Model—potentially defined over a continuous time domain—and by applying the digitization function as defined.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.2 Digital Stochastic Model. It supports [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]].

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]]

## Incoming edges
- [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]] -> `evidenced_by`
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
