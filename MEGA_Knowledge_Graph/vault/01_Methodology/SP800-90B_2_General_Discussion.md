---
id: sp90b-section-2-general-discussion
title: 2 General Discussion
type: section
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 12
page_end: 16
section_refs:
  - 2 General Discussion
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 2 General Discussion

## Definition
2 General Discussion

The three main components of a cryptographic RBG are a source of random bits (an entropy source), an algorithm for accumulating and providing random bits to the consuming applications, and a way to combine the first two components appropriately for cryptographic applications. This Recommendation describes how to design and test entropy sources. SP 800-90A describes deterministic algorithms that take an entropy input and use it to produce pseudorandom values. SP 800-90C provides the “glue” for putting the entropy source together with the algorithm to implement an RBG.

Specifying an entropy source is a complicated matter. This is partly due to confusion in the

meaning of entropy, and partly due to the fact that, while other parts of an RBG design are strictly algorithmic, entropy sources depend on physical processes that may vary from one instance of a source to another. This section discusses, in detail, both the entropy source model and the meaning of entropy.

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
This section is grounded in SP 800-90B and traced to 2 General Discussion.

## Relations
- Parent: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]], [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]], [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]], [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]], [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]], [[EV_sp80090b_p012_2_general_discussion_001]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p012_2_general_discussion_001]]

## Evidence
- Pages 12 to 16: 2 General Discussion The three main components of a cryptographic RBG are a source of random bits (an entropy source), an algorithm for accumulating and providing random bits to the consuming applications, and a way to combine the first two components appropriately for cryptographic applications. This Recommendation describes how to design and test entropy sources. SP 800-90A describes deterministic algorithms that take an entropy input and use it to produce pseudorandom values. SP 800-90C provides the “glue” for putting the entropy source together with the algorithm to implement an RBG. Sp...
- Evidence notes: [[EV_sp80090b_p012_2_general_discussion_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- `evidenced_by` -> [[EV_sp80090b_p012_2_general_discussion_001]]
- `has_section` -> [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]]
- `has_section` -> [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]]
- `has_section` -> [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]]
- `has_section` -> [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]]
- `has_section` -> [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]]
- `includes` -> [[EV_sp80090b_p012_2_general_discussion_001]]

## Incoming edges
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_section`
- [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]] -> `part_of`
- [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]] -> `part_of`
- [[SP800-90B_2.2.2_Conditioning_Component|2.2.2 Conditioning Component]] -> `part_of`
- [[SP800-90B_2.2.3_Health_Tests|2.2.3 Health Tests]] -> `part_of`
- [[SP800-90B_2.3_Conceptual_Interfaces|2.3 Conceptual Interfaces]] -> `part_of`
- [[EV_sp80090b_p012_2_general_discussion_001]] -> `references`
