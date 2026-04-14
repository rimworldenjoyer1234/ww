---
id: evidence-input-i-tds-np
title: EV_p078_i_tds_np_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 78
page_end: 78
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.3 INPUTS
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
  - I_TDS_NP
---

# EV_p078_i_tds_np_001

## Evidence text
I_TDS_NP: Technical Design Specification for NPTRNGs 235. This input shall provide a structured and high-level description of the NPTRNG design. It shall describe the architecture of the TOE, clearly identifying the different non-physical noise sources, the entropy pool, and the DRNG post- processing component, along with their interactions and the internal data flows. 236. The specification shall explicitly define the boundary of the TOE and the operational conditions required for the noise sources to function correctly. It shall also describe the assumptions under which the claimed entropy levels hold. 237. This input shall include sufficient information to understand how the TOE collects and mixes entropy, how the entropy counter is maintained, and how the intermediate random numbers are delivered to the DRNG post-processing component. 238. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [NPTRNG.01], [NPTRNG.02], [NPTRNG.03] and their associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.3 INPUTS. It supports [[I_TDS_NP]].

## Relations
- Parent: [[4.3_INPUTS|4.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_TDS_NP]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_TDS_NP]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_TDS_NP]]

## Incoming edges
- [[I_TDS_NP]] -> `evidenced_by`
- [[4.3_INPUTS|4.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
