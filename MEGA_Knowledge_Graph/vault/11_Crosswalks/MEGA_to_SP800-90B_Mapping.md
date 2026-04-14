---
id: mega_to_sp800-90b_mapping
title: MEGA to SP 800-90B Mapping
type: crosswalk_note
source_document: MEGA / SP 800-90B
source_file: mega.pdf; NIST.SP.800-90B.pdf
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

# MEGA to SP 800-90B Mapping

## Scope
- MEGA anchor: [[MEGA]]
- SP 800-90B anchor: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]

## Documented Mappings
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `references` -> [[SP_800-90B|SP 800-90B]] | Evidence: None recorded.
- [[SP_800-90B|SP 800-90B]] -> `references` -> [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] | Evidence: None recorded.
- [[Health_Tests|Health Tests]] -> `maps_to` -> [[SP800-90B_Health_Tests|Health Tests]] | Evidence: [[EV_p012_health_tests_001]], [[EV_sp80090b_p010_health_tests_001]]
- [[Start-Up_Test|Start-Up Test]] -> `maps_to` -> [[SP800-90B_Start-up_testing|Start-up testing]] | Evidence: [[EV_p022_start_up_test_001]], [[EV_sp80090b_p073_start_up_testing_001]]
- [[Online_Test|Online Test]] -> `partially_equivalent_to` -> [[SP800-90B_Continuous_test|Continuous test]] | Evidence: [[EV_p018_online_test_001]], [[EV_sp80090b_p014_continuous_test_001]]
- [[Total_Failure_Test|Total Failure Test]] -> `related_to` -> [[SP800-90B_Repetition_Count_Test|Repetition Count Test]] | Evidence: [[EV_p024_total_failure_test_001]], [[EV_sp80090b_p033_repetition_count_test_001]]
- [[Raw_Random_Numbers|Raw Random Numbers]] -> `partially_equivalent_to` -> [[SP800-90B_Raw_data|Raw data]] | Evidence: [[EV_p020_raw_random_numbers_001]], [[EV_sp80090b_p013_raw_data_001]]
- [[Post-Processing_Component|Post-Processing Component]] -> `partially_equivalent_to` -> [[SP800-90B_Conditioning_Component|Conditioning Component]] | Evidence: [[EV_p009_post_processing_component_001]], [[EV_sp80090b_p008_conditioning_component_001]]
- [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]] -> `maps_to` -> [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]] | Evidence: [[EV_p064_ccn_ptrng_blackbox_90b_001]], [[EV_sp80090b_p048_6_2_non_iid_track_entropy_estimation_for_non_iid_data_001]]
- [[CCN-PTRNG-BLACKBOX_90B|CCN-PTRNG-BLACKBOX/90B]] -> `maps_to` -> [[SP800-90B_3.1.4_Restart_Tests|3.1.4 Restart Tests]] | Evidence: [[EV_p064_ccn_ptrng_blackbox_90b_001]], [[EV_sp80090b_p020_3_1_4_restart_tests_001]]
- [[CCN-PTRNG-BLACKBOX]] -> `inspired_by` -> [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]] | Evidence: [[EV_p033_ccn_ptrng_blackbox_001]], [[EV_sp80090b_p017_3_1_validation_process_001]]
- [[CCN-NPTRNG-BLACKBOX]] -> `inspired_by` -> [[SP800-90B_3.1_Validation_Process|3.1 Validation Process]] | Evidence: [[EV_p081_ccn_nptrng_blackbox_001]], [[EV_sp80090b_p017_3_1_validation_process_001]]

## Documented Distinctions
- MEGA stage terms such as raw random signal and raw random numbers are preserved separately from SP 800-90B raw data terminology.

## Evidence
- [[EV_p012_health_tests_001]], [[EV_sp80090b_p010_health_tests_001]], [[EV_p022_start_up_test_001]], [[EV_sp80090b_p073_start_up_testing_001]], [[EV_p018_online_test_001]], [[EV_sp80090b_p014_continuous_test_001]], [[EV_p024_total_failure_test_001]], [[EV_sp80090b_p033_repetition_count_test_001]], [[EV_p020_raw_random_numbers_001]], [[EV_sp80090b_p013_raw_data_001]], [[EV_p009_post_processing_component_001]], [[EV_sp80090b_p008_conditioning_component_001]], [[EV_p064_ccn_ptrng_blackbox_90b_001]], [[EV_sp80090b_p048_6_2_non_iid_track_entropy_estimation_for_non_iid_data_001]], [[EV_sp80090b_p020_3_1_4_restart_tests_001]], [[EV_p033_ccn_ptrng_blackbox_001]], [[EV_sp80090b_p017_3_1_validation_process_001]], [[EV_p081_ccn_nptrng_blackbox_001]]
