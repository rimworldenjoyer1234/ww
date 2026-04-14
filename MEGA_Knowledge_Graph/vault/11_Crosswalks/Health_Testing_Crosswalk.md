---
id: health_testing_crosswalk
title: Health Testing Crosswalk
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

# Health Testing Crosswalk

## Scope
- Distinguishes MEGA health-test concepts, SP 800-90A DRBG assurance health testing, and SP 800-90B entropy-source health tests.

## Documented Mappings
- [[Health_Tests|Health Tests]] -> `maps_to` -> [[SP800-90B_Health_Tests|Health Tests]] | Evidence: [[EV_p012_health_tests_001]], [[EV_sp80090b_p010_health_tests_001]]
- [[Start-Up_Test|Start-Up Test]] -> `maps_to` -> [[SP800-90B_Start-up_testing|Start-up testing]] | Evidence: [[EV_p022_start_up_test_001]], [[EV_sp80090b_p073_start_up_testing_001]]
- [[Online_Test|Online Test]] -> `partially_equivalent_to` -> [[SP800-90B_Continuous_test|Continuous test]] | Evidence: [[EV_p018_online_test_001]], [[EV_sp80090b_p014_continuous_test_001]]
- [[Total_Failure_Test|Total Failure Test]] -> `related_to` -> [[SP800-90B_Repetition_Count_Test|Repetition Count Test]] | Evidence: [[EV_p024_total_failure_test_001]], [[EV_sp80090b_p033_repetition_count_test_001]]

## Documented Distinctions
- [[Health_Testing|Health Testing]] -> `is_distinct_from` -> [[SP800-90B_Health_Tests|Health Tests]] | Evidence: [[EV_90A_p014_health_testing_001]], [[EV_sp80090b_p010_health_tests_001]]

## Evidence
- [[EV_90A_p014_health_testing_001]], [[EV_sp80090b_p010_health_tests_001]], [[EV_p012_health_tests_001]], [[EV_p022_start_up_test_001]], [[EV_sp80090b_p073_start_up_testing_001]], [[EV_p018_online_test_001]], [[EV_sp80090b_p014_continuous_test_001]], [[EV_p024_total_failure_test_001]], [[EV_sp80090b_p033_repetition_count_test_001]]
