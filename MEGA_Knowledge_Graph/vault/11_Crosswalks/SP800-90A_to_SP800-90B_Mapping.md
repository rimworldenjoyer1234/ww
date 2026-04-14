---
id: sp800-90a_to_sp800-90b_mapping
title: SP 800-90A to SP 800-90B Mapping
type: crosswalk_note
source_document: SP 800-90A Rev. 1 / SP 800-90B
source_file: NIST.SP.800-90Ar1.pdf; NIST.SP.800-90B.pdf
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

# SP 800-90A to SP 800-90B Mapping

## Scope
- SP 800-90A anchor: [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- SP 800-90B anchor: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]

## Graph
```mermaid
graph TD
    A90["SP 800-90A"] --> RS["Randomness Source"]
    B90["SP 800-90B"] --> ES["Entropy Source"]
    RS -. maps_to .-> ES
```

## Documented Mappings
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `related_to` -> [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] | Evidence: None recorded.
- [[Randomness_Source|Randomness Source]] -> `maps_to` -> [[SP800-90B_Entropy_source|Entropy source]] | Evidence: [[EV_90A_p010_randomness_source_001]], [[EV_sp80090b_p008_entropy_source_001]]
- [[Entropy_Input|Entropy Input]] -> `depends_on` -> [[SP800-90B_Entropy_Source_Output|Entropy Source Output]] | Evidence: [[EV_90A_p013_entropy_input_001]], [[EV_sp80090b_p014_entropy_source_output_001]]
- [[09_Standards_and_References/SP_800-90A/Fresh_Entropy|Fresh Entropy]] -> `related_to` -> [[SP800-90B_Entropy_Source_Output|Entropy Source Output]] | Evidence: [[EV_90A_p013_fresh_entropy_001]], [[EV_sp80090b_p014_entropy_source_output_001]]
- [[Hash_df]] -> `related_to` -> [[SP800-90B_Vetted_Conditioning_Component|Vetted Conditioning Component]] | Evidence: [[EV_90A_p048_hash_df_001]], [[EV_sp80090b_p023_vetted_conditioning_component_001]]
- [[Block_Cipher_df]] -> `related_to` -> [[SP800-90B_Vetted_Conditioning_Component|Vetted Conditioning Component]] | Evidence: [[EV_90A_p066_block_cipher_df_001]], [[EV_sp80090b_p023_vetted_conditioning_component_001]]

## Documented Distinctions
- [[Health_Testing|Health Testing]] -> `is_distinct_from` -> [[SP800-90B_Health_Tests|Health Tests]] | Evidence: [[EV_90A_p014_health_testing_001]], [[EV_sp80090b_p010_health_tests_001]]

## Evidence
- [[EV_90A_p010_randomness_source_001]], [[EV_sp80090b_p008_entropy_source_001]], [[EV_90A_p013_entropy_input_001]], [[EV_sp80090b_p014_entropy_source_output_001]], [[EV_90A_p013_fresh_entropy_001]], [[EV_90A_p048_hash_df_001]], [[EV_sp80090b_p023_vetted_conditioning_component_001]], [[EV_90A_p066_block_cipher_df_001]], [[EV_90A_p014_health_testing_001]], [[EV_sp80090b_p010_health_tests_001]]
