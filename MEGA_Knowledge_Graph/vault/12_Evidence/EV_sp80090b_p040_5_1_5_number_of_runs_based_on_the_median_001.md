---
id: evidence-sp90b-section-5-1-5-number-of-runs-based-on-the-median
title: EV_sp80090b_p040_5_1_5_number_of_runs_based_on_the_median_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 40
page_end: 41
section_refs:
  - 5.1.5 Number of Runs Based on the Median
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
  - 5.1.5 Number of Runs Based on the Median
---

# EV_sp80090b_p040_5_1_5_number_of_runs_based_on_the_median_001

## Evidence text
5.1.5 Number of Runs Based on the Median

This test statistic determines the number of runs that are constructed with respect to the median of the input data. Given S = (s1, …, sL), the test statistic T is calculated as follows:

1. Find the median 𝑋𝑋� of S = (s1, …, sL). 2. Construct the sequence 𝑆𝑆 ′ = (𝑠𝑠1′ , … , 𝑠𝑠𝐿𝐿′ ) where −1, if 𝑠𝑠𝑖𝑖 < 𝑋𝑋� 𝑠𝑠𝑖𝑖′ = � +1, if 𝑠𝑠𝑖𝑖 ≥ 𝑋𝑋�

for i =1, …, L.

3. The test statistic T is the number of runs in 𝑆𝑆 ′ . Example 5: Let the input sequence be S = (5, 15, 12, 1, 13, 9, 4). The median of the input sequence is 9. Then, 𝑆𝑆 ′ = (–1, +1, +1, –1, +1, +1, –1). The runs are (–1), (+1, +1), (–1), (+1, +1), and (–1). There are five runs, hence T = 5.

Handling binary data: When the input data is binary, the median of the input data is assumed to be 0.5. No additional conversion steps are required.

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.1.5 Number of Runs Based on the Median. It supports [[SP800-90B_5.1.5_Number_of_Runs_Based_on_the_Median|5.1.5 Number of Runs Based on the Median]].

## Relations
- Parent: [[SP800-90B_5.1.5_Number_of_Runs_Based_on_the_Median|5.1.5 Number of Runs Based on the Median]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.1.5_Number_of_Runs_Based_on_the_Median|5.1.5 Number of Runs Based on the Median]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.1.5_Number_of_Runs_Based_on_the_Median|5.1.5 Number of Runs Based on the Median]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.1.5_Number_of_Runs_Based_on_the_Median|5.1.5 Number of Runs Based on the Median]]

## Incoming edges
- [[SP800-90B_5.1.5_Number_of_Runs_Based_on_the_Median|5.1.5 Number of Runs Based on the Median]] -> `evidenced_by`
- [[SP800-90B_5.1.5_Number_of_Runs_Based_on_the_Median|5.1.5 Number of Runs Based on the Median]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
