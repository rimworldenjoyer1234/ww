---
id: note-24
title: "Note 24 [Estimation Methods]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 50
page_end: 50
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.3 STOCHASTIC MODEL VALIDATION
  - 2.4.1.3.2 Physical Parameters Estimation
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Estimation Methods
  - Note 24
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 24 [Estimation Methods]

## Normative note
Note 24 [Estimation Methods]

The physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall be experimentally estimated using technically justified methods. These may include: - External measurement techniques (e.g., oscilloscope-based signal capture) - Internal measurement techniques (e.g., signal monitoring within the device). - Inference from statistical test results from appropriate variables. The estimation process shall describe the employed measurement techniques, including devices, sensitivity, number of measurements per quantity as well as statistical techniques. The measurement errors associated with the estimated parameters shall be evaluated. The stability of the estimated parameters shall be assessed across the entire range of admissible environmental conditions (see Note 19). All methods and assumptions shall be clearly documented and justified. The estimation procedures shall be reproducible using the employed data, tools, and descriptions.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.2 Physical Parameters Estimation.

## Relations
- Parent: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]], [[CCN-PTRNG]], [[CCN-PTRNG-MODELVAL]], [[Table_8_Parameter_Estimation_Notes|Table 8. Parameter Estimation – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p050_note_24_estimation_methods_001]]

## Evidence
- Pages 50 to 50: Note 24 [Estimation Methods] The physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall be experimentally estimated using technically justified methods. These may include: - External measurement techniques (e.g., oscilloscope-based signal capture) - Internal measurement techniques (e.g., signal monitoring within the device). - Inference from statistical test results from appropriate variables. The estimation process shall describe the employed measurement techniques, including devices, sensitivity, number of measurements per quantity as well as statistical techniques. The measurement errors associated wit...
- Evidence notes: [[EV_p050_note_24_estimation_methods_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p050_note_24_estimation_methods_001]]
- `part_of` -> [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]] -> `constrained_by`
- [[PTRNG.08]] -> `constrained_by`
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODELVAL]] -> `has_note`
- [[Table_8_Parameter_Estimation_Notes|Table 8. Parameter Estimation – Notes]] -> `has_note`
- [[EV_p050_note_24_estimation_methods_001]] -> `references`
