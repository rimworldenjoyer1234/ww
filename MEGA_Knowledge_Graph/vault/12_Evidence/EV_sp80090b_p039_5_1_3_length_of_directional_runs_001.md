---
id: evidence-sp90b-section-5-1-3-length-of-directional-runs
title: EV_sp80090b_p039_5_1_3_length_of_directional_runs_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 39
page_end: 40
section_refs:
  - 5.1.3 Length of Directional Runs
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
  - 5.1.3 Length of Directional Runs
---

# EV_sp80090b_p039_5_1_3_length_of_directional_runs_001

## Evidence text
5.1.3 Length of Directional Runs

This test statistic determines the length of the longest run constructed using the relations between consecutive samples. Given S = (s1,…, sL), the test statistic T is calculated as follows:

1. Construct the sequence 𝑆𝑆 ′ = (𝑠𝑠1′ , … , 𝑠𝑠𝐿𝐿−1 ′ ), where −1, if 𝑠𝑠𝑖𝑖 > 𝑠𝑠𝑖𝑖+1 𝑠𝑠𝑖𝑖′ = � +1, if 𝑠𝑠𝑖𝑖 ≤ 𝑠𝑠𝑖𝑖+1

for i =1, …, L-1.

2. The test statistic T is the length of the longest run in 𝑆𝑆 ′ . Example 3: Let the input sequence be S = (2, 2, 2, 5, 7, 7, 9, 3, 1, 4, 4); then S ′ = (+1, +1, +1, +1, +1, +1, −1, −1, +1, +1). There are three runs: (+1, +1, +1, +1, +1, +1), (−1, −1) and (+1, +1), so T = 6.

Handling binary data: To test binary input data, first apply Conversion I to the input sequence.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.3 Length of Directional Runs. It supports [[SP800-90B_5.1.3_Length_of_Directional_Runs|5.1.3 Length of Directional Runs]].

## Relations
- Parent: [[SP800-90B_5.1.3_Length_of_Directional_Runs|5.1.3 Length of Directional Runs]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.3_Length_of_Directional_Runs|5.1.3 Length of Directional Runs]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.3_Length_of_Directional_Runs|5.1.3 Length of Directional Runs]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.3_Length_of_Directional_Runs|5.1.3 Length of Directional Runs]]

## Incoming edges
- [[SP800-90B_5.1.3_Length_of_Directional_Runs|5.1.3 Length of Directional Runs]] -> `evidenced_by`
- [[SP800-90B_5.1.3_Length_of_Directional_Runs|5.1.3 Length of Directional Runs]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
