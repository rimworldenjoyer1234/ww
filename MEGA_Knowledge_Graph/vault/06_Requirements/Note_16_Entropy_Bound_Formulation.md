---
id: note-16
title: "Note 16 [Entropy Bound Formulation]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 45
page_end: 45
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.3 Raw Entropy Estimation Method
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Entropy Bound Formulation
  - Note 16
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 16 [Entropy Bound Formulation]

## Normative note
Note 16 [Entropy Bound Formulation] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , shall be derived using either an explicit mathematical formulation or a clearly defined algorithmic procedure, and shall be consistent with the structure and assumptions of the Digital Stochastic Model. For example, if the model assumes statistical dependencies (e.g., Markovian or higher-order structures on the raw random numbers), it is expected to employ conditional formulations rather than expressions that assume independence. This lower bound formulation shall explicitly depend on the parameters of the model, including both the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 .

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.3 Raw Entropy Estimation Method.

## Relations
- Parent: [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]], [[CCN-PTRNG]], [[CCN-PTRNG-MODEL]], [[Table_5_Raw_Entropy_Estimation_Method_Notes|Table 5. Raw Entropy Estimation Method – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p045_note_16_entropy_bound_formulation_001]]

## Evidence
- Pages 45 to 45: Note 16 [Entropy Bound Formulation] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , shall be derived using either an explicit mathematical formulation or a clearly defined algorithmic procedure, and shall be consistent with the structure and assumptions of the Digital Stochastic Model. For example, if the model assumes statistical dependencies (e.g., Markovian or higher-order structures on the raw random numbers), it is expected to employ conditional formulations rather than expressions that assume independence. This lower bound formulation shall explicitly depend on the parameters of the...
- Evidence notes: [[EV_p045_note_16_entropy_bound_formulation_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p045_note_16_entropy_bound_formulation_001]]
- `part_of` -> [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]]

## Incoming edges
- [[CCN-PTRNG-MODEL_ModelEntropy|CCN-PTRNG-MODEL/ModelEntropy]] -> `constrained_by`
- [[PTRNG.05]] -> `constrained_by`
- [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_5_Raw_Entropy_Estimation_Method_Notes|Table 5. Raw Entropy Estimation Method – Notes]] -> `has_note`
- [[EV_p045_note_16_entropy_bound_formulation_001]] -> `references`
