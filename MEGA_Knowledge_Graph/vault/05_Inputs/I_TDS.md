---
id: input-i-tds
title: I_TDS
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 29
page_end: 29
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
requirement_ids:
  - PTRNG.01
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Technical Design Specification
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# I_TDS

## Input description
I_TDS: Technical Design Specification 158. This input shall provide a structured and high-level description of the PTRNG design. It shall present the main functional blocks, their interactions, and the boundary of the TOE. 159. The specification serves as the basis for the design review and shall be coherent with the rest of the inputs. It shall allow testers to assess the completeness and soundness of the design without requiring access to low-level implementation details. 160. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [PTRNG.01] and its associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[CCN-HPTRNG]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: [[PTRNG.01]]
- Required by: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-HPTRNG]], [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]], [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]], [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]], [[CCN-PTRNG]], [[HPTRNG.02]], [[PTRNG.01]], [[PTRNG.02]], [[PTRNG.11]]
- Inputs: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]], [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]], [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]], [[HPTRNG.02]], [[PTRNG.01]], [[PTRNG.02]], [[PTRNG.11]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p029_i_tds_001]]

## Evidence
- Pages 29 to 29: I_TDS: Technical Design Specification 158. This input shall provide a structured and high-level description of the PTRNG design. It shall present the main functional blocks, their interactions, and the boundary of the TOE. 159. The specification serves as the basis for the design review and shall be coherent with the rest of the inputs. It shall allow testers to assess the completeness and soundness of the design without requiring access to low-level implementation details. 160. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established i...
- Evidence notes: [[EV_p029_i_tds_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p029_i_tds_001]]
- `supports` -> [[PTRNG.01]]

## Incoming edges
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-PTRNG]] -> `has_input`
- [[EV_p029_i_tds_001]] -> `references`
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `requires_input`
- [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]] -> `requires_input`
- [[CCN-PTRNG-DESIGN_BlockDesign|CCN-PTRNG-DESIGN/BlockDesign]] -> `requires_input`
- [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]] -> `requires_input`
- [[HPTRNG.02]] -> `requires_input`
- [[PTRNG.01]] -> `requires_input`
- [[PTRNG.02]] -> `requires_input`
- [[PTRNG.11]] -> `requires_input`
