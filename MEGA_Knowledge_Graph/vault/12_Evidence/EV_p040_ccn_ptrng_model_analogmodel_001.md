---
id: evidence-test-ccn-ptrng-model-analogmodel
title: EV_p040_ccn_ptrng_model_analogmodel_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 40
page_end: 40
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
  - CCN-PTRNG-MODEL/AnalogModel
---

# EV_p040_ccn_ptrng_model_analogmodel_001

## Evidence text
CCN-PTRNG-MODEL/AnalogModel Inputs

Verify that I_SM includes a stochastic model for the analog noise source and assess its mathematical and logical consistency. To do so, the tester shall: 1. Verify that I_SM includes an Analog Stochastic Model that explicitly covers the analog noise source employed by the TOE. 2. Verify that I_SM complies with the specific notes provided in Table 3; in particular, the tester shall verify that the model meets the definition given in Note 9 and that each required item is explicitly identified. I_SM 3. Analyze whether the Analog Stochastic Model is based on previously studied models and whether it cites relevant state-of-the-art sources that support the appropriateness of the modeling approach. 4. Compare the model presented in I_SM with well-studied models for the same type of analog noise sources as the one employed by the TOE. 5. Verify that all mathematical steps and derivations supporting the Analog Stochastic Model are sound and correctly followed and explicitly identify any incorrect, missing, or unjustified elements.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.1 Analog Stochastic Model. It supports [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]].

## Relations
- Parent: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]]

## Incoming edges
- [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]] -> `evidenced_by`
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
