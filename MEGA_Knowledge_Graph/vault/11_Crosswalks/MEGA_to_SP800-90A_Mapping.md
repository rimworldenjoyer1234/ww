---
id: mega_to_sp800-90a_mapping
title: MEGA to SP 800-90A Mapping
type: crosswalk_note
source_document: MEGA / SP 800-90A Rev. 1
source_file: mega.pdf; NIST.SP.800-90Ar1.pdf
page_start: 1
page_end: 1
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - crosswalk
status: grounded
needs_review: false
explicit_relations_verified: true
---

# MEGA to SP 800-90A Mapping

## Scope
- MEGA anchor: [[MEGA]]
- SP 800-90A anchor: [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]

## Graph
```mermaid
graph TD
    MEGA["MEGA"] --> DRNG["CCN-DRNG / CCN-EDRNG"]
    A90["SP 800-90A"] --> DRBG["DRBG"]
    DRNG -. related .-> DRBG
```

## Documented Mappings
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `related_to` -> [[SP_800-90C|SP 800-90C]] | Evidence: None recorded.
- [[09_Standards_and_References/SP_800-90A|SP 800-90A]] -> `references` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] | Evidence: None recorded.
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `references` -> [[09_Standards_and_References/SP_800-90A|SP 800-90A]] | Evidence: None recorded.
- [[I_90A]] -> `references` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] | Evidence: [[EV_p099_i_90a_001]], [[EV_90A_p001_sp_800_90a_001]]
- [[CCN-DRNG]] -> `related_to` -> [[DRBG]] | Evidence: [[EV_p097_ccn_drng_001]], [[EV_90A_p008_drbg_001]]
- [[CCN-EDRNG]] -> `related_to` -> [[DRBG]] | Evidence: [[EV_p116_ccn_edrng_001]], [[EV_90A_p008_drbg_001]]
- [[03_Concepts/Seed_Material|Seed Material]] -> `related_to` -> [[09_Standards_and_References/SP_800-90A/Seed|Seed]] | Evidence: [[EV_p021_seed_material_001]], [[EV_90A_p008_seed_001]]
- [[03_Concepts/Seed_Material|Seed Material]] -> `related_to` -> [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]] | Evidence: [[EV_p021_seed_material_001]], [[EV_90A_p027_seed_material_001]]
- [[03_Concepts/Additional_Input|Additional Input]] -> `maps_to` -> [[09_Standards_and_References/SP_800-90A/Additional_Input|Additional Input]] | Evidence: [[EV_p011_additional_input_001]], [[EV_90A_p020_additional_input_001]]
- [[Forward_Secrecy|Forward Secrecy]] -> `related_to` -> [[Prediction_Resistance|Prediction Resistance]] | Evidence: [[EV_p014_forward_secrecy_001]], [[EV_90A_p012_prediction_resistance_001]]
- [[Backward_Secrecy|Backward Secrecy]] -> `related_to` -> [[Backtracking_Resistance|Backtracking Resistance]] | Evidence: [[EV_p011_backward_secrecy_001]], [[EV_90A_p012_backtracking_resistance_001]]
- [[Post-Processing_Component|Post-Processing Component]] -> `related_to` -> [[DRBG_Mechanism|DRBG Mechanism]] | Evidence: [[EV_p009_post_processing_component_001]], [[EV_90A_p008_drbg_mechanism_001]]
- [[State_Transition_Function|State Transition Function]] -> `related_to` -> [[Generate_Function|Generate Function]] | Evidence: [[EV_p022_state_transition_function_001]], [[EV_90A_p008_generate_function_001]]
- [[Output_Function|Output Function]] -> `related_to` -> [[Generate_Function|Generate Function]] | Evidence: [[EV_p019_output_function_001]], [[EV_90A_p008_generate_function_001]]
- [[CCN-DRNG-ALGORITHMIC]] -> `maps_to` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] | Evidence: [[EV_p100_ccn_drng_algorithmic_001]], [[EV_90A_p001_sp_800_90a_001]]
- [[CCN-EDRNG-ALGORITHMIC]] -> `maps_to` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] | Evidence: [[EV_p118_ccn_edrng_algorithmic_001]], [[EV_90A_p001_sp_800_90a_001]]

## Documented Distinctions
- MEGA forward secrecy is not silently merged with SP 800-90A prediction resistance.
- MEGA backward secrecy is not silently merged with SP 800-90A backtracking resistance.

## Evidence
- [[EV_p099_i_90a_001]], [[EV_90A_p001_sp_800_90a_001]], [[EV_p097_ccn_drng_001]], [[EV_90A_p008_drbg_001]], [[EV_p116_ccn_edrng_001]], [[EV_p021_seed_material_001]], [[EV_90A_p008_seed_001]], [[EV_90A_p027_seed_material_001]], [[EV_p011_additional_input_001]], [[EV_90A_p020_additional_input_001]], [[EV_p014_forward_secrecy_001]], [[EV_90A_p012_prediction_resistance_001]], [[EV_p011_backward_secrecy_001]], [[EV_90A_p012_backtracking_resistance_001]], [[EV_p009_post_processing_component_001]], [[EV_90A_p008_drbg_mechanism_001]], [[EV_p022_state_transition_function_001]], [[EV_90A_p008_generate_function_001]], [[EV_p019_output_function_001]], [[EV_p100_ccn_drng_algorithmic_001]], [[EV_p118_ccn_edrng_algorithmic_001]]
