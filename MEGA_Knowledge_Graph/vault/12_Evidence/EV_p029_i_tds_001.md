---
id: evidence-input-i-tds
title: EV_p029_i_tds_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 29
page_end: 29
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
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
  - I_TDS
---

# EV_p029_i_tds_001

## Evidence text
I_TDS: Technical Design Specification 158. This input shall provide a structured and high-level description of the PTRNG design. It shall present the main functional blocks, their interactions, and the boundary of the TOE. 159. The specification serves as the basis for the design review and shall be coherent with the rest of the inputs. It shall allow testers to assess the completeness and soundness of the design without requiring access to low-level implementation details. 160. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [PTRNG.01] and its associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It supports [[I_TDS]].

## Relations
- Parent: [[2.3_INPUTS|2.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_TDS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_TDS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_TDS]]

## Incoming edges
- [[I_TDS]] -> `evidenced_by`
- [[2.3_INPUTS|2.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
