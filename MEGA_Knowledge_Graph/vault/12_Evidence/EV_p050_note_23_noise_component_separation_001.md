---
id: evidence-note-23
title: EV_p050_note_23_noise_component_separation_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 23 [Noise Component Separation]"
---

# EV_p050_note_23_noise_component_separation_001

## Evidence text
Note 23 [Noise Component Separation]

The estimation of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 shall consider only the truly random noise components explicitly modeled in the Analog Stochastic Model. (see Note 9). Deterministic or highly correlated components shall be excluded from the estimation process. The separation of components during the estimation process shall be clearly described, and, where applicable, established methods from the literature (e.g., thermal jitter separation in ring oscillator-based noise sources) shall be referenced or technically justified.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.3 STOCHASTIC MODEL VALIDATION, 2.4.1.3.2 Physical Parameters Estimation. It supports [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]].

## Relations
- Parent: [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]]

## Incoming edges
- [[Note_23_Noise_Component_Separation|Note 23 [Noise Component Separation]]] -> `evidenced_by`
- [[2.4.1.3.2_Physical_Parameters_Estimation|2.4.1.3.2 Physical Parameters Estimation]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
