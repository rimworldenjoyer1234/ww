---
id: evidence-section-2-4-1-2-3-raw-entropy-estimation-method
title: EV_p044_2_4_1_2_3_raw_entropy_estimation_method_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 44
page_end: 45
section_refs:
  - 2.4.1.2.3 Raw Entropy Estimation Method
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
  - 2.4.1.2.3 Raw Entropy Estimation Method
---

# EV_p044_2_4_1_2_3_raw_entropy_estimation_method_001

## Evidence text
2.4.1.2.3 Raw Entropy Estimation Method - The TOE shall [PTRNG.05] generate raw random numbers that can be modeled by a Digital Stochastic Model 𝐷𝐷(𝑝𝑝1 , … , 𝑝𝑝𝑛𝑛 , 𝑞𝑞1 , … , 𝑞𝑞𝑚𝑚 ), from which a method to 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 derive a conservative lower bound, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , for the min-entropy per raw random number shall be defined, and which shall comply with the specific notes listed in the table below:

Raw Entropy Estimation Method CCN Class Notes Note 16 CCN-PTRNG Note 17

Table 5. Raw Entropy Estimation Method – Notes

Note 16 [Entropy Bound Formulation] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The min-entropy lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , shall be derived using either an explicit mathematical formulation or a clearly defined algorithmic procedure, and shall be consistent with the structure and assumptions of the Digital Stochastic Model. For example, if the model assumes statistical dependencies (e.g., Markovian or higher-order structures on the raw random numbers), it is expected to employ conditional formulations rather than expressions that assume independence. This lower bound formulation shall explicitly depend on the parameters of the model, including both the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 .

Note 17 [Entropy Bound Computation] 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 The computation method for the lower bound ℎ𝑟𝑟𝑟𝑟𝑟𝑟 shall be carried out either through analytical derivation or via stochastic simulation. In the latter case, the simulation method shall be clearly described and technically justified.

- The tester shall perform the following evaluation test:

CCN-PTRNG-MODEL/ModelEntropy Inputs

Verify, using I_SM, that: - From the Digital Stochastic Model, a method to derive a 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 conservative lower bound, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , for the min-entropy I_SM per raw random number has been defined. - The described method complies with the specific notes listed in Table 5.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.2.3 Raw Entropy Estimation Method. It supports [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]].

## Relations
- Parent: [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]]

## Incoming edges
- [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]] -> `evidenced_by`
- [[2.4.1.2.3_Raw_Entropy_Estimation_Method|2.4.1.2.3 Raw Entropy Estimation Method]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
