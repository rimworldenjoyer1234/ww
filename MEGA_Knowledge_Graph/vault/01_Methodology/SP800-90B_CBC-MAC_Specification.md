---
id: sp90b-section-cbc-mac-specification
title: CBC-MAC Specification
type: section
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 81
page_end: 84
section_refs:
  - CBC-MAC Specification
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

# CBC-MAC Specification

## Definition
CBC-MAC Specification

CBC-MAC using a 128-bit approved block-cipher algorithm is one of the vetted conditioning components. This CBC-MAC construction shall not be used for any other purpose than as the algorithm for a conditioning component, as specified in Section 3.1.5.1.1. The following notation is used for the construction.

Let E(Key, input_string) represent the approved encryption algorithm, with a Key and an input_string as input parameters. The length of the input_string shall be an integer multiple of the output length n of the block-cipher algorithm and shall always be the same length (i.e., variable length strings shall not be used as input).

Let n be the length (in bits) of the output block of the approved block cipher algorithm, and let w be the number of n-bit blocks in the input_string.

Let output_string be the n-bit output of CBC-MAC.

CBC-MAC: Input: bitstring Key, input_string. Output: bitstring output_string. Process: 1. Let 𝑠𝑠0 , 𝑠𝑠1 , … 𝑠𝑠𝑤𝑤−1 be the sequence of blocks formed by dividing input string into n-bit blocks; i.e., each 𝑠𝑠𝑖𝑖 consists of n bits. 2. V = 0. 3. For i = 0 to w − 1 V = E(Key, V ⊕ 𝑠𝑠𝑖𝑖 ). 4. Output V as the CBC-MAC output. Different Strategies for Entropy Estimation

Each of the estimation methods presented in Section 6 follows one of two approaches to estimating min-entropy. The first approach is based on entropic statistics, first described for IID data in [HD12], and later applied to non-IID data [HD12]. The second approach is based on predictors, first described in [Kel15].

G.1 Entropic Statistics

The entropic statistics presented in [HD12], each designed to compute a different statistic on the samples, provide information about the structure of the data: collision, compression, and Markov. While the estimators (except for the Markov) were originally designed for application to

independent outputs, the tests have performed well when applied to data with dependencies.

The estimators assume that a probability distribution describes the output of a random noise source, but that the probability distribution is unknown. The goal of each estimator is to reveal information about the unknown distribution, based on a statistical measurement.

The collision and compression estimators in Section 6 each solve an equation for an unknown parameter, where the equation is different for each estimator. These equations come from the target statistic’s expected value using a near-uniform distribution, which provides a lower bound for min- entropy. A near-uniform distribution is an instance of a one-parameter family of probability distributions parameterized by p, Pp:

𝑝𝑝, if 𝑖𝑖 = 0 𝑃𝑃𝑝𝑝 (𝑖𝑖) = �1 − 𝑝𝑝 , otherwise 𝑘𝑘 − 1 1−𝑝𝑝 1 where k is the number of states in the output space, and 𝑝𝑝 ≥ 𝑘𝑘−1, which is the case when 𝑝𝑝 ≥ 𝑘𝑘. In other words, one output state has the maximum probability, and the remaining output states are equally likely. For more information, see [HD12].

G.1.1 Approximation of 𝐅𝐅(𝟏𝟏/𝐳𝐳)

The funct

## Role in Source Document
This section is grounded in SP 800-90B and traced to CBC-MAC Specification.

## Relations
- Parent: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: [[EV_sp80090b_p081_cbc_mac_specification_001]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p081_cbc_mac_specification_001]]

## Evidence
- Pages 81 to 84: CBC-MAC Specification CBC-MAC using a 128-bit approved block-cipher algorithm is one of the vetted conditioning components. This CBC-MAC construction shall not be used for any other purpose than as the algorithm for a conditioning component, as specified in Section 3.1.5.1.1. The following notation is used for the construction. Let E(Key, input_string) represent the approved encryption algorithm, with a Key and an input_string as input parameters. The length of the input_string shall be an integer multiple of the output length n of the block-cipher algorithm and shall always be the same len...
- Evidence notes: [[EV_sp80090b_p081_cbc_mac_specification_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- `evidenced_by` -> [[EV_sp80090b_p081_cbc_mac_specification_001]]
- `includes` -> [[EV_sp80090b_p081_cbc_mac_specification_001]]

## Incoming edges
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_section`
- [[EV_sp80090b_p081_cbc_mac_specification_001]] -> `references`
