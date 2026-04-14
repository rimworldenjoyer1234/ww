---
id: req-ptrng-08
title: PTRNG.08
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 49
page_end: 51
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.2 Physical Parameters Estimation
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-MODELVAL/ParameterEstimation
note_ids:
  - Note 23
  - Note 24
  - Note 25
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

# PTRNG.08

## Normative text
- The TOE shall [PTRNG.08] be based on a noise source for which the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 of the Analog Stochastic Model 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) have been experimentally estimated, and follow the specific notes listed in the table below: Parameter Estimation CCN Class Notes Note 19 Note 23 CCN-PTRNG Note 24 Note 25

Table 8. Parameter Estimation – Notes

Note 23 [Noise Component Separation]

The estimation of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall consider only the truly random noise components explicitly modeled in the Analog Stochastic Model. (see Note 9). Deterministic or highly correlated components shall be excluded from the estimation process. The separation of components during the estimation process shall be clearly described, and, where applicable, established methods from the literature (e.g., thermal jitter separation in ring oscillator-based noise sources) shall be referenced or technically justified.

Note 24 [Estimation Methods]

The physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall be experimentally estimated using technically justified methods. These may include: - External measurement techniques (e.g., oscilloscope-based signal capture) - Internal measurement techniques (e.g., signal monitoring within the device). - Inference from statistical test results from appropriate variables. The estimation process shall describe the employed measurement techniques, including devices, sensitivity, number of measurements per quantity as well as statistical techniques. The measurement errors associated with the estimated parameters shall be evaluated. The stability of the estimated parameters shall be assessed across the entire range of admissible environmental conditions (see Note 19). All methods and assumptions shall be clearly documented and justified. The estimation procedures shall be reproducible using the employed data, tools, and descriptions. Note 25 [Real Parameters]

Based on the employed parameter estimation procedures, the set 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 shall be established as the subset of 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 containing the physical parameter values that are expected to occur when the TOE is in operation across the entire admissible range of environmental conditions. It shall be verified that 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 ⊆ 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . In particular, the boundary between 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 and 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 shall be identified and it shall be demonstrated that no values within 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 fall outside 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . Note: Design parameters, which are fixed, shall also be considered.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.2 Physical Parameters Estimation. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]], [[CCN-PTRNG-MODELVAL]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]], [[CCN-PTRNG-MODELVAL]], [[CCN-PTRNG]], [[I_VAL]]
- Inputs: [[I_SM]], [[I_VAL]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]
- Standards: None recorded.
- Evidence: [[EV_p049_ptrng_08_001]]

## Evidence
- Pages 49 to 51: - The TOE shall [PTRNG.08] be based on a noise source for which the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 of the Analog Stochastic Model 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) have been experimentally estimated, and follow the specific notes listed in the table below: Parameter Estimation CCN Class Notes Note 19 Note 23 CCN-PTRNG Note 24 Note 25 Table 8. Parameter Estimation – Notes Note 23 [Noise Component Separation] The estimation of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall consider only the truly random noise components explicitly modeled in the Analog Stochastic Model. (see Note 9). Deterministic or h...
- Evidence notes: [[EV_p049_ptrng_08_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]]
- `constrained_by` -> [[Note_24_Estimation_Methods|Note 24 [Estimation Methods]]]
- `constrained_by` -> [[Note_25_Real_Parameters|Note 25 [Real Parameters]]]
- `evidenced_by` -> [[EV_p049_ptrng_08_001]]
- `part_of` -> [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]
- `part_of` -> [[CCN-PTRNG-MODELVAL]]
- `requires_input` -> [[I_SM]]
- `requires_input` -> [[I_VAL]]
- `validated_by` -> [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]]

## Incoming edges
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-MODELVAL]] -> `has_requirement`
- [[EV_p049_ptrng_08_001]] -> `references`
- [[Table_8_Parameter_Estimation_Notes|Table 8. Parameter Estimation – Notes]] -> `summarizes`
- [[I_VAL]] -> `supports`
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]] -> `validates`
