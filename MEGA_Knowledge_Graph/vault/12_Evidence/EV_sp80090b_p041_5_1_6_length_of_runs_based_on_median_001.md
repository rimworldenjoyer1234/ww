---
id: evidence-sp90b-section-5-1-6-length-of-runs-based-on-median
title: EV_sp80090b_p041_5_1_6_length_of_runs_based_on_median_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 41
page_end: 41
section_refs:
  - 5.1.6 Length of Runs Based on Median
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
  - 5.1.6 Length of Runs Based on Median
---

# EV_sp80090b_p041_5_1_6_length_of_runs_based_on_median_001

## Evidence text
5.1.6 Length of Runs Based on Median

This test statistic determines the length of the longest run that is constructed with respect to the median of the input data and is calculated as follows:

1. Find the median 𝑋𝑋� of S = (s1, …, sL).

2. Construct a temporary sequence 𝑆𝑆 ′ = (𝑠𝑠1′ , … , 𝑠𝑠𝐿𝐿′ ) from the input sequence S = (s1, …, sL), as −1, if 𝑠𝑠𝑖𝑖 < 𝑋𝑋� 𝑠𝑠𝑖𝑖′ = � +1, if 𝑠𝑠𝑖𝑖 ≥ 𝑋𝑋�

for i = 1, …, L.

3. The test statistic T is the length of the longest run in 𝑆𝑆 ′ . Example 6: Let the input sequence be S = (5, 15, 12, 1, 13, 9, 4). The median for this data subset is 9. Then, S ' = (–1, +1, +1, –1, +1, +1, –1). The runs are (–1), (+1, +1), (–1), (+1, +1), and (–1). The longest run has a length of 2; hence, T =2.

Handling binary data: When the input data is binary, the median of the input data is assumed to be 0.5. No additional conversion steps are required.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.6 Length of Runs Based on Median. It supports [[SP800-90B_5.1.6_Length_of_Runs_Based_on_Median|5.1.6 Length of Runs Based on Median]].

## Relations
- Parent: [[SP800-90B_5.1.6_Length_of_Runs_Based_on_Median|5.1.6 Length of Runs Based on Median]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.6_Length_of_Runs_Based_on_Median|5.1.6 Length of Runs Based on Median]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.6_Length_of_Runs_Based_on_Median|5.1.6 Length of Runs Based on Median]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.6_Length_of_Runs_Based_on_Median|5.1.6 Length of Runs Based on Median]]

## Incoming edges
- [[SP800-90B_5.1.6_Length_of_Runs_Based_on_Median|5.1.6 Length of Runs Based on Median]] -> `evidenced_by`
- [[SP800-90B_5.1.6_Length_of_Runs_Based_on_Median|5.1.6 Length of Runs Based on Median]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
