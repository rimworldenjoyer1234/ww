---
id: note-08
title: "Note 8 [Deterministic Noise]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 39
page_end: 39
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
aliases:
  - Deterministic Noise
  - Note 8
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 8 [Deterministic Noise]

## Normative note
Note 8 [Deterministic Noise]

The final aim of the Stochastic Model is to provide an entropy lower bound based only on the truly random, well-characterized noise components. Thus, global deterministic or highly correlated contributions that do not add unpredictability—or for which no solid stochastic modelling exists in literature—shall be excluded from the model. As an example, in ring oscillator-based noise sources, only the thermal noise component of the jitter is known to be physically justified and modeled in the literature.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.1 Analog Stochastic Model.

## Relations
- Parent: [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]], [[CCN-PTRNG]], [[CCN-PTRNG-MODEL]], [[Table_3_Analog_Stochastic_Model_Notes|Table 3. Analog Stochastic Model – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p039_note_8_deterministic_noise_001]]

## Evidence
- Pages 39 to 39: Note 8 [Deterministic Noise] The final aim of the Stochastic Model is to provide an entropy lower bound based only on the truly random, well-characterized noise components. Thus, global deterministic or highly correlated contributions that do not add unpredictability—or for which no solid stochastic modelling exists in literature—shall be excluded from the model. As an example, in ring oscillator-based noise sources, only the thermal noise component of the jitter is known to be physically justified and modeled in the literature.
- Evidence notes: [[EV_p039_note_8_deterministic_noise_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p039_note_8_deterministic_noise_001]]
- `part_of` -> [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]

## Incoming edges
- [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]] -> `constrained_by`
- [[PTRNG.03]] -> `constrained_by`
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_3_Analog_Stochastic_Model_Notes|Table 3. Analog Stochastic Model – Notes]] -> `has_note`
- [[EV_p039_note_8_deterministic_noise_001]] -> `references`
