---
id: input-i-hptrng
title: I_HPTRNG
type: input
source_document: MEGA
source_file: mega.pdf
page_start: 67
page_end: 68
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.3 INPUTS
requirement_ids:
  - HPTRNG.01
  - HPTRNG.02
  - HPTRNG.04
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Composite Design Evidence
tags:
  - mega
  - input
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# I_HPTRNG

## Input description
I_HPTRNG: Composite Design Evidence 212. This input shall include the design and implementation evidence necessary to demonstrate how the CCN-PTRNG and CCN-DRNG components are integrated within the TOE as a composite construction. It shall provide an identification of the employed PTRNG and DRNG, a clear and structured description of the roles of each component, their internal interface, and how they operate together to generate internal random numbers. 213. In particular, the input shall include the concrete evidence required to fulfill the requirement established in [HPTRNG.01] and its associated specific note. This includes a clear identification of both components, a description of the interface and interaction logic between them, and implementation-level evidence (e.g., annotated code, interface specifications) that reflects the actual integration. 214. Moreover, this input shall be consistent with, and reference, the provided evidence for requirements [HPTRNG.02] and [HPTRNG.04] which, as explained, shall be provided in the context of the internal CCN-PTRNG and CCN-DRNG evaluations.

## Role in Source Document
This input is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.3 INPUTS. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[CCN-HPTRNG]]
- Children: None recorded.
- Related concepts: [[HPTRNG.01]], [[HPTRNG.02]], [[HPTRNG.04]]
- Required by: [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]], [[CCN-HPTRNG]], [[HPTRNG.01]]
- Inputs: [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]], [[HPTRNG.01]]
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p067_i_hptrng_001]]

## Evidence
- Pages 67 to 68: I_HPTRNG: Composite Design Evidence 212. This input shall include the design and implementation evidence necessary to demonstrate how the CCN-PTRNG and CCN-DRNG components are integrated within the TOE as a composite construction. It shall provide an identification of the employed PTRNG and DRNG, a clear and structured description of the roles of each component, their internal interface, and how they operate together to generate internal random numbers. 213. In particular, the input shall include the concrete evidence required to fulfill the requirement established in [HPTRNG.01] and its as...
- Evidence notes: [[EV_p067_i_hptrng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p067_i_hptrng_001]]
- `supports` -> [[HPTRNG.01]]
- `supports` -> [[HPTRNG.02]]
- `supports` -> [[HPTRNG.04]]

## Incoming edges
- [[CCN-HPTRNG]] -> `has_input`
- [[EV_p067_i_hptrng_001]] -> `references`
- [[CCN-HPTRNG-DESIGN_CompositeDesign|CCN-HPTRNG-DESIGN/CompositeDesign]] -> `requires_input`
- [[HPTRNG.01]] -> `requires_input`
