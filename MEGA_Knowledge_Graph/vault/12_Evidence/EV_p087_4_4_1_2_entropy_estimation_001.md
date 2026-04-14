---
id: evidence-section-4-4-1-2-entropy-estimation
title: EV_p087_4_4_1_2_entropy_estimation_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 87
page_end: 89
section_refs:
  - 4.4.1.2 ENTROPY ESTIMATION
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 4.4.1.2 ENTROPY ESTIMATION
---

# EV_p087_4_4_1_2_entropy_estimation_001

## Evidence text
4.4.1.2 ENTROPY ESTIMATION

259. This topic defines the evaluation tests required to fulfill the CCN-NPTRNG- ENTROPY evaluation task.

4.4.1.2.1 Heuristic Analysis - The TOE shall [NPTRNG.04] rely on non-physical noise sources whose behavior shall be described by heuristic analysis that supports a conservative min-entropy ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 estimates per raw random number bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , and which follows the specific notes listed in the table below:

Heuristic Analysis CCN Class Notes Note 57 CCN-NPTRNG Note 58 Note 59

Table 25. Heuristic Analysis – Notes

Note 57 [Unpredictability Justification]

Heuristic analysis of the noise sources shall be substantiated with system-level or architectural reasoning that explains why the output is unpredictable. This justification shall: - Define the operational conditions and configuration parameters under which the noise source is expected to function as intended. - Clearly identify the origin of randomness exploited by the non-physical noise source. Note 57 [Unpredictability Justification] - Demonstrate that, if the operational conditions are met, an external attacker shall not be able to significantly degrade the entropy of the NPTRNG. - Consider realistic attack vectors, including the attacker’s ability to observe or influence the noise source.

Note 58 [Heuristic Estimate]

The heuristic analysis of the noise sources shall provide a conservative ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 estimate of the min-entropy per raw random number bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . It shall be supported by technical arguments and empirical evidence demonstrating that the estimated value does not overestimate the true entropy of the noise source. Additionally, the heuristic analysis and its associated entropy estimate shall serve as a basis for the design of the noise source, guiding the selection and tunning of entropy-relevant parameters.

Note 59 [Rigor Requirement]

In contrast to the stochastic modelling physical noise sources, the literature lacks formal foundations and br

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4.4.1.2 ENTROPY ESTIMATION. It supports [[4.4.1.2_ENTROPY_ESTIMATION|4.4.1.2 ENTROPY ESTIMATION]].

## Relations
- Parent: [[4.4.1.2_ENTROPY_ESTIMATION|4.4.1.2 ENTROPY ESTIMATION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4.4.1.2_ENTROPY_ESTIMATION|4.4.1.2 ENTROPY ESTIMATION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4.4.1.2_ENTROPY_ESTIMATION|4.4.1.2 ENTROPY ESTIMATION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4.4.1.2_ENTROPY_ESTIMATION|4.4.1.2 ENTROPY ESTIMATION]]

## Incoming edges
- [[4.4.1.2_ENTROPY_ESTIMATION|4.4.1.2 ENTROPY ESTIMATION]] -> `evidenced_by`
- [[4.4.1.2_ENTROPY_ESTIMATION|4.4.1.2 ENTROPY ESTIMATION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
