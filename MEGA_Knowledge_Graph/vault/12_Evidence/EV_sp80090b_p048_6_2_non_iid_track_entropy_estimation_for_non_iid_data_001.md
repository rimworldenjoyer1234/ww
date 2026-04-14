---
id: evidence-sp90b-section-6-2-non-iid-track-entropy-estimation-for-non-iid-data
title: EV_sp80090b_p048_6_2_non_iid_track_entropy_estimation_for_non_iid_data_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 48
page_end: 49
section_refs:
  - "6.2 Non-IID Track: Entropy Estimation for Non-IID Data"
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
  - "6.2 Non-IID Track: Entropy Estimation for Non-IID Data"
---

# EV_sp80090b_p048_6_2_non_iid_track_entropy_estimation_for_non_iid_data_001

## Evidence text
6.2 Non-IID Track: Entropy Estimation for Non-IID Data

Many viable noise sources fail to produce IID outputs. Moreover, some sources may have dependencies that are beyond the ability of the tester to address. To derive any utility out of such sources, a diverse and conservative set of entropy tests are required. Testing sequences with dependent values may result in overestimates of entropy. However, a large, diverse battery of estimates minimizes the probability that such a source’s entropy is greatly overestimated.

11 However, it is possible for this estimate to slightly underestimate the true min-entropy. It is believed that this underestimation is

likely to not exceed one bit because of the relationship between min-entropy and the expected guessing work derived in Appendix D. Of course, such an underestimate would not indicate that a guessing attack that ignores dependencies could be less costly than one that takes the dependencies into account. As an example, consider a data sample consisting of pairs of bytes generated from the joint distribution on two bytes X and Y, each having possible values A and B, where Pr(X=A, Y=A)=0.104, Pr(X=A,Y=B)=0.332, Pr(X=B,Y=A)=0.239, and Pr(X=B,Y=B)=0.325. The min-entropy according to the MCV estimator is 0.712, while the true min-entropy is 0.795. For non-IID data, the following estimators shall be calculated on the outputs of the noise source and outputs of any conditioning component that is not listed in Section 3.1.5.1.1, and the minimum of all the estimates is taken as the entropy assessment of the entropy source for this Recommendation:

- The Most Common Value Estimate (Section 6.3.1), - The Collision Estimate (Section 6.3.2), - The Markov Estimate (Section 6.3.3), - The Compression Estimate (Section 6.3.4), - The t-Tuple Estimate (Section 6.3.5),

- The Longest Repeated Substring (LRS) Estimate (Section 6.3.6), - The Multi Most Common in Window Prediction Estimate (Section 6.3.7), - The Lag Prediction Estimate (Secti

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 6.2 Non-IID Track: Entropy Estimation for Non-IID Data. It supports [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]].

## Relations
- Parent: [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]]

## Incoming edges
- [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]] -> `evidenced_by`
- [[SP800-90B_6.2_Non-IID_Track_Entropy_Estimation_for_Non-IID_Data|6.2 Non-IID Track: Entropy Estimation for Non-IID Data]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
