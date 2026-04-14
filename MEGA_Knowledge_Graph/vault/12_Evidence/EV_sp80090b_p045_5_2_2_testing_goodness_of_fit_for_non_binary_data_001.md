---
id: evidence-sp90b-section-5-2-2-testing-goodness-of-fit-for-non-binary-data
title: EV_sp80090b_p045_5_2_2_testing_goodness_of_fit_for_non_binary_data_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 45
page_end: 45
section_refs:
  - 5.2.2 Testing Goodness-of-fit for Non-Binary Data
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
  - 5.2.2 Testing Goodness-of-fit for Non-Binary Data
---

# EV_sp80090b_p045_5_2_2_testing_goodness_of_fit_for_non_binary_data_001

## Evidence text
5.2.2 Testing Goodness-of-fit for Non-Binary Data

The test checks whether the distribution of samples is identical for different parts of the input. Given the input S = (s1, …, sL), where si ϵ A = {x1, …, xk}, perform the following steps to calculate the number of bins nbin for the test.

1. Let 𝑐𝑐𝑖𝑖 be the number of occurrences of xi in the entire dataset S, and let 𝑒𝑒𝑖𝑖 = 𝑐𝑐𝑖𝑖 /10, for 1 ≤ i ≤ k. Note that ci is divided by ten because S will be partitioned into ten data subsets. 2. Let List[i] be the sample value with the ith smallest 𝑒𝑒𝑖𝑖 (e.g., List[1] has the smallest value for 𝑒𝑒𝑖𝑖 ; 𝐿𝐿𝐿𝐿𝐿𝐿𝐿𝐿[2] has the next smallest value, etc.) 3. Starting from List[1], allocate the sample values into bins. Assign consecutive List[i] values to

a bin until the sum of the 𝑒𝑒𝑖𝑖 for those binned items is at least five, then begin assigning the following List[i] value(s) to the next bin. If the expected value of the last bin is less than five, merge the last two bins. Let nbin be the number of bins constructed after this procedure. 4. Let Ei be the expected number of sample values in Bin i; Ei is the sum of the ei for the listed items in that bin. For example, if Bin 1 contains (x1, x10 and x50), then E1 = e1 + e10 + e50. Example 12: Let the number of distinct sample values k be 4; and let c1 = 43, c2 = 55, c3 = 52 and c4=10. After partitioning the entire input sequence into 10 parts, the expected value of each sample becomes e1 = 4.3, e2 = 5.5, e3 = 5.2 and e4 = 1. The sample list starting with the smallest expected value is formed as List = [4, 1, 3, 2]. The first bin contains sample 4 and 1, and the expected value of Bin 1 becomes 5.3 (= e4+e1). The second bin contains sample 3, and the last bin contains sample 2. Since the expected value of the last bin is greater than five, no additional merging is necessary. Given nbin, Ei and list of samples for each bin, the chi-square goodness-of-fit test is executed as follows: 𝐿𝐿 1. Partition S into ten non-overlapping sequences of l

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.2.2 Testing Goodness-of-fit for Non-Binary Data. It supports [[SP800-90B_5.2.2_Testing_Goodness-of-fit_for_Non-Binary_Data|5.2.2 Testing Goodness-of-fit for Non-Binary Data]].

## Relations
- Parent: [[SP800-90B_5.2.2_Testing_Goodness-of-fit_for_Non-Binary_Data|5.2.2 Testing Goodness-of-fit for Non-Binary Data]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.2.2_Testing_Goodness-of-fit_for_Non-Binary_Data|5.2.2 Testing Goodness-of-fit for Non-Binary Data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.2.2_Testing_Goodness-of-fit_for_Non-Binary_Data|5.2.2 Testing Goodness-of-fit for Non-Binary Data]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.2.2_Testing_Goodness-of-fit_for_Non-Binary_Data|5.2.2 Testing Goodness-of-fit for Non-Binary Data]]

## Incoming edges
- [[SP800-90B_5.2.2_Testing_Goodness-of-fit_for_Non-Binary_Data|5.2.2 Testing Goodness-of-fit for Non-Binary Data]] -> `evidenced_by`
- [[SP800-90B_5.2.2_Testing_Goodness-of-fit_for_Non-Binary_Data|5.2.2 Testing Goodness-of-fit for Non-Binary Data]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
