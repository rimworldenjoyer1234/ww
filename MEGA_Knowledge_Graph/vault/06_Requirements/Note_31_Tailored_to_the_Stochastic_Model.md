---
id: note-31
title: "Note 31 [Tailored to the Stochastic Model]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 56
page_end: 57
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.1 Online Test
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Note 31
  - Tailored to the Stochastic Model
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 31 [Tailored to the Stochastic Model]

## Normative note
Note 31 [Tailored to the Stochastic Model]

The Online Test shall be tailored to the stochastic model. This means that it shall be designed to detect whether the values of the stochastic model parameters (the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 , that should be fixed by design) are inside the set 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 while the TOE is in operation, or have deviated from it, thus generating non-tolerable entropy defects. In particular: - The null hypothesis shall state that stochastic model parameters values lie within 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . - The alternative hypothesis shall state that the stochastic model parameters values lie within 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 . - To decide between these hypotheses, the Online Test shall compute, for each window of 𝑚𝑚 consecutive raw random numbers, a test value 𝑐𝑐 = 𝜉𝜉(𝑟𝑟1 , … , 𝑟𝑟ₘ) using a test function 𝜉𝜉 specifically adjusted to the stochastic model. Note 31 [Tailored to the Stochastic Model] - The Online Test shall raise an alarm based on decision thresholds (cutoff values) defining the acceptance region for the test value.

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.1 Online Test.

## Relations
- Parent: [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]], [[CCN-PTRNG]], [[CCN-PTRNG-HEALTH]], [[Table_11_Online_Test_Notes|Table 11. Online Test – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p056_note_31_tailored_to_the_stochastic_model_001]]

## Evidence
- Pages 56 to 57: Note 31 [Tailored to the Stochastic Model] The Online Test shall be tailored to the stochastic model. This means that it shall be designed to detect whether the values of the stochastic model parameters (the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 , that should be fixed by design) are inside the set 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 while the TOE is in operation, or have deviated from it, thus generating non-tolerable entropy defects. In particular: - The null hypothesis shall state that stochastic model parameters values lie within 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . - The alternative hypothesis shal...
- Evidence notes: [[EV_p056_note_31_tailored_to_the_stochastic_model_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p056_note_31_tailored_to_the_stochastic_model_001]]
- `part_of` -> [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]]

## Incoming edges
- [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]] -> `constrained_by`
- [[PTRNG.12]] -> `constrained_by`
- [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-HEALTH]] -> `has_note`
- [[Table_11_Online_Test_Notes|Table 11. Online Test – Notes]] -> `has_note`
- [[EV_p056_note_31_tailored_to_the_stochastic_model_001]] -> `references`
