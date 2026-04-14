---
id: req-ptrng-06
title: PTRNG.06
type: requirement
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
test_ids:
  - CCN-PTRNG-MODEL/ParameterSets
note_ids:
  - Note 18
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# PTRNG.06

## Normative text
- The TOE shall [PTRNG.06]: - Be accompanied by the definition of the sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 , where 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 contains all the values of the digital Stochastic Model parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 for which the-min entropy per internal random number bit is greater or equal to 0.98 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 is its complement. - Comply with the specific note listed in the table below:

Parameter Sets Definition CCN Class Notes CCN-PTRNG Note 18

Table 6. Parameter Sets Definition – Notes

Note 18 [Good Parameters]

The sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 shall be defined by the following (or an equivalent) procedure: 1. Instantiate the Digital Stochastic Model with concrete values of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and with the fixed values for the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 .

2. Apply the method discussed in section 2.3.1.2.4 Raw Entropy 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 Estimation Method, to derive ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . 3. Use the post-processing characterization compliant to requirements in section 2.4.1.4.1 Internal Random Numbers Entropy to obtain ℎ𝑖𝑖𝑖𝑖𝑖𝑖 . 4. Check if ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98. Then, 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 is defined as the set of physical and design parameters for which ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98. The set 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 is its complement. Since the design parameters are fixed for a given implementation, 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 shall be defined as a subset of 𝑅𝑅 𝑛𝑛 , where n is the number of different physical parameters employed by the stochastic modeling.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.4 Parameter Sets Definition. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]], [[CCN-PTRNG-MODEL]], [[CCN-PTRNG]], [[I_SM]]
- Inputs: [[I_HEALTH]], [[I_IRN]], [[I_SM]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]]
- Standards: None recorded.
- Evidence: [[EV_p046_ptrng_06_001]]

## Evidence
- Pages 46 to 46: - The TOE shall [PTRNG.06]: - Be accompanied by the definition of the sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 , where 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 contains all the values of the digital Stochastic Model parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 for which the-min entropy per internal random number bit is greater or equal to 0.98 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 is its complement. - Comply with the specific note listed in the table below: Parameter Sets Definition CCN Class Notes CCN-PTRNG Note 18 Table 6. Parameter Sets Definition – Notes Note 18 [Good Parameters] The sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 shall be defined by the following (or an...
- Evidence notes: [[EV_p046_ptrng_06_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_18_Good_Parameters|Note 18 [Good Parameters]]]
- `evidenced_by` -> [[EV_p046_ptrng_06_001]]
- `part_of` -> [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]]
- `part_of` -> [[CCN-PTRNG-MODEL]]
- `requires_input` -> [[I_HEALTH]]
- `requires_input` -> [[I_IRN]]
- `requires_input` -> [[I_SM]]
- `validated_by` -> [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]]

## Incoming edges
- [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-MODEL]] -> `has_requirement`
- [[EV_p046_ptrng_06_001]] -> `references`
- [[Table_6_Parameter_Sets_Definition_Notes|Table 6. Parameter Sets Definition – Notes]] -> `summarizes`
- [[I_SM]] -> `supports`
- [[CCN-PTRNG-MODEL_ParameterSets|CCN-PTRNG-MODEL/ParameterSets]] -> `validates`
