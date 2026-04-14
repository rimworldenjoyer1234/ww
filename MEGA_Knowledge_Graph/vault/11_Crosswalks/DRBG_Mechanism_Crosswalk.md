---
id: drbg_mechanism_crosswalk
title: DRBG Mechanism Crosswalk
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

# DRBG Mechanism Crosswalk

## Scope
- Links between the MEGA DRNG/EDRNG layer, the SP 800-90A DRBG mechanism layer, and the SP 800-90B entropy-source layer.

## Documented Mappings
- [[CCN-DRNG]] -> `related_to` -> [[DRBG]] | Evidence: [[EV_p097_ccn_drng_001]], [[EV_90A_p008_drbg_001]]
- [[CCN-EDRNG]] -> `related_to` -> [[DRBG]] | Evidence: [[EV_p116_ccn_edrng_001]], [[EV_90A_p008_drbg_001]]
- [[Post-Processing_Component|Post-Processing Component]] -> `related_to` -> [[DRBG_Mechanism|DRBG Mechanism]] | Evidence: [[EV_p009_post_processing_component_001]], [[EV_90A_p008_drbg_mechanism_001]]
- [[CCN-DRNG-ALGORITHMIC]] -> `maps_to` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] | Evidence: [[EV_p100_ccn_drng_algorithmic_001]], [[EV_90A_p001_sp_800_90a_001]]
- [[CCN-EDRNG-ALGORITHMIC]] -> `maps_to` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] | Evidence: [[EV_p118_ccn_edrng_algorithmic_001]], [[EV_90A_p001_sp_800_90a_001]]
- [[Post-Processing_Component|Post-Processing Component]] -> `partially_equivalent_to` -> [[SP800-90B_Conditioning_Component|Conditioning Component]] | Evidence: [[EV_p009_post_processing_component_001]], [[EV_sp80090b_p008_conditioning_component_001]]

## Documented Distinctions
- MEGA post-processing is not globally equated with the SP 800-90A DRBG mechanism, even though a DRBG mechanism can realize post-processing in some MEGA constructions.

## Evidence
- [[EV_p097_ccn_drng_001]], [[EV_90A_p008_drbg_001]], [[EV_p116_ccn_edrng_001]], [[EV_p009_post_processing_component_001]], [[EV_90A_p008_drbg_mechanism_001]], [[EV_p100_ccn_drng_algorithmic_001]], [[EV_90A_p001_sp_800_90a_001]], [[EV_p118_ccn_edrng_algorithmic_001]], [[EV_sp80090b_p008_conditioning_component_001]]
