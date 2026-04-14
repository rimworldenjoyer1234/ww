---
id: test-ccn-ptrng-model-analogmodel
title: CCN-PTRNG-MODEL/AnalogModel
type: evaluation_test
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
task_ids:
  - CCN-PTRNG-MODEL
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# CCN-PTRNG-MODEL/AnalogModel

## Procedural description
CCN-PTRNG-MODEL/AnalogModel Inputs

Verify that I_SM includes a stochastic model for the analog noise source and assess its mathematical and logical consistency. To do so, the tester shall: 1. Verify that I_SM includes an Analog Stochastic Model that explicitly covers the analog noise source employed by the TOE. 2. Verify that I_SM complies with the specific notes provided in Table 3; in particular, the tester shall verify that the model meets the definition given in Note 9 and that each required item is explicitly identified. I_SM 3. Analyze whether the Analog Stochastic Model is based on previously studied models and whether it cites relevant state-of-the-art sources that support the appropriateness of the modeling approach. 4. Compare the model presented in I_SM with well-studied models for the same type of analog noise sources as the one employed by the TOE. 5. Verify that all mathematical steps and derivations supporting the Analog Stochastic Model are sound and correctly followed and explicitly identify any incorrect, missing, or unjustified elements.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.1 Analog Stochastic Model. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.03]]
- Inputs: [[I_SM]]
- Tasks: None recorded.
- Tests: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]], [[CCN-PTRNG-MODEL]]
- Standards: None recorded.
- Evidence: [[EV_p040_ccn_ptrng_model_analogmodel_001]]

## Evidence
- Pages 40 to 40: CCN-PTRNG-MODEL/AnalogModel Inputs Verify that I_SM includes a stochastic model for the analog noise source and assess its mathematical and logical consistency. To do so, the tester shall: 1. Verify that I_SM includes an Analog Stochastic Model that explicitly covers the analog noise source employed by the TOE. 2. Verify that I_SM complies with the specific notes provided in Table 3; in particular, the tester shall verify that the model meets the definition given in Note 9 and that each required item is explicitly identified. I_SM 3. Analyze whether the Analog Stochastic Model is based on p...
- Evidence notes: [[EV_p040_ccn_ptrng_model_analogmodel_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_10_Assumptions|Note 10 [Assumptions]]]
- `constrained_by` -> [[Note_07_Physical_Phenomenon|Note 7 [Physical Phenomenon]]]
- `constrained_by` -> [[Note_08_Deterministic_Noise|Note 8 [Deterministic Noise]]]
- `constrained_by` -> [[Note_09_Analog_Stochastic_Model_Definition|Note 9 [Analog Stochastic Model Definition]]]
- `evidenced_by` -> [[EV_p040_ccn_ptrng_model_analogmodel_001]]
- `part_of` -> [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]
- `requires_input` -> [[I_SM]]
- `validates` -> [[PTRNG.03]]

## Incoming edges
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `has_test`
- [[CCN-PTRNG-MODEL]] -> `has_test`
- [[EV_p040_ccn_ptrng_model_analogmodel_001]] -> `references`
- [[Table_3_Analog_Stochastic_Model_Notes|Table 3. Analog Stochastic Model – Notes]] -> `summarizes`
- [[PTRNG.03]] -> `validated_by`
