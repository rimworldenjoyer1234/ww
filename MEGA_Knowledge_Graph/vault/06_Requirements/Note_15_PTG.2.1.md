---
id: note-15
title: "Note 15 [PTG.2.1]"
type: note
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
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 15
  - PTG.2.1
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 15 [PTG.2.1]

## Normative note
Note 15 [PTG.2.1]

The TOE shall generate raw random numbers that can be viewed as realizations of a (time-local) stationary stochastic process 𝑅𝑅1 , 𝑅𝑅2 , … If the raw random numbers are not binary-valued but ℓ-bit vectors, it may be the case that the random variables that describe the random behavior of the ℓ-bit vectors are time-locally stationarily distributed, but not the individual bits. Thus, the Digital Stochastic Model shall ensure this requirement. Note: Time-local stationarity ([FCRNG] specific term) means that the raw (or auxiliary) random variables can be treated as stationary over short time intervals that are large compared to the sample sizes used in evaluation and Online Test, allowing approximate stationarity despite possible long-term non-stationarity.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.2 Digital Stochastic Model.

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[CCN-PTRNG]], [[CCN-PTRNG-MODEL]], [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p043_note_15_ptg_2_1_001]]

## Evidence
- Pages 43 to 43: Note 15 [PTG.2.1] The TOE shall generate raw random numbers that can be viewed as realizations of a (time-local) stationary stochastic process 𝑅𝑅1 , 𝑅𝑅2 , … If the raw random numbers are not binary-valued but ℓ-bit vectors, it may be the case that the random variables that describe the random behavior of the ℓ-bit vectors are time-locally stationarily distributed, but not the individual bits. Thus, the Digital Stochastic Model shall ensure this requirement. Note: Time-local stationarity ([FCRNG] specific term) means that the raw (or auxiliary) random variables can be treated as stationary o...
- Evidence notes: [[EV_p043_note_15_ptg_2_1_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p043_note_15_ptg_2_1_001]]
- `part_of` -> [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]]

## Incoming edges
- [[CCN-PTRNG-MODEL_DigitalModel|CCN-PTRNG-MODEL/DigitalModel]] -> `constrained_by`
- [[PTRNG.04]] -> `constrained_by`
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_4_Digital_Stochastic_Model_Notes|Table 4. Digital Stochastic Model – Notes]] -> `has_note`
- [[EV_p043_note_15_ptg_2_1_001]] -> `references`
