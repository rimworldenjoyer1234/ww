---
id: sp90a-mechanism-drbg-mechanism
title: DRBG Mechanism
type: mechanism
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 8
page_end: 8
section_refs:
  - 4 Terms and Definitions
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - mechanism
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# DRBG Mechanism

## Definition
Appendix C: (Informative) DRBG Mechanism Selection ................................. 88 C.1 Hash_DRBG .................................................................................................................... 88

## Role in Source Document
This mechanism is grounded in SP 800-90A Rev. 1 and traced to 4 Terms and Definitions.

## Relations
- Parent: None recorded.
- Children: [[DRBG_Mechanism_Boundary|DRBG Mechanism Boundary]], [[Distributed_DRBG_Mechanism_Sub-Boundary|Distributed DRBG Mechanism Sub-Boundary]], [[Generate_Function|Generate Function]], [[Health_Test_Function|Health Test Function]], [[Instantiate_Function|Instantiate Function]], [[Reseed_Function|Reseed Function]], [[Uninstantiate_Function|Uninstantiate Function]], [[09_Standards_and_References/SP_800-90A/Additional_Input|Additional Input]], [[Entropy_Input|Entropy Input]], [[Nonce]], [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]], [[CTR_DRBG]], [[HMAC_DRBG]], [[Hash_DRBG]], [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: [[09_Standards_and_References/SP_800-90A/Additional_Input|Additional Input]], [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]], [[Entropy_Input|Entropy Input]], [[Nonce]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p008_drbg_mechanism_001]]

## Evidence
- Pages 8 to 8: Appendix C: (Informative) DRBG Mechanism Selection ................................. 88 C.1 Hash_DRBG .................................................................................................................... 88
- Evidence notes: [[EV_90A_p008_drbg_mechanism_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p008_drbg_mechanism_001]]
- `has_boundary` -> [[DRBG_Mechanism_Boundary|DRBG Mechanism Boundary]]
- `has_boundary` -> [[Distributed_DRBG_Mechanism_Sub-Boundary|Distributed DRBG Mechanism Sub-Boundary]]
- `has_function` -> [[Generate_Function|Generate Function]]
- `has_function` -> [[Health_Test_Function|Health Test Function]]
- `has_function` -> [[Instantiate_Function|Instantiate Function]]
- `has_function` -> [[Reseed_Function|Reseed Function]]
- `has_function` -> [[Uninstantiate_Function|Uninstantiate Function]]
- `has_input` -> [[09_Standards_and_References/SP_800-90A/Additional_Input|Additional Input]]
- `has_input` -> [[Entropy_Input|Entropy Input]]
- `has_input` -> [[Nonce]]
- `has_input` -> [[09_Standards_and_References/SP_800-90A/Personalization_String|Personalization String]]
- `has_mechanism` -> [[CTR_DRBG]]
- `has_mechanism` -> [[HMAC_DRBG]]
- `has_mechanism` -> [[Hash_DRBG]]
- `has_state_component` -> [[09_Standards_and_References/SP_800-90A/Internal_State|Internal State]]

## Incoming edges
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `defines`
- [[EV_90A_p008_drbg_mechanism_001]] -> `references`
- [[Post-Processing_Component|Post-Processing Component]] -> `related_to`
- [[Figure_1_DRBG_Functional_Model|Figure 1. DRBG Functional Model]] -> `summarizes`
- [[Figure_3_DRBG_Mechanism_Functions_within_a_Single_Device|Figure 3. DRBG Mechanism Functions within a Single Device]] -> `summarizes`
- [[DRBG]] -> `uses`
