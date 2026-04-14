---
id: evidence-sp90b-section-6-estimating-min-entropy
title: EV_sp80090b_p048_6_estimating_min_entropy_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 48
page_end: 62
section_refs:
  - 6 Estimating Min-Entropy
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
  - 6 Estimating Min-Entropy
---

# EV_sp80090b_p048_6_estimating_min_entropy_001

## Evidence text
6 Estimating Min-Entropy

One of the essential requirements of an entropy source is the ability to reliably create random outputs. To ensure that sufficient entropy is input to an RBG construction in SP 800-90C, the amount of entropy produced per noise source sample must be determined. This section describes generic estimation methods that will be used to test the noise source and also the conditioning component, when non-vetted conditioning components are used. It should be noted that the entropy estimation methods described in this section rely on some statistical assumptions that may not hold for all types of noise sources. The methods should not replace in-depth analysis of noise sources, but should be used to support the initial entropy estimate of the submitter (see Requirement 3 in Section 3.2.2). An example noise source analysis is provided in [HaFis15].

Each estimator takes a sequence S = (s1, …, sL) as its input, where each si comes from an output space A = {x1, …, xk} that is specified by the submitter. The estimators presented in this Recommendation follow a variety of strategies, which cover a range of assumptions about the data. For further information about the theory and origins of these estimators, see Appendix G. The estimators that are to be applied to a sequence depend on whether the data has been determined to be IID or non-IID. For IID data, the min-entropy estimation is determined as specified in Section 6.1, whereas for non-IID data, the procedures in Section 6.2 are used.

The estimators presented in this section work well when the entropy-per-sample is greater than 0.1. For alphabet sizes greater than 256, some of the estimators are not very efficient. Therefore, for efficiency purposes, the method described in Section 6.4 can be used to reduce the alphabet space of the outputs.

6.1 IID Track: Entropy Estimation for IID Data

For sources with IID outputs, the min-entropy estimation is determined using the most common value estimate descri

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 6 Estimating Min-Entropy. It supports [[SP800-90B_6_Estimating_Min-Entropy|6 Estimating Min-Entropy]].

## Relations
- Parent: [[SP800-90B_6_Estimating_Min-Entropy|6 Estimating Min-Entropy]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_6_Estimating_Min-Entropy|6 Estimating Min-Entropy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_6_Estimating_Min-Entropy|6 Estimating Min-Entropy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_6_Estimating_Min-Entropy|6 Estimating Min-Entropy]]

## Incoming edges
- [[SP800-90B_6_Estimating_Min-Entropy|6 Estimating Min-Entropy]] -> `evidenced_by`
- [[SP800-90B_6_Estimating_Min-Entropy|6 Estimating Min-Entropy]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
