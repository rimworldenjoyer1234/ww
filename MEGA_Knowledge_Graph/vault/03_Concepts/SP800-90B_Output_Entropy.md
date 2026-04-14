---
id: sp90b-function-output-entropy
title: Output_Entropy
type: function
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 24
page_end: 24
section_refs:
  - 3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - function
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Output_Entropy

## Definition
3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components

When using a conditioning component listed in Section 3.1.5.1.1 (given the assurance of correct implementation by CAVP testing), the entropy of the output is estimated as

ℎ𝑜𝑜𝑜𝑜𝑜𝑜 = Output_Entropy(𝑛𝑛𝑖𝑖𝑖𝑖 , 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛, ℎ𝑖𝑖𝑖𝑖 )

where Output_Entropy(𝑛𝑛𝑖𝑖𝑖𝑖 , 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛, ℎ𝑖𝑖𝑖𝑖 ) is described as follows 4: (1−𝑃𝑃 ) 1. Let 𝑃𝑃ℎ𝑖𝑖𝑖𝑖ℎ = 2−ℎ𝑖𝑖𝑖𝑖 and 𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 = 𝑛𝑛𝑖𝑖𝑖𝑖ℎ𝑖𝑖𝑖𝑖ℎ . 2 −1 2. 𝑛𝑛 = min( 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛). 3. 𝜓𝜓 = 2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 + 𝑃𝑃ℎ𝑖𝑖𝑖𝑖ℎ 4. U = 2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 + �2 𝑛𝑛(2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 ) ln(2) 5. 𝜔𝜔 = 𝑈𝑈 ×𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 6. Return − log 2 (max(𝜓𝜓, 𝜔𝜔))

The entropy source will be assessed at the min-entropy per conditioned output, hout, computed above. Vetted conditioning components are permitted to claim full entropy outputs.

4 The formula used to generate Output_Entropy() is adapted from the formula 𝑘𝑘 𝑚𝑚 𝑚𝑚 𝛼𝛼 = 𝑛𝑛 + 𝛼𝛼�2 𝑛𝑛 ln 𝑛𝑛 provided in Theorem 1 of

[RaSt98], such that m is equal to 2𝑛𝑛𝑖𝑖𝑖𝑖 , n is equal to 2𝑛𝑛 and 𝛼𝛼 is equal to 1. Note that it is acceptable to truncate the outputs from a vetted conditioning component. If this is done, the entropy estimate is reduced to a proportion of the output (e.g., if there are six bits of entropy in an eight-bit output and the output is truncated to six bits, then the entropy is reduced to 3/4 x 6 = 4.5 bits).

When additional noise sources are available, the length of the input (𝑛𝑛𝑖𝑖𝑖𝑖 ) shall only include the inputs from the primary noise source.

## Role in Source Document
This function is grounded in SP 800-90B and traced to 3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[SP800-90B_Min-entropy|Min-entropy]], [[SP800-90B_Narrowest_internal_width|Narrowest internal width]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p024_output_entropy_001]]

## Evidence
- Pages 24 to 24: 3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components When using a conditioning component listed in Section 3.1.5.1.1 (given the assurance of correct implementation by CAVP testing), the entropy of the output is estimated as ℎ𝑜𝑜𝑜𝑜𝑜𝑜 = Output_Entropy(𝑛𝑛𝑖𝑖𝑖𝑖 , 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛, ℎ𝑖𝑖𝑖𝑖 ) where Output_Entropy(𝑛𝑛𝑖𝑖𝑖𝑖 , 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛, ℎ𝑖𝑖𝑖𝑖 ) is described as follows 4: (1−𝑃𝑃 ) 1. Let 𝑃𝑃ℎ𝑖𝑖𝑖𝑖ℎ = 2−ℎ𝑖𝑖𝑖𝑖 and 𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 = 𝑛𝑛𝑖𝑖𝑖𝑖ℎ𝑖𝑖𝑖𝑖ℎ . 2 −1 2. 𝑛𝑛 = min( 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 , 𝑛𝑛𝑛𝑛). 3. 𝜓𝜓 = 2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 + 𝑃𝑃ℎ𝑖𝑖𝑖𝑖ℎ 4. U = 2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 + �2 𝑛𝑛(2𝑛𝑛𝑖𝑖𝑖𝑖 −𝑛𝑛 ) ln(2) 5. 𝜔𝜔 = 𝑈𝑈 ×𝑃𝑃𝑙𝑙𝑙𝑙𝑙𝑙 6. Return −...
- Evidence notes: [[EV_sp80090b_p024_output_entropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_3.1.5.1.2_Entropy_Assessment_using_Vetted_Conditioning_Components|3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components]]
- `evidenced_by` -> [[EV_sp80090b_p024_output_entropy_001]]
- `uses` -> [[SP800-90B_Min-entropy|Min-entropy]]
- `uses` -> [[SP800-90B_Narrowest_internal_width|Narrowest internal width]]

## Incoming edges
- [[SP800-90B_3.1.5.1.2_Entropy_Assessment_using_Vetted_Conditioning_Components|3.1.5.1.2 Entropy Assessment using Vetted Conditioning Components]] -> `defines`
- [[EV_sp80090b_p024_output_entropy_001]] -> `references`
- [[SP800-90B_Figure_3_Entropy_of_the_Conditioning_Component|Figure 3. Entropy of the Conditioning Component]] -> `summarizes`
