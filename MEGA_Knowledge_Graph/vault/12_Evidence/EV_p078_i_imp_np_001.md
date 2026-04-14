---
id: evidence-input-i-imp-np
title: EV_p078_i_imp_np_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 78
page_end: 79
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
  - I_IMP_NP
---

# EV_p078_i_imp_np_001

## Evidence text
I_IMP_NP: Implementation Evidence for NPTRNGs 239. This input shall provide the complete implementation evidence for the NPTRNG. It shall include the full source code of the TOE and all its components, as well as all necessary build files, including build scripts, configuration files, and any supporting materials required to compile and instantiate the TOE under the evaluated conditions. 240. The implementation shall faithfully correspond to the design description provided in I_TDS_NP. The tester shall be able to verify that the declared architecture is correctly instantiated in the actual implementation and that no undocumented deviations exist. 241. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [NPTRNG.01], [NPTRNG.02], [NPTRNG.03] and their associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.3 INPUTS. It supports [[I_IMP_NP]].

## Relations
- Parent: [[4.3_INPUTS|4.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_IMP_NP]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_IMP_NP]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_IMP_NP]]

## Incoming edges
- [[I_IMP_NP]] -> `evidenced_by`
- [[4.3_INPUTS|4.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
