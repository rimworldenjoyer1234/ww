---
id: input-i-imp-np
title: I_IMP_NP
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 78
page_end: 79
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
  - Implementation Evidence for NPTRNGs
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# I_IMP_NP

## Input description
I_IMP_NP: Implementation Evidence for NPTRNGs 239. This input shall provide the complete implementation evidence for the NPTRNG. It shall include the full source code of the TOE and all its components, as well as all necessary build files, including build scripts, configuration files, and any supporting materials required to compile and instantiate the TOE under the evaluated conditions. 240. The implementation shall faithfully correspond to the design description provided in I_TDS_NP. The tester shall be able to verify that the declared architecture is correctly instantiated in the actual implementation and that no undocumented deviations exist. 241. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [NPTRNG.01], [NPTRNG.02], [NPTRNG.03] and their associated specific notes.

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
- Evidence: [[EV_p078_i_imp_np_001]]

## Evidence
- Pages 78 to 79: I_IMP_NP: Implementation Evidence for NPTRNGs 239. This input shall provide the complete implementation evidence for the NPTRNG. It shall include the full source code of the TOE and all its components, as well as all necessary build files, including build scripts, configuration files, and any supporting materials required to compile and instantiate the TOE under the evaluated conditions. 240. The implementation shall faithfully correspond to the design description provided in I_TDS_NP. The tester shall be able to verify that the declared architecture is correctly instantiated in the actual...
- Evidence notes: [[EV_p078_i_imp_np_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p078_i_imp_np_001]]
- `supports` -> [[NPTRNG.01]]
- `supports` -> [[NPTRNG.02]]
- `supports` -> [[NPTRNG.03]]

## Incoming edges
- [[CCN-NPTRNG]] -> `has_input`
- [[EV_p078_i_imp_np_001]] -> `references`
- [[CCN-NPTRNG-DESIGN_EntropyPool|CCN-NPTRNG-DESIGN/EntropyPool]] -> `requires_input`
- [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]] -> `requires_input`
- [[NPTRNG.01]] -> `requires_input`
- [[NPTRNG.02]] -> `requires_input`
