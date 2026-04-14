---
id: inputs_seeding_and_state_crosswalk
title: "Inputs, Seeding and State Crosswalk"
type: crosswalk_note
source_document: MEGA / SP 800-90A Rev. 1 / SP 800-90B
source_file: mega.pdf; NIST.SP.800-90Ar1.pdf; NIST.SP.800-90B.pdf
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

# Inputs, Seeding and State Crosswalk

## Scope
- Tracks entropy input, seed material, additional input, state, and randomness-source concepts across the documents.

## Documented Mappings
- [[I_90A]] -> `references` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] | Evidence: [[EV_p099_i_90a_001]], [[EV_90A_p001_sp_800_90a_001]]
- [[03_Concepts/Seed_Material|Seed Material]] -> `related_to` -> [[09_Standards_and_References/SP_800-90A/Seed|Seed]] | Evidence: [[EV_p021_seed_material_001]], [[EV_90A_p008_seed_001]]
- [[03_Concepts/Seed_Material|Seed Material]] -> `related_to` -> [[09_Standards_and_References/SP_800-90A/Seed_Material|Seed Material]] | Evidence: [[EV_p021_seed_material_001]], [[EV_90A_p027_seed_material_001]]
- [[03_Concepts/Additional_Input|Additional Input]] -> `maps_to` -> [[09_Standards_and_References/SP_800-90A/Additional_Input|Additional Input]] | Evidence: [[EV_p011_additional_input_001]], [[EV_90A_p020_additional_input_001]]
- [[Randomness_Source|Randomness Source]] -> `maps_to` -> [[SP800-90B_Entropy_source|Entropy source]] | Evidence: [[EV_90A_p010_randomness_source_001]], [[EV_sp80090b_p008_entropy_source_001]]
- [[Entropy_Input|Entropy Input]] -> `depends_on` -> [[SP800-90B_Entropy_Source_Output|Entropy Source Output]] | Evidence: [[EV_90A_p013_entropy_input_001]], [[EV_sp80090b_p014_entropy_source_output_001]]
- [[09_Standards_and_References/SP_800-90A/Fresh_Entropy|Fresh Entropy]] -> `related_to` -> [[SP800-90B_Entropy_Source_Output|Entropy Source Output]] | Evidence: [[EV_90A_p013_fresh_entropy_001]], [[EV_sp80090b_p014_entropy_source_output_001]]

## Documented Distinctions
- SP 800-90A entropy input is not merged with SP 800-90B raw data; the crosswalk uses entropy-source output instead.

## Evidence
- [[EV_p099_i_90a_001]], [[EV_90A_p001_sp_800_90a_001]], [[EV_p021_seed_material_001]], [[EV_90A_p008_seed_001]], [[EV_90A_p027_seed_material_001]], [[EV_p011_additional_input_001]], [[EV_90A_p020_additional_input_001]], [[EV_90A_p010_randomness_source_001]], [[EV_sp80090b_p008_entropy_source_001]], [[EV_90A_p013_entropy_input_001]], [[EV_sp80090b_p014_entropy_source_output_001]], [[EV_90A_p013_fresh_entropy_001]]
