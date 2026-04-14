---
id: evidence-sp90a-section-8-2-drbg-instantiations
title: EV_90A_p022_8_2_drbg_instantiations_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 22
page_end: 22
section_refs:
  - 8.2 DRBG Instantiations
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 8.2 DRBG Instantiations
---

# EV_90A_p022_8_2_drbg_instantiations_001

## Evidence text
8.2 DRBG Instantiations

A DRBG may be used to obtain pseudorandom bits for different purposes (e.g., DSA private keys and AES keys) and may be separately instantiated for each purpose, thus effectively creating two DRBGs. A DRBG is instantiated using a seed and may be reseeded; when reseeded, the seed shall be different than the seed used for instantiation. Each seed defines a seed period for the DRBG instantiation; an instantiation consists of one or more seed periods that begin when a new seed is Figure 2: DRBG Instantiation acquired and end when the next seed is obtained or the DRBG is no longer used (see Figure 2).

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.2 DRBG Instantiations. It supports [[8.2_DRBG_Instantiations|8.2 DRBG Instantiations]].

## Relations
- Parent: [[8.2_DRBG_Instantiations|8.2 DRBG Instantiations]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[8.2_DRBG_Instantiations|8.2 DRBG Instantiations]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[8.2_DRBG_Instantiations|8.2 DRBG Instantiations]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[8.2_DRBG_Instantiations|8.2 DRBG Instantiations]]

## Incoming edges
- [[8.2_DRBG_Instantiations|8.2 DRBG Instantiations]] -> `evidenced_by`
- [[8.2_DRBG_Instantiations|8.2 DRBG Instantiations]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
