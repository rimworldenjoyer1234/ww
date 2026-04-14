---
id: evidence-sp90b-section-5-1-4-number-of-increases-and-decreases
title: EV_sp80090b_p040_5_1_4_number_of_increases_and_decreases_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 40
page_end: 40
section_refs:
  - 5.1.4 Number of Increases and Decreases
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
  - 5.1.4 Number of Increases and Decreases
---

# EV_sp80090b_p040_5_1_4_number_of_increases_and_decreases_001

## Evidence text
5.1.4 Number of Increases and Decreases

This test statistic determines the maximum number of increases or decreases between consecutive sample values. Given S = (s1,…, sL), the test statistic T is calculated as follows:

1. Construct the sequence 𝑆𝑆 ′ = (𝑠𝑠1′ , … , 𝑠𝑠𝐿𝐿−1 ′ ), where −1, if 𝑠𝑠𝑖𝑖 > 𝑠𝑠𝑖𝑖+1 𝑠𝑠𝑖𝑖′ = � +1, if 𝑠𝑠𝑖𝑖 ≤ 𝑠𝑠𝑖𝑖+1

for i = 1, …, L-1.

2. Calculate the number of –1’s and +1’s in 𝑆𝑆 ′ ; the test statistic T is the maximum of these numbers, i.e., T = max (number of –1’s, number of +1’s). Example 4: Let the input sequence be S = (2, 2, 2, 5, 7, 7, 9, 3, 1, 4, 4); then 𝑆𝑆 ′ = (+1, +1, +1, +1, +1, +1, −1, −1, +1, +1). There are eight +1’s and two −1’s in S ′ , so T = max (number of +1s, number of −1s) = max (8, 2) = 8.

Handling binary data: To test binary input data, first apply the Conversion I to the input sequence.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.4 Number of Increases and Decreases. It supports [[SP800-90B_5.1.4_Number_of_Increases_and_Decreases|5.1.4 Number of Increases and Decreases]].

## Relations
- Parent: [[SP800-90B_5.1.4_Number_of_Increases_and_Decreases|5.1.4 Number of Increases and Decreases]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.4_Number_of_Increases_and_Decreases|5.1.4 Number of Increases and Decreases]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.4_Number_of_Increases_and_Decreases|5.1.4 Number of Increases and Decreases]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.4_Number_of_Increases_and_Decreases|5.1.4 Number of Increases and Decreases]]

## Incoming edges
- [[SP800-90B_5.1.4_Number_of_Increases_and_Decreases|5.1.4 Number of Increases and Decreases]] -> `evidenced_by`
- [[SP800-90B_5.1.4_Number_of_Increases_and_Decreases|5.1.4 Number of Increases and Decreases]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
