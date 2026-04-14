---
id: note-23
title: "Note 23 [Noise Component Separation]"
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
  - Noise Component Separation
  - Note 23
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 23 [Noise Component Separation]

## Normative note
Note 23 [Noise Component Separation]

The estimation of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall consider only the truly random noise components explicitly modeled in the Analog Stochastic Model. (see Note 9). Deterministic or highly correlated components shall be excluded from the estimation process. The separation of components during the estimation process shall be clearly described, and, where applicable, established methods from the literature (e.g., thermal jitter separation in ring oscillator-based noise sources) shall be referenced or technically justified.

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
- Evidence: [[EV_p050_note_23_noise_component_separation_001]]

## Evidence
- Pages 50 to 50: Note 23 [Noise Component Separation] The estimation of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall consider only the truly random noise components explicitly modeled in the Analog Stochastic Model. (see Note 9). Deterministic or highly correlated components shall be excluded from the estimation process. The separation of components during the estimation process shall be clearly described, and, where applicable, established methods from the literature (e.g., thermal jitter separation in ring oscillator-based noise sources) shall be referenced or technically justified.
- Evidence notes: [[EV_p050_note_23_noise_component_separation_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p050_note_23_noise_component_separation_001]]
- `part_of` -> [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]]

## Incoming edges
- [[CCN-PTRNG-MODELVAL_ParameterEstimation|CCN-PTRNG-MODELVAL/ParameterEstimation]] -> `constrained_by`
- [[PTRNG.08]] -> `constrained_by`
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODELVAL]] -> `has_note`
- [[Table_8_Parameter_Estimation_Notes|Table 8. Parameter Estimation – Notes]] -> `has_note`
- [[EV_p050_note_23_noise_component_separation_001]] -> `references`
