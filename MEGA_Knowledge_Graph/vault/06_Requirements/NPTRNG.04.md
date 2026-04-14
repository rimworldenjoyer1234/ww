---
id: req-nptrng-04
title: NPTRNG.04
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 87
page_end: 88
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.2 ENTROPY ESTIMATION
  - 4.4.1.2.1 Heuristic Analysis
requirement_ids: []
task_ids: []
test_ids:
  - CCN-NPTRNG-ENTROPY/HeuristicAnalysis
note_ids:
  - Note 57
  - Note 58
  - Note 59
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# NPTRNG.04

## Normative text
- The TOE shall [NPTRNG.04] rely on non-physical noise sources whose behavior shall be described by heuristic analysis that supports a conservative min-entropy ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 estimates per raw random number bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , and which follows the specific notes listed in the table below:

Heuristic Analysis CCN Class Notes Note 57 CCN-NPTRNG Note 58 Note 59

Table 25. Heuristic Analysis – Notes

Note 57 [Unpredictability Justification]

Heuristic analysis of the noise sources shall be substantiated with system-level or architectural reasoning that explains why the output is unpredictable. This justification shall: - Define the operational conditions and configuration parameters under which the noise source is expected to function as intended. - Clearly identify the origin of randomness exploited by the non-physical noise source. Note 57 [Unpredictability Justification] - Demonstrate that, if the operational conditions are met, an external attacker shall not be able to significantly degrade the entropy of the NPTRNG. - Consider realistic attack vectors, including the attacker’s ability to observe or influence the noise source.

Note 58 [Heuristic Estimate]

The heuristic analysis of the noise sources shall provide a conservative ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 estimate of the min-entropy per raw random number bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 . It shall be supported by technical arguments and empirical evidence demonstrating that the estimated value does not overestimate the true entropy of the noise source. Additionally, the heuristic analysis and its associated entropy estimate shall serve as a basis for the design of the noise source, guiding the selection and tunning of entropy-relevant parameters.

Note 59 [Rigor Requirement]

In contrast to the stochastic modelling physical noise sources, the literature lacks formal foundations and broadly accepted examples for the heuristic analysis of non-physical noise sources. However, the heuristic analysis described in [JEPROC] for the CPU Jitter Entropy Library can be considered a benchmark for maturity, structure, and conservativeness in heuristic analysis.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.2 ENTROPY ESTIMATION, 4.4.1.2.1 Heuristic Analysis. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]], [[CCN-NPTRNG-ENTROPY]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]], [[CCN-NPTRNG-ENTROPY]], [[CCN-NPTRNG]], [[I_ENT_NP]]
- Inputs: [[I_ENT_NP]]
- Tasks: None recorded.
- Tests: [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]]
- Standards: None recorded.
- Evidence: [[EV_p087_nptrng_04_001]]

## Evidence
- Pages 87 to 88: - The TOE shall [NPTRNG.04] rely on non-physical noise sources whose behavior shall be described by heuristic analysis that supports a conservative min-entropy ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 estimates per raw random number bit, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 , and which follows the specific notes listed in the table below: Heuristic Analysis CCN Class Notes Note 57 CCN-NPTRNG Note 58 Note 59 Table 25. Heuristic Analysis – Notes Note 57 [Unpredictability Justification] Heuristic analysis of the noise sources shall be substantiated with system-level or architectural reasoning that explains why the output is unpredictable. This...
- Evidence notes: [[EV_p087_nptrng_04_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_57_Unpredictability_Justification|Note 57 [Unpredictability Justification]]]
- `constrained_by` -> [[Note_58_Heuristic_Estimate|Note 58 [Heuristic Estimate]]]
- `constrained_by` -> [[Note_59_Rigor_Requirement|Note 59 [Rigor Requirement]]]
- `evidenced_by` -> [[EV_p087_nptrng_04_001]]
- `part_of` -> [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]]
- `part_of` -> [[CCN-NPTRNG-ENTROPY]]
- `requires_input` -> [[I_ENT_NP]]
- `validated_by` -> [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]]

## Incoming edges
- [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]] -> `has_requirement`
- [[CCN-NPTRNG]] -> `has_requirement`
- [[CCN-NPTRNG-ENTROPY]] -> `has_requirement`
- [[EV_p087_nptrng_04_001]] -> `references`
- [[Table_25_Heuristic_Analysis_Notes|Table 25. Heuristic Analysis – Notes]] -> `summarizes`
- [[I_ENT_NP]] -> `supports`
- [[CCN-NPTRNG-ENTROPY_HeuristicAnalysis|CCN-NPTRNG-ENTROPY/HeuristicAnalysis]] -> `validates`
