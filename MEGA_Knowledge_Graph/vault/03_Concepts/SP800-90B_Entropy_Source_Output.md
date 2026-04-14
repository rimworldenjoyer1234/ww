---
id: sp90b-concept-entropy-source-output
title: Entropy Source Output
type: concept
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
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Entropy Source Output

## Definition
2.2.2 Conditioning Component

The optional conditioning component is a deterministic function responsible for reducing bias and/or increasing the entropy rate of the resulting output bits (if necessary to obtain a target value). There are various methods for achieving this. The developer should consider how the conditioning component to be used and how variations in the behavior of the noise source may affect the entropy rate of the output. In choosing an approach to implement, the developer may either choose to implement a cryptographic algorithm listed in Section 3.1.5.1.1 or use an alternative algorithm as

a conditioning component. The use of either of these approaches is permitted by this Recommendation.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to 2.2.2 Conditioning Component.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p014_entropy_source_output_001]]

## Evidence
- Pages 14 to 14: 2.2.2 Conditioning Component The optional conditioning component is a deterministic function responsible for reducing bias and/or increasing the entropy rate of the resulting output bits (if necessary to obtain a target value). There are various methods for achieving this. The developer should consider how the conditioning component to be used and how variations in the behavior of the noise source may affect the entropy rate of the output. In choosing an approach to implement, the developer may either choose to implement a cryptographic algorithm listed in Section 3.1.5.1.1 or use an altern...
- Evidence notes: [[EV_sp80090b_p014_entropy_source_output_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]]
- `evidenced_by` -> [[EV_sp80090b_p014_entropy_source_output_001]]

## Incoming edges
- [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]] -> `defines`
- [[Entropy_Input|Entropy Input]] -> `depends_on`
- [[SP800-90B_Entropy_source|Entropy source]] -> `outputs`
- [[SP800-90B_GetEntropy|GetEntropy]] -> `outputs`
- [[EV_sp80090b_p014_entropy_source_output_001]] -> `references`
- [[09_Standards_and_References/SP_800-90A/Fresh_Entropy|Fresh Entropy]] -> `related_to`
