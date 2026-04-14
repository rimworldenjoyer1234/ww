---
id: sp90b-component-conditioning-component
title: Conditioning Component
type: component
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 8
page_end: 8
section_refs:
  - 2.2.2 Conditioning Component
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Conditioning Component

## Definition
2.2.2 Conditioning Component

The optional conditioning component is a deterministic function responsible for reducing bias and/or increasing the entropy rate of the resulting output bits (if necessary to obtain a target value). There are various methods for achieving this. The developer should consider how the conditioning component to be used and how variations in the behavior of the noise source may affect the entropy rate of the output. In choosing an approach to implement, the developer may either choose to implement a cryptographic algorithm listed in Section 3.1.5.1.1 or use an alternative algorithm as

a conditioning component. The use of either of these approaches is permitted by this Recommendation.

## Role in Source Document
This component is grounded in SP 800-90B and traced to 2.2.2 Conditioning Component.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[SP800-90B_Raw_data|Raw data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p008_conditioning_component_001]]

## Evidence
- Pages 8 to 8: 2.2.2 Conditioning Component The optional conditioning component is a deterministic function responsible for reducing bias and/or increasing the entropy rate of the resulting output bits (if necessary to obtain a target value). There are various methods for achieving this. The developer should consider how the conditioning component to be used and how variations in the behavior of the noise source may affect the entropy rate of the output. In choosing an approach to implement, the developer may either choose to implement a cryptographic algorithm listed in Section 3.1.5.1.1 or use an altern...
- Evidence notes: [[EV_sp80090b_p008_conditioning_component_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]]
- `evidenced_by` -> [[EV_sp80090b_p008_conditioning_component_001]]
- `uses` -> [[SP800-90B_Raw_data|Raw data]]

## Incoming edges
- [[SP800-90B_Entropy_source|Entropy source]] -> `composed_of`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `defines`
- [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]] -> `has_component`
- [[Post-Processing_Component|Post-Processing Component]] -> `partially_equivalent_to`
- [[EV_sp80090b_p008_conditioning_component_001]] -> `references`
- [[SP800-90B_Non-vetted_Conditioning_Component|Non-vetted Conditioning Component]] -> `related_to`
- [[SP800-90B_Vetted_Conditioning_Component|Vetted Conditioning Component]] -> `related_to`
- [[SP800-90B_Figure_1_Entropy_Source_Model|Figure 1. Entropy Source Model]] -> `summarizes`
- [[SP800-90B_Figure_3_Entropy_of_the_Conditioning_Component|Figure 3. Entropy of the Conditioning Component]] -> `summarizes`
- [[SP800-90B_Table_1_The_narrowest_internal_width_and_output_lengths_of_the_vetted_conditioning_functions.|Table 1. The narrowest internal width and output lengths of the vetted conditioning functions.]] -> `summarizes`
