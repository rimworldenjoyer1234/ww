---
id: evidence-input-i-imp
title: EV_p029_i_imp_001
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
  - I_IMP
---

# EV_p029_i_imp_001

## Evidence text
I_IMP: Implementation Evidence 161. Low-level implementation artifacts of the PTRNG shall be provided, including all relevant files (e.g., HDL descriptions, gate-level netlists, layouts, or equivalent) that reflect the actual hardware realization of the TOE. 162. The materials delivered in this input shall enable a direct comparison with the functional description in I_TDS, allowing the tester to verify that the final implementation faithfully instantiates the declared architecture and does not introduce undocumented deviations. 163. This input shall include the concrete evidence necessary to fulfill each requirement established in [PTRNG.02] and its associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It supports [[I_IMP]].

## Relations
- Parent: [[2.3_INPUTS|2.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_IMP]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_IMP]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_IMP]]

## Incoming edges
- [[I_IMP]] -> `evidenced_by`
- [[2.3_INPUTS|2.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
