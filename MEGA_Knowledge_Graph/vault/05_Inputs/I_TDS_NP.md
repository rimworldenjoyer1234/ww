---
id: input-i-tds-np
title: I_TDS_NP
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 78
page_end: 78
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.3 INPUTS
requirement_ids:
  - NPTRNG.01
  - NPTRNG.02
  - NPTRNG.03
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Technical Design Specification for NPTRNGs
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# I_TDS_NP

## Input description
I_TDS_NP: Technical Design Specification for NPTRNGs 235. This input shall provide a structured and high-level description of the NPTRNG design. It shall describe the architecture of the TOE, clearly identifying the different non-physical noise sources, the entropy pool, and the DRNG post- processing component, along with their interactions and the internal data flows. 236. The specification shall explicitly define the boundary of the TOE and the operational conditions required for the noise sources to function correctly. It shall also describe the assumptions under which the claimed entropy levels hold. 237. This input shall include sufficient information to understand how the TOE collects and mixes entropy, how the entropy counter is maintained, and how the intermediate random numbers are delivered to the DRNG post-processing component. 238. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [NPTRNG.01], [NPTRNG.02], [NPTRNG.03] and their associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.3 INPUTS. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: [[NPTRNG.01]], [[NPTRNG.02]], [[NPTRNG.03]]
- Required by: [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]], [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]], [[CCN-NPTRNG]], [[NPTRNG.01]], [[NPTRNG.02]]
- Inputs: [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]], [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]], [[NPTRNG.01]], [[NPTRNG.02]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p078_i_tds_np_001]]

## Evidence
- Pages 78 to 78: I_TDS_NP: Technical Design Specification for NPTRNGs 235. This input shall provide a structured and high-level description of the NPTRNG design. It shall describe the architecture of the TOE, clearly identifying the different non-physical noise sources, the entropy pool, and the DRNG post- processing component, along with their interactions and the internal data flows. 236. The specification shall explicitly define the boundary of the TOE and the operational conditions required for the noise sources to function correctly. It shall also describe the assumptions under which the claimed entrop...
- Evidence notes: [[EV_p078_i_tds_np_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p078_i_tds_np_001]]
- `supports` -> [[NPTRNG.01]]
- `supports` -> [[NPTRNG.02]]
- `supports` -> [[NPTRNG.03]]

## Incoming edges
- [[CCN-NPTRNG]] -> `has_input`
- [[EV_p078_i_tds_np_001]] -> `references`
- [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]] -> `requires_input`
- [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]] -> `requires_input`
- [[NPTRNG.01]] -> `requires_input`
- [[NPTRNG.02]] -> `requires_input`
