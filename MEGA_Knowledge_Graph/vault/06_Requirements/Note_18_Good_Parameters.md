---
id: note-18
title: "Note 18 [Good Parameters]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 46
page_end: 46
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.4 Parameter Sets Definition
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Good Parameters
  - Note 18
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 18 [Good Parameters]

## Normative note
Note 18 [Good Parameters]

The sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 shall be defined by the following (or an equivalent) procedure: 1. Instantiate the Digital Stochastic Model with concrete values of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and with the fixed values for the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 .

2. Apply the method discussed in section 2.3.1.2.4 Raw Entropy 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 Estimation Method, to derive ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . 3. Use the post-processing characterization compliant to requirements in section 2.4.1.4.1 Internal Random Numbers Entropy to obtain ℎ𝑖𝑖𝑖𝑖𝑖𝑖 . 4. Check if ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98. Then, 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 is defined as the set of physical and design parameters for which ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98. The set 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 is its complement. Since the design parameters are fixed for a given implementation, 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 shall be defined as a subset of 𝑅𝑅 𝑛𝑛 , where n is the number of different physical parameters employed by the stochastic modeling.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.4 Parameter Sets Definition.

## Relations
- Parent: [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]], [[CCN-PTRNG]], [[CCN-PTRNG-MODEL]], [[Table_6_Parameter_Sets_Definition_Notes|Table 6. Parameter Sets Definition – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p046_note_18_good_parameters_001]]

## Evidence
- Pages 46 to 46: Note 18 [Good Parameters] The sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 shall be defined by the following (or an equivalent) procedure: 1. Instantiate the Digital Stochastic Model with concrete values of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and with the fixed values for the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 . 2. Apply the method discussed in section 2.3.1.2.4 Raw Entropy 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 Estimation Method, to derive ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . 3. Use the post-processing characterization compliant to requirements in section 2.4.1.4.1 Internal Random Numbers Entropy to obtain ℎ𝑖𝑖𝑖𝑖𝑖𝑖 . 4. Check if ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98. Then, 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔...
- Evidence notes: [[EV_p046_note_18_good_parameters_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p046_note_18_good_parameters_001]]
- `part_of` -> [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]]

## Incoming edges
- [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]] -> `constrained_by`
- [[PTRNG.06]] -> `constrained_by`
- [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-MODEL]] -> `has_note`
- [[Table_6_Parameter_Sets_Definition_Notes|Table 6. Parameter Sets Definition – Notes]] -> `has_note`
- [[EV_p046_note_18_good_parameters_001]] -> `references`
