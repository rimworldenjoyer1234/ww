---
id: evidence-sp90b-section-2-2-2-conditioning-component
title: EV_sp80090b_p014_2_2_2_conditioning_component_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 14
page_end: 14
section_refs:
  - 2.2.2 Conditioning Component
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 2.2.2 Conditioning Component
---

# EV_sp80090b_p014_2_2_2_conditioning_component_001

## Evidence text
2.2.2 Conditioning Component

The optional conditioning component is a deterministic function responsible for reducing bias and/or increasing the entropy rate of the resulting output bits (if necessary to obtain a target value). There are various methods for achieving this. The developer should consider how the conditioning component to be used and how variations in the behavior of the noise source may affect the entropy rate of the output. In choosing an approach to implement, the developer may either choose to implement a cryptographic algorithm listed in Section 3.1.5.1.1 or use an alternative algorithm as

a conditioning component. The use of either of these approaches is permitted by this Recommendation.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 2.2.2 Conditioning Component. It supports [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]].

## Relations
- Parent: [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]]

## Incoming edges
- [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]] -> `evidenced_by`
- [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
