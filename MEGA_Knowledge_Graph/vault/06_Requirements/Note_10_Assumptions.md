---
id: note-10
title: "Note 10 [Assumptions]"
type: note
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
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Assumptions
  - Note 10
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 10 [Assumptions]

## Normative note
Note 10 [Assumptions]

All assumptions on which the model is built should be clearly listed. In particular: - Any assumption related to the random variables 𝑋𝑋𝑡𝑡 (e.g., 𝑋𝑋𝑡𝑡 are iid, are distributed according to 𝒟𝒟…). - Any assumption related to the knowledge that, under the Kerkhoff hypothesis, a potential attacker might have. Even in the case that the Analog Noise Source is based on a well-studied model from the literature, all assumptions shall be identified and a justification that the design of the analog noise source is consistent with them shall be provided.

- The tester shall perform the following evaluation test:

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
- Evidence: [[EV_p040_note_10_assumptions_001]]

## Evidence
- Pages 40 to 40: Note 10 [Assumptions] All assumptions on which the model is built should be clearly listed. In particular: - Any assumption related to the random variables 𝑋𝑋𝑡𝑡 (e.g., 𝑋𝑋𝑡𝑡 are iid, are distributed according to 𝒟𝒟…). - Any assumption related to the knowledge that, under the Kerkhoff hypothesis, a potential attacker might have. Even in the case that the Analog Noise Source is based on a well-studied model from the literature, all assumptions shall be identified and a justification that the design of the analog noise source is consistent with them shall be provided. - The tester shall perform...
- Evidence notes: [[EV_p040_note_10_assumptions_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p040_note_10_assumptions_001]]
- `part_of` -> [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]]

## Incoming edges
- [[CCN-PTRNG-MODEL_AnalogModel|CCN-PTRNG-MODEL/AnalogModel]] -> `constrained_by`
- [[PTRNG.03]] -> `constrained_by`
- [[2.4.1.2.1_Analog_Stochastic_Model|2.4.1.2.1 Analog Stochastic Model]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_3_Analog_Stochastic_Model_Notes|Table 3. Analog Stochastic Model – Notes]] -> `has_note`
- [[EV_p040_note_10_assumptions_001]] -> `references`
