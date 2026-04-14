---
id: prediction_and_backtracking_crosswalk
title: Prediction and Backtracking Crosswalk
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

# Prediction and Backtracking Crosswalk

## Scope
- Conservative mappings between SP 800-90A prediction/backtracking resistance and the MEGA secrecy properties.

## Documented Mappings
- [[Forward_Secrecy|Forward Secrecy]] -> `related_to` -> [[Prediction_Resistance|Prediction Resistance]] | Evidence: [[EV_p014_forward_secrecy_001]], [[EV_90A_p012_prediction_resistance_001]]
- [[Backward_Secrecy|Backward Secrecy]] -> `related_to` -> [[Backtracking_Resistance|Backtracking Resistance]] | Evidence: [[EV_p011_backward_secrecy_001]], [[EV_90A_p012_backtracking_resistance_001]]
- [[09_Standards_and_References/SP_800-90A/Fresh_Entropy|Fresh Entropy]] -> `related_to` -> [[SP800-90B_Entropy_Source_Output|Entropy Source Output]] | Evidence: [[EV_90A_p013_fresh_entropy_001]], [[EV_sp80090b_p014_entropy_source_output_001]]

## Documented Distinctions
- MEGA forward secrecy is preserved as distinct from SP 800-90A prediction resistance.
- MEGA backward secrecy is preserved as distinct from SP 800-90A backtracking resistance.

## Evidence
- [[EV_p014_forward_secrecy_001]], [[EV_90A_p012_prediction_resistance_001]], [[EV_p011_backward_secrecy_001]], [[EV_90A_p012_backtracking_resistance_001]], [[EV_90A_p013_fresh_entropy_001]], [[EV_sp80090b_p014_entropy_source_output_001]]
