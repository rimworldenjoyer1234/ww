---
id: evidence-section-2-4-1-2-4-parameter-sets-definition
title: EV_p046_2_4_1_2_4_parameter_sets_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 46
page_end: 47
section_refs:
  - 2.4.1.2.4 Parameter Sets Definition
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
  - 2.4.1.2.4 Parameter Sets Definition
---

# EV_p046_2_4_1_2_4_parameter_sets_definition_001

## Evidence text
2.4.1.2.4 Parameter Sets Definition - The TOE shall [PTRNG.06]: - Be accompanied by the definition of the sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 , where 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 contains all the values of the digital Stochastic Model parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 for which the-min entropy per internal random number bit is greater or equal to 0.98 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 is its complement. - Comply with the specific note listed in the table below:

Parameter Sets Definition CCN Class Notes CCN-PTRNG Note 18

Table 6. Parameter Sets Definition – Notes

Note 18 [Good Parameters]

The sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 shall be defined by the following (or an equivalent) procedure: 1. Instantiate the Digital Stochastic Model with concrete values of the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and with the fixed values for the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 .

2. Apply the method discussed in section 2.3.1.2.4 Raw Entropy 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 Estimation Method, to derive ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . 3. Use the post-processing characterization compliant to requirements in section 2.4.1.4.1 Internal Random Numbers Entropy to obtain ℎ𝑖𝑖𝑖𝑖𝑖𝑖 . 4. Check if ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98. Then, 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 is defined as the set of physical and design parameters for which ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98. The set 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 is its complement. Since the design parameters are fixed for a given implementation, 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 shall be defined as a subset of 𝑅𝑅 𝑛𝑛 , where n is the number of different physical parameters employed by the stochastic modeling.

- The tester shall perform the following evaluation test:

CCN-PTRNG-MODEL/ParameterSets Inputs

Verify, using I_SM, that: I_SM - The sets 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 are properly established. I_IRN - The TOE complies with the specific note listed in Table 6. I_HEALTH CCN-PTRNG-MODEL/ParameterSets Inputs Verify the consistency with the references to these sets and the employed methods in I_IRN and I_HEALTH.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.2.4 Parameter Sets Definition. It supports [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]].

## Relations
- Parent: [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]]

## Incoming edges
- [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]] -> `evidenced_by`
- [[2.4.1.2.4_Parameter_Sets_Definition|2.4.1.2.4 Parameter Sets Definition]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
