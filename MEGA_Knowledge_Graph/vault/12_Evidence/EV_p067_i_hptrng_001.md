---
id: evidence-input-i-hptrng
title: EV_p067_i_hptrng_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 67
page_end: 68
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.3 INPUTS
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
  - I_HPTRNG
---

# EV_p067_i_hptrng_001

## Evidence text
I_HPTRNG: Composite Design Evidence 212. This input shall include the design and implementation evidence necessary to demonstrate how the CCN-PTRNG and CCN-DRNG components are integrated within the TOE as a composite construction. It shall provide an identification of the employed PTRNG and DRNG, a clear and structured description of the roles of each component, their internal interface, and how they operate together to generate internal random numbers. 213. In particular, the input shall include the concrete evidence required to fulfill the requirement established in [HPTRNG.01] and its associated specific note. This includes a clear identification of both components, a description of the interface and interaction logic between them, and implementation-level evidence (e.g., annotated code, interface specifications) that reflects the actual integration. 214. Moreover, this input shall be consistent with, and reference, the provided evidence for requirements [HPTRNG.02] and [HPTRNG.04] which, as explained, shall be provided in the context of the internal CCN-PTRNG and CCN-DRNG evaluations.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.3 INPUTS. It supports [[I_HPTRNG]].

## Relations
- Parent: [[3.3_INPUTS|3.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_HPTRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_HPTRNG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_HPTRNG]]

## Incoming edges
- [[I_HPTRNG]] -> `evidenced_by`
- [[3.3_INPUTS|3.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
