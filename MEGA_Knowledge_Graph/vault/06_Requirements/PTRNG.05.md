---
id: req-ptrng-05
title: PTRNG.05
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 44
page_end: 45
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.3 Raw Entropy Estimation Method
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-MODEL/ModelEntropy
note_ids:
  - Note 16
  - Note 17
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

# PTRNG.05

## Normative text
- The TOE shall [PTRNG.05] generate raw random numbers that can be modeled by a Digital Stochastic Model 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ), from which a method to 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 derive a conservative lower bound, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , for the min-entropy per raw random number shall be defined, and which shall comply with the specific notes listed in the table below:

Raw Entropy Estimation Method CCN Class Notes Note 16 CCN-PTRNG Note 17

Table 5. Raw Entropy Estimation Method – Notes

Note 16 [Entropy Bound Formulation] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , shall be derived using either an explicit mathematical formulation or a clearly defined algorithmic procedure, and shall be consistent with the structure and assumptions of the Digital Stochastic Model. For example, if the model assumes statistical dependencies (e.g., Markovian or higher-order structures on the raw random numbers), it is expected to employ conditional formulations rather than expressions that assume independence. This lower bound formulation shall explicitly depend on the parameters of the model, including both the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 .

Note 17 [Entropy Bound Computation] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The computation method for the lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 shall be carried out either through analytical derivation or via stochastic simulation. In the latter case, the simulation method shall be clearly described and technically justified.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.3 Raw Entropy Estimation Method. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG]], [[I_SM]]
- Inputs: [[I_SM]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]]
- Standards: None recorded.
- Evidence: [[EV_p044_ptrng_05_001]]

## Evidence
- Pages 44 to 45: - The TOE shall [PTRNG.05] generate raw random numbers that can be modeled by a Digital Stochastic Model 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ), from which a method to 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 derive a conservative lower bound, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , for the min-entropy per raw random number shall be defined, and which shall comply with the specific notes listed in the table below: Raw Entropy Estimation Method CCN Class Notes Note 16 CCN-PTRNG Note 17 Table 5. Raw Entropy Estimation Method – Notes Note 16 [Entropy Bound Formulation] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , shall be derived using either an expl...
- Evidence notes: [[EV_p044_ptrng_05_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_16_Entropy_Bound_Formulation|Note 16 [Entropy Bound Formulation]]]
- `constrained_by` -> [[Note_17_Entropy_Bound_Computation|Note 17 [Entropy Bound Computation]]]
- `evidenced_by` -> [[EV_p044_ptrng_05_001]]
- `part_of` -> [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]]
- `part_of` -> [[CCN-PTRNG-MODEL]]
- `requires_input` -> [[I_SM]]
- `validated_by` -> [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]]

## Incoming edges
- [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-MODEL]] -> `has_requirement`
- [[EV_p044_ptrng_05_001]] -> `references`
- [[Table_5_Raw_Entropy_Estimation_Method_Notes|Table 5. Raw Entropy Estimation Method – Notes]] -> `summarizes`
- [[I_SM]] -> `supports`
- [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]] -> `validates`
