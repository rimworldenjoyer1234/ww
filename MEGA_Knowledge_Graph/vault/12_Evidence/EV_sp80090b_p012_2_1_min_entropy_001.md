---
id: evidence-sp90b-section-2-1-min-entropy
title: EV_sp80090b_p012_2_1_min_entropy_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 12
page_end: 14
section_refs:
  - 2.1 Min-Entropy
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
  - 2.1 Min-Entropy
---

# EV_sp80090b_p012_2_1_min_entropy_001

## Evidence text
2.1 Min-Entropy

The central mathematical concept underlying this Recommendation is entropy. Entropy is defined relative to one’s knowledge of an experiment’s output prior to observation, and reflects the uncertainty associated with predicting its value – the larger the amount of entropy, the greater the uncertainty in predicting the value of an observation. There are many possible measures for entropy; this Recommendation uses a very conservative measure known as min-entropy, which measures the effectiveness of the strategy of guessing the most likely output of the entropy source. (see Appendix D and [Cac97] for more information).

In cryptography, the unpredictability of secret values (such as cryptographic keys) is essential. The probability that a secret is guessed correctly in the first trial is related to the min-entropy of the distribution that the secret was generated from.

The min-entropy of an independent discrete random variable X that takes values from the set A={x1,x2,…,xk} with probability Pr(X=xi) = pi for i =1,…,k is defined as

𝐻𝐻 = min (−log 2 𝑝𝑝𝑖𝑖 ), 1≤𝑖𝑖≤𝑘𝑘

= − log 2 max 𝑝𝑝𝑖𝑖 . 1≤𝑖𝑖≤𝑘𝑘

If X has min-entropy H, then the probability of observing any particular value for X is no greater than 2 −H. The maximum possible value for the min-entropy of a random variable with k distinct values is log2 k, which is attained when the random variable has a uniform probability distribution, i.e., p1 = p2 =…= pk =1/k. 2.2 The Entropy Source Model

This section describes the entropy source model in detail. Figure 1 illustrates the model that this Recommendation uses to describe an entropy source and its components, which consist of a noise source, an optional conditioning component and a health testing component.

Figure 1 Entropy Source Model

2.2.1 Noise Source

The noise source is the root of security for the entropy source and for the RBG as a whole. This is the component that contains the non-deterministic, entropy-providing process that is ultimately resp

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 2.1 Min-Entropy. It supports [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]].

## Relations
- Parent: [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]]

## Incoming edges
- [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]] -> `evidenced_by`
- [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
