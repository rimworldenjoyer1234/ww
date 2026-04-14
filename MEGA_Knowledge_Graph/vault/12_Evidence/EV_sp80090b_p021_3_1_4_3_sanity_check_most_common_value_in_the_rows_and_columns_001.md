---
id: evidence-sp90b-section-3-1-4-3-sanity-check-most-common-value-in-the-rows-and-columns
title: EV_sp80090b_p021_3_1_4_3_sanity_check_most_common_value_in_the_rows_and_columns_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 21
page_end: 22
section_refs:
  - 3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns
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
  - 3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns
---

# EV_sp80090b_p021_3_1_4_3_sanity_check_most_common_value_in_the_rows_and_columns_001

## Evidence text
3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns

This test checks the frequency of the most common value in the rows and the columns of the matrix M. If this frequency is significantly greater than the expected value, given the initial entropy estimate HI calculated in Section 3.1.3, the restart test fails. In this case, the validation fails no entropy estimate is awarded. This sanity check is based on a binomial test, where there are two possible outcomes for each trial: the most frequent value or any other value is observed. The purpose of the test is to determine whether the most frequent value appears more than would be expected, given the initial entropy estimate, HI. The probability of type I error, denoted α, is set at 0.01 over the entire sanity check, where each of the 2000 binomial experiments 3 has type I error probability of 0.000 005.

Only the experiment yielding the highest count is tested. If that experiment passes the test, then the other 1999 experiments will pass as well. If any of the 2000 experiments were to fail, one of the failed experiments would be the experiment having the highest count. Therefore, it is sufficient to test the experiment with the highest count.

Given the 1000 by 1000 restart matrix and the initial entropy estimate HI, the test is performed as

follows:

1. Let p = 2−𝐻𝐻𝐼𝐼 . Let α be 0.000 005. 2. For each row (1≤ i ≤ 1000) of the matrix, count the number of occurrences of each sample present in the row. Set XRi to the highest count value for row i. Let XR be the maximum count value for all the rows, i.e., XR = max (XR1,…, XR1000). 3. For each column (1≤ i ≤ 1000) of the matrix, count the number of occurrences of each sample present in the column. Set XCi to the highest count value for column i. Let XC be the maximum count value for all the columns, i.e., XC = max (XC1,…, XC1000). 4. Let 𝑋𝑋𝑚𝑚𝑚𝑚𝑚𝑚 = max(𝑋𝑋𝑐𝑐 , 𝑋𝑋𝑅𝑅 ). 5. Calculate P(𝑋𝑋 ≥ 𝑋𝑋𝑚𝑚𝑚𝑚𝑚𝑚 ) = ∑1000 𝑗𝑗 𝑗𝑗=𝑋𝑋𝑚𝑚𝑚𝑚𝑚𝑚 � 𝑗𝑗 � 𝑝𝑝 (1 − 𝑝𝑝) 1000−𝑗𝑗 . If Pr(𝑋𝑋

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns. It supports [[SP800-90B_3.1.4.3_Sanity_Check_-_Most_Common_Value_in_the_Rows_and_Columns|3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns]].

## Relations
- Parent: [[SP800-90B_3.1.4.3_Sanity_Check_-_Most_Common_Value_in_the_Rows_and_Columns|3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_3.1.4.3_Sanity_Check_-_Most_Common_Value_in_the_Rows_and_Columns|3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_3.1.4.3_Sanity_Check_-_Most_Common_Value_in_the_Rows_and_Columns|3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_3.1.4.3_Sanity_Check_-_Most_Common_Value_in_the_Rows_and_Columns|3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns]]

## Incoming edges
- [[SP800-90B_3.1.4.3_Sanity_Check_-_Most_Common_Value_in_the_Rows_and_Columns|3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns]] -> `evidenced_by`
- [[SP800-90B_3.1.4.3_Sanity_Check_-_Most_Common_Value_in_the_Rows_and_Columns|3.1.4.3 Sanity Check - Most Common Value in the Rows and Columns]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
