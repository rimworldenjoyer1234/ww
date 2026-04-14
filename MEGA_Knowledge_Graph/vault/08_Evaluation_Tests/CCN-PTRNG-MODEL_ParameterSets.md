---
id: test-ccn-ptrng-model-parametersets
title: CCN-PTRNG-MODEL/ParameterSets
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 46
page_end: 46
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.4 Parameter Sets Definition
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

# CCN-PTRNG-MODEL/ParameterSets

## Procedural description
CCN-PTRNG-MODEL/ParameterSets Inputs

Verify, using I_SM, that: I_SM - The sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 are properly established. I_IRN - The TOE complies with the specific note listed in Table 6. I_HEALTH

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.4 Parameter Sets Definition. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[PTRNG.06]]
- Inputs: [[I_HEALTH]], [[I_IRN]], [[I_SM]]
- Tasks: None recorded.
- Tests: [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]], [[CCN-PTRNG-MODEL]]
- Standards: None recorded.
- Evidence: [[EV_p046_ccn_ptrng_model_parametersets_001]]

## Evidence
- Pages 46 to 46: CCN-PTRNG-MODEL/ParameterSets Inputs Verify, using I_SM, that: I_SM - The sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 are properly established. I_IRN - The TOE complies with the specific note listed in Table 6. I_HEALTH
- Evidence notes: [[EV_p046_ccn_ptrng_model_parametersets_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_18_Good_Parameters|Note 18 [Good Parameters]]]
- `evidenced_by` -> [[EV_p046_ccn_ptrng_model_parametersets_001]]
- `part_of` -> [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]]
- `requires_input` -> [[I_HEALTH]]
- `requires_input` -> [[I_IRN]]
- `requires_input` -> [[I_SM]]
- `validates` -> [[PTRNG.06]]

## Incoming edges
- [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]] -> `has_test`
- [[CCN-PTRNG-MODEL]] -> `has_test`
- [[EV_p046_ccn_ptrng_model_parametersets_001]] -> `references`
- [[Table_6_Parameter_Sets_Definition_Notes|Table 6. Parameter Sets Definition – Notes]] -> `summarizes`
- [[PTRNG.06]] -> `validated_by`
