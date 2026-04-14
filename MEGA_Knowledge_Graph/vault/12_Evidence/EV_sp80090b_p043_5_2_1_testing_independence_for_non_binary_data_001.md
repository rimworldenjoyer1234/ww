---
id: evidence-sp90b-section-5-2-1-testing-independence-for-non-binary-data
title: EV_sp80090b_p043_5_2_1_testing_independence_for_non_binary_data_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 43
page_end: 44
section_refs:
  - 5.2.1 Testing Independence for Non-Binary Data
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
  - 5.2.1 Testing Independence for Non-Binary Data
---

# EV_sp80090b_p043_5_2_1_testing_independence_for_non_binary_data_001

## Evidence text
5.2.1 Testing Independence for Non-Binary Data

Given the input S = (s1, …, sL), where si ϵ A = {x1, …, xk}, the following steps are initially performed to determine the number of bins nbin needed for the chi-square tests. number of 𝑥𝑥 in 𝑆𝑆 𝑖𝑖 1. Find the proportion 𝑝𝑝𝑖𝑖 of each xi in S, i.e., 𝑝𝑝𝑖𝑖 = 𝐿𝐿 . Calculate the expected number of occurrences of each possible pair (𝑧𝑧𝑖𝑖 , 𝑧𝑧𝑗𝑗 ) in S, as 𝑒𝑒𝑖𝑖,𝑗𝑗 = 𝑝𝑝𝑖𝑖 𝑝𝑝𝑗𝑗 𝐿𝐿/2. 2. Allocate the possible (𝑧𝑧𝑖𝑖 , 𝑧𝑧𝑗𝑗 ) pairs, starting from the smallest 𝑒𝑒𝑖𝑖,𝑗𝑗 , into bins such that the expected value of each bin is at least five. The expected value of a bin is equal to the sum of the 𝑒𝑒𝑖𝑖,𝑗𝑗 values of the pairs that are included in the bin. After allocating all pairs, if the expected value of the last bin is less than five, merge the last two bins. Let nbin be the number of bins constructed using this procedure. After constructing the bins, the Chi-square test is executed as follows:

1. Let o be a list of nbin counts, each initialized to 0. For j=1 to L-1:

a. If the pair (sj, sj+1) is in bin i, increment oi by 1. b. Let j = j+2. 𝑛𝑛 (𝑜𝑜𝑖𝑖 − 𝐸𝐸(𝐵𝐵𝐵𝐵𝐵𝐵𝑖𝑖 ) )2 2. The test statistic is calculated as T = ∑𝑖𝑖=1 𝑏𝑏𝑏𝑏𝑏𝑏 𝐸𝐸(𝐵𝐵𝐵𝐵𝐵𝐵𝑖𝑖 ) . The test fails if T is greater than the critical value of the Chi-square test statistic with (nbin –1) – (k–1) = nbin –k degrees of freedom when the probability of type I error is chosen as 0.001. If the value of degrees of freedom is less than one, do not apply the test. Example 11: Let S be (2, 2, 3, 1, 3, 2, 3, 2, 1, 3, 1, 1, 2, 3, 1, 1, 2, 2, 2, 3, 3, 2, 3, 2, 3, 1, 2, 2, 3, 3, 2, 2, 2, 1, 3, 3, 3, 2, 3, 2, 1, 3, 2, 3, 1, 2, 2, 3, 1, 1, 3, 2, 3, 2, 3, 1, 2, 2, 3, 3, 2, 2, 2, 1, 3, 3, 3, 2, 3, 2, 1, 2, 2, 3, 3, 3, 2, 3, 2, 1, 2, 2, 2, 1, 3, 3, 3, 2, 3, 2, 1, 3, 2, 3, 1, 2, 2, 3, 1, 1). The alphabet consists of k = 3 values {1, 2, 3}; and p1, p2, and p3 are 0.21, 0.41 and 0.38, respectively. With L = 100, the sorted expected values are calculated as:

(zi, zj) (1,1) (1,3) (3,1) (1,2) (2,1) (3,3) (2

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 5.2.1 Testing Independence for Non-Binary Data. It supports [[SP800-90B_5.2.1_Testing_Independence_for_Non-Binary_Data|5.2.1 Testing Independence for Non-Binary Data]].

## Relations
- Parent: [[SP800-90B_5.2.1_Testing_Independence_for_Non-Binary_Data|5.2.1 Testing Independence for Non-Binary Data]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_5.2.1_Testing_Independence_for_Non-Binary_Data|5.2.1 Testing Independence for Non-Binary Data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_5.2.1_Testing_Independence_for_Non-Binary_Data|5.2.1 Testing Independence for Non-Binary Data]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_5.2.1_Testing_Independence_for_Non-Binary_Data|5.2.1 Testing Independence for Non-Binary Data]]

## Incoming edges
- [[SP800-90B_5.2.1_Testing_Independence_for_Non-Binary_Data|5.2.1 Testing Independence for Non-Binary Data]] -> `evidenced_by`
- [[SP800-90B_5.2.1_Testing_Independence_for_Non-Binary_Data|5.2.1 Testing Independence for Non-Binary Data]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
