---
id: evidence-section-2-4-1-3-2-physical-parameters-estimation
title: EV_p049_2_4_1_3_2_physical_parameters_estimation_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 49
page_end: 51
section_refs:
  - 2.4.1.3.2 Physical Parameters Estimation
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
  - 2.4.1.3.2 Physical Parameters Estimation
---

# EV_p049_2_4_1_3_2_physical_parameters_estimation_001

## Evidence text
2.4.1.3.2 Physical Parameters Estimation 195. To ensure consistency between the Analog Stochastic Model and the physical implementation, the model shall be instantiable using values obtained from the TOE itself. To this end: - The TOE shall [PTRNG.08] be based on a noise source for which the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 of the Analog Stochastic Model 𝑀𝑀(𝑡𝑡, 𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 ) have been experimentally estimated, and follow the specific notes listed in the table below: Parameter Estimation CCN Class Notes Note 19 Note 23 CCN-PTRNG Note 24 Note 25

Table 8. Parameter Estimation – Notes

Note 23 [Noise Component Separation]

The estimation of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall consider only the truly random noise components explicitly modeled in the Analog Stochastic Model. (see Note 9). Deterministic or highly correlated components shall be excluded from the estimation process. The separation of components during the estimation process shall be clearly described, and, where applicable, established methods from the literature (e.g., thermal jitter separation in ring oscillator-based noise sources) shall be referenced or technically justified.

Note 24 [Estimation Methods]

The physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall be experimentally estimated using technically justified methods. These may include: - External measurement techniques (e.g., oscilloscope-based signal capture) - Internal measurement techniques (e.g., signal monitoring within the device). - Inference from statistical test results from appropriate variables. The estimation process shall describe the employed measurement techniques, including devices, sensitivity, number of measurements per quantity as well as statistical techniques. The measurement errors associated with the estimated parameters shall be evaluated. The stability of the estimated parameters shall be assessed across the entire range of admissible environmental conditions (see Note 19). All methods and assumptions shall be clearly do

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.3.2 Physical Parameters Estimation. It supports [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]].

## Relations
- Parent: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]

## Incoming edges
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `evidenced_by`
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
