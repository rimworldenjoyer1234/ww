---
id: test-ccn-ptrng-model-digitalmodel
title: CCN-PTRNG-MODEL/DigitalModel
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 43
page_end: 43
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.2 Digital Stochastic Model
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

# CCN-PTRNG-MODEL/DigitalModel

## Procedural description
CCN-PTRNG-MODEL/DigitalModel Inputs

Examine the Digital Stochastic Model I_SM and assess whether it provides a mathematically and logically consistent description of the raw random number generation process, in accordance with I_SM the formal definition and specific notes above. To do so, the tester shall:

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.2 Digital Stochastic Model. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.04]]
- Inputs: [[I_SM]]
- Tasks: None recorded.
- Tests: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[CCN-PTRNG-MODEL]]
- Standards: None recorded.
- Evidence: [[EV_p043_ccn_ptrng_model_digitalmodel_001]]

## Evidence
- Pages 43 to 43: CCN-PTRNG-MODEL/DigitalModel Inputs Examine the Digital Stochastic Model I_SM and assess whether it provides a mathematically and logically consistent description of the raw random number generation process, in accordance with I_SM the formal definition and specific notes above. To do so, the tester shall:
- Evidence notes: [[EV_p043_ccn_ptrng_model_digitalmodel_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_11_Digitization_Function|Note 11 [Digitization Function]]]
- `constrained_by` -> [[Note_12_Digital_Stochastic_Model_Definition|Note 12 [Digital Stochastic Model Definition]]]
- `constrained_by` -> [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]]
- `constrained_by` -> [[Note_14_Avoiding_Post-Processing|Note 14 [Avoiding Post-Processing]]]
- `constrained_by` -> [[Note_15_PTG.2.1|Note 15 [PTG.2.1]]]
- `evidenced_by` -> [[EV_p043_ccn_ptrng_model_digitalmodel_001]]
- `part_of` -> [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]
- `requires_input` -> [[I_SM]]
- `validates` -> [[PTRNG.04]]

## Incoming edges
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `has_test`
- [[CCN-PTRNG-MODEL]] -> `has_test`
- [[EV_p043_ccn_ptrng_model_digitalmodel_001]] -> `references`
- [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]] -> `summarizes`
- [[PTRNG.04]] -> `validated_by`
