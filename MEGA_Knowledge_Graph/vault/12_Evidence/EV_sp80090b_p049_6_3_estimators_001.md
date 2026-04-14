---
id: evidence-sp90b-section-6-3-estimators
title: EV_sp80090b_p049_6_3_estimators_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 49
page_end: 62
section_refs:
  - 6.3 Estimators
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
  - 6.3 Estimators
---

# EV_sp80090b_p049_6_3_estimators_001

## Evidence text
6.3 Estimators

6.3.1 The Most Common Value Estimate

This method first finds the proportion 𝑝𝑝̂ of the most common value in the input dataset, and then constructs a confidence interval for this proportion. The upper bound of the confidence interval is used to estimate the min-entropy per sample of the source.

Given the input S = (s1, …, sL), where si ϵ A = {x1, …, xk},

1. Find the proportion of the most common value 𝑝𝑝̂ in the dataset, i.e., #{𝑥𝑥𝑖𝑖 in 𝑆𝑆} 𝑝𝑝� = max 𝐿𝐿 . 𝑖𝑖

2. Calculate an upper bound on the probability of the most common value 𝑝𝑝𝑢𝑢 as

𝑝𝑝̂ (1 − 𝑝𝑝̂ ) 𝑝𝑝𝑢𝑢 = min �1, 𝑝𝑝̂ + 2.576� �, 𝐿𝐿 − 1

where 2.576 corresponds to the 𝑍𝑍(1−0.005) value. 3. The estimated min-entropy is –log2(𝑝𝑝𝑢𝑢 ). Example: If the dataset is S = (0, 1, 1, 2, 0, 1, 2, 2, 0, 1, 0, 1, 1, 0, 2, 2, 1, 0, 2, 1), with L = 20, the most common value is 1, with 𝑝𝑝̂ = 0.4. 𝑝𝑝𝑢𝑢 = 0.4 + 2.576√0.012 = 0.6895. The min-entropy estimate is −log2 (0.6822) = 0.5363.

6.3.2 The Collision Estimate

The collision estimate, proposed by Hagerty and Draper [HD12], measures the mean number of samples to the first collision in a dataset, where a collision is any repeated value. The goal of the method is to estimate the probability of the most-likely output value, based on the collision times. The method will produce a low entropy estimate for noise sources that have considerable bias toward a particular output or value (i.e., the mean time until a collision is relatively short), while producing a higher entropy estimate for a longer mean time to collision.

This entropy estimation method is only applied to binary inputs.

Given the input S = (s1, …, sL), where si ϵ A = {0,1},

1. Set v = 0, index =1. 2. Beginning with sindex, step through the input until any observed value is repeated; i.e., find the smallest j such that si = sj, for some i with index ≤ 𝑖𝑖 < 𝑗𝑗. 3. Set v = v + 1, tv = j – index + 1 and index = j + 1. 4. Repeat steps 2-3 until the end of the dataset is reached. 5. Calculate the sample me

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 6.3 Estimators. It supports [[SP800-90B_6.3_Estimators|6.3 Estimators]].

## Relations
- Parent: [[SP800-90B_6.3_Estimators|6.3 Estimators]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_6.3_Estimators|6.3 Estimators]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_6.3_Estimators|6.3 Estimators]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_6.3_Estimators|6.3 Estimators]]

## Incoming edges
- [[SP800-90B_6.3_Estimators|6.3 Estimators]] -> `evidenced_by`
- [[SP800-90B_6.3_Estimators|6.3 Estimators]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
