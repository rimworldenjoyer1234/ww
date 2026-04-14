---
id: evidence-sp90b-section-3-1-5-2-using-non-vetted-conditioning-components
title: EV_sp80090b_p025_3_1_5_2_using_non_vetted_conditioning_components_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 25
page_end: 25
section_refs:
  - 3.1.5.2 Using Non-vetted Conditioning Components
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
  - 3.1.5.2 Using Non-vetted Conditioning Components
---

# EV_sp80090b_p025_3_1_5_2_using_non_vetted_conditioning_components_001

## Evidence text
3.1.5.2 Using Non-vetted Conditioning Components

For non-vetted conditioning components, the entropy in the output depends on the entropy and size of the input (hin and nin), the size of the output (nout), and the size of the narrowest internal

width (nw) and the entropy of the conditioned sequential dataset (as described in item 2 of Section 3.1.1), which shall be computed using the methods described in either Section 6.1 (for IID data) or Section 6.2 (for non-IID data). Let the obtained entropy estimate per bit be h'.

The output of the conditioning component (nout) shall be treated as a binary string, for purposes of the entropy estimation.

The entropy of the conditioned output is estimated as

ℎ𝑜𝑜𝑜𝑜𝑜𝑜 = min(Output_Entropy(𝑛𝑛𝑖𝑖𝑖𝑖 , 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛, ℎ𝑖𝑖𝑖𝑖 ), 0.999n𝑜𝑜𝑜𝑜𝑜𝑜 , ℎ′ ×𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 ).

The description of Output_Entropy is given in Section 3.1.5.1.2. To avoid approving an entropy source having a non-vetted conditioning component with full entropy, 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 is multiplied by the constant 0.999. The entropy source will be validated at the min-entropy per conditioned output, hout, computed above.

Note that truncating subsequent to the use of a non-vetted conditioning component shall not be performed before providing output from the entropy source.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.5.2 Using Non-vetted Conditioning Components. It supports [[SP800-90B_3.1.5.2_Using_Non-vetted_Conditioning_Components|3.1.5.2 Using Non-vetted Conditioning Components]].

## Relations
- Parent: [[SP800-90B_3.1.5.2_Using_Non-vetted_Conditioning_Components|3.1.5.2 Using Non-vetted Conditioning Components]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.5.2_Using_Non-vetted_Conditioning_Components|3.1.5.2 Using Non-vetted Conditioning Components]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.5.2_Using_Non-vetted_Conditioning_Components|3.1.5.2 Using Non-vetted Conditioning Components]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.5.2_Using_Non-vetted_Conditioning_Components|3.1.5.2 Using Non-vetted Conditioning Components]]

## Incoming edges
- [[SP800-90B_3.1.5.2_Using_Non-vetted_Conditioning_Components|3.1.5.2 Using Non-vetted Conditioning Components]] -> `evidenced_by`
- [[SP800-90B_3.1.5.2_Using_Non-vetted_Conditioning_Components|3.1.5.2 Using Non-vetted Conditioning Components]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
