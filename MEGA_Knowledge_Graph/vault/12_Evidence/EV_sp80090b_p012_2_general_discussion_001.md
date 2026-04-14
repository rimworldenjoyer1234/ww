---
id: evidence-sp90b-section-2-general-discussion
title: EV_sp80090b_p012_2_general_discussion_001
type: evidence_chunk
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
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 2 General Discussion
---

# EV_sp80090b_p012_2_general_discussion_001

## Evidence text
2 General Discussion

The three main components of a cryptographic RBG are a source of random bits (an entropy source), an algorithm for accumulating and providing random bits to the consuming applications, and a way to combine the first two components appropriately for cryptographic applications. This Recommendation describes how to design and test entropy sources. SP 800-90A describes deterministic algorithms that take an entropy input and use it to produce pseudorandom values. SP 800-90C provides the “glue” for putting the entropy source together with the algorithm to implement an RBG.

Specifying an entropy source is a complicated matter. This is partly due to confusion in the

meaning of entropy, and partly due to the fact that, while other parts of an RBG design are strictly algorithmic, entropy sources depend on physical processes that may vary from one instance of a source to another. This section discusses, in detail, both the entropy source model and the meaning of entropy.

2.1 Min-Entropy

The central mathematical concept underlying this Recommendation is entropy. Entropy is defined relative to one’s knowledge of an experiment’s output prior to observation, and reflects the uncertainty associated with predicting its value – the larger the amount of entropy, the greater the uncertainty in predicting the value of an observation. There are many possible measures for entropy; this Recommendation uses a very conservative measure known as min-entropy, which measures the effectiveness of the strategy of guessing the most likely output of the entropy source. (see Appendix D and [Cac97] for more information).

In cryptography, the unpredictability of secret values (such as cryptographic keys) is essential. The probability that a secret is guessed correctly in the first trial is related to the min-entropy of the distribution that the secret was generated from.

The min-entropy of an independent discrete random variable X that takes values from the set A={x1,x2,…,x

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 2 General Discussion. It supports [[SP800-90B_2_General_Discussion|2 General Discussion]].

## Relations
- Parent: [[SP800-90B_2_General_Discussion|2 General Discussion]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_2_General_Discussion|2 General Discussion]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_2_General_Discussion|2 General Discussion]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_2_General_Discussion|2 General Discussion]]

## Incoming edges
- [[SP800-90B_2_General_Discussion|2 General Discussion]] -> `evidenced_by`
- [[SP800-90B_2_General_Discussion|2 General Discussion]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
