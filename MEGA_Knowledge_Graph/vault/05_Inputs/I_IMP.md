---
id: input-i-imp
title: I_IMP
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 29
page_end: 29
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
requirement_ids:
  - PTRNG.02
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Implementation Evidence
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# I_IMP

## Input description
I_IMP: Implementation Evidence 161. Low-level implementation artifacts of the PTRNG shall be provided, including all relevant files (e.g., HDL descriptions, gate-level netlists, layouts, or equivalent) that reflect the actual hardware realization of the TOE. 162. The materials delivered in this input shall enable a direct comparison with the functional description in I_TDS, allowing the tester to verify that the final implementation faithfully instantiates the declared architecture and does not introduce undocumented deviations. 163. This input shall include the concrete evidence necessary to fulfill each requirement established in [PTRNG.02] and its associated specific notes.

## Role in Source Document
This input is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It is associated with CCN-PTRNG.

## Relations
- Parent: [[CCN-HPTRNG]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: [[PTRNG.02]]
- Required by: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-HPTRNG]], [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]], [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]], [[CCN-PTRNG]], [[HPTRNG.02]], [[PTRNG.02]], [[PTRNG.11]]
- Inputs: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]], [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]], [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]], [[HPTRNG.02]], [[PTRNG.02]], [[PTRNG.11]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p029_i_imp_001]]

## Evidence
- Pages 29 to 29: I_IMP: Implementation Evidence 161. Low-level implementation artifacts of the PTRNG shall be provided, including all relevant files (e.g., HDL descriptions, gate-level netlists, layouts, or equivalent) that reflect the actual hardware realization of the TOE. 162. The materials delivered in this input shall enable a direct comparison with the functional description in I_TDS, allowing the tester to verify that the final implementation faithfully instantiates the declared architecture and does not introduce undocumented deviations. 163. This input shall include the concrete evidence necessary...
- Evidence notes: [[EV_p029_i_imp_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p029_i_imp_001]]
- `supports` -> [[PTRNG.02]]

## Incoming edges
- [[CCN-HPTRNG]] -> `has_input`
- [[CCN-PTRNG]] -> `has_input`
- [[EV_p029_i_imp_001]] -> `references`
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `requires_input`
- [[CCN-PTRNG-CONDITIONING_Conformity|CCN-PTRNG-CONDITIONING/Conformity]] -> `requires_input`
- [[CCN-PTRNG-DESIGN_HWDesign|CCN-PTRNG-DESIGN/HWDesign]] -> `requires_input`
- [[HPTRNG.02]] -> `requires_input`
- [[PTRNG.02]] -> `requires_input`
- [[PTRNG.11]] -> `requires_input`
