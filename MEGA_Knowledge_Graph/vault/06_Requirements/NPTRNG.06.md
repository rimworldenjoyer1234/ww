---
id: req-nptrng-06
title: NPTRNG.06
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 90
page_end: 91
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.3 HEALTH TESTING REVIEW
  - 4.4.1.3.1 Continuous Tests
requirement_ids: []
task_ids: []
test_ids:
  - CCN-NPTRNG-HEALTH/ContinuousTest
note_ids:
  - Note 61
  - Note 62
  - Note 63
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

# NPTRNG.06

## Normative text
- The TOE shall [NPTRNG.06] implement continuous tests that check the quality of the raw random numbers while the TOE is in operation, aiming to detect entropy degradation and catastrophic failures in its underlying noise sources, and comply with the following specific notes:

Continuous Test CCN Class Notes Note 61 CCN-NPTRNG Note 62 Note 63 Table 27. Continuous Test – Notes

Note 61 [Continuous Tests Specifications]

The continuous tests shall include: - A test aiming to detect whether some value is consecutively repeated many more times than expected. This shall consist of one of the following: o The Repetition Count Test defined in Section 4.4.1 from [SP 800- 90B]. It is designed to quickly detect catastrophic failures that cause the noise source to become "stuck" on a single output value for a long period of time. o A developer-defined test that meets the requirements for a substitution of the Repetition Count Test, as described in Section 4.5 from [SP 800-90B]. - A test aiming to detect whether some value becomes much more common in the sequence of noise source outputs than expected, given the assessed entropy per sample of the source. This shall consist of one of the following: o The Adaptive Proportion Test defined in Section 4.4.2 from [SP 800-90B]. It is designed to detect a large loss of entropy. o A developer-defined test that meets the requirements for a substitution of the Adaptive Proportion Test, as described in Section 4.5 from [SP 800-90B]. Note 61 [Continuous Tests Specifications] In addition, the selected continuous tests shall comply with the requirements specified in Section 4.3 from [SP 800-90B].

Note 62 [Failure Modes]

The design of the implemented continuous tests shall be justified by a detailed study of all possible noise source failure modes. This study shall identify technically plausible failure scenarios, describe their impact on the raw random numbers and explain how each scenario is reliably detected by the tests. This study shall be based on (or be part of) the heuristic analysis of the noise sources evaluated by the CCN-NPTRNG-ENTROPY/HeuristicAnalysis evaluation test.

Note 63 [Performance Justification - NP]

Continuous tests shall be effective in the sense that they reliably detect any non-tolerable degradation of entropy or a catastrophic failure and do so early enough to prevent the generation of excessive weak internal random numbers. For each implemented continuous test: - Reasonable false alarm and silent failures probabilities shall be selected, denoted by 𝛼𝛼 and 𝛽𝛽, respectively, based on the details of the TOE and its consuming application. In any case, the false alarm probability shall be between 2−20 and 2−40 - Cutoff values shall be derived from 𝛼𝛼 and the min-entropy per raw ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 random number bit estimate, ℎ𝑟𝑟𝑟𝑟𝑟𝑟 .

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.3 HEALTH TESTING REVIEW, 4.4.1.3.1 Continuous Tests. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]], [[CCN-NPTRNG-HEALTH]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]], [[CCN-NPTRNG-HEALTH]], [[CCN-NPTRNG]], [[I_HEALTH_NP]]
- Inputs: [[I_HEALTH_NP]]
- Tasks: None recorded.
- Tests: [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]]
- Standards: None recorded.
- Evidence: [[EV_p090_nptrng_06_001]]

## Evidence
- Pages 90 to 91: - The TOE shall [NPTRNG.06] implement continuous tests that check the quality of the raw random numbers while the TOE is in operation, aiming to detect entropy degradation and catastrophic failures in its underlying noise sources, and comply with the following specific notes: Continuous Test CCN Class Notes Note 61 CCN-NPTRNG Note 62 Note 63 Table 27. Continuous Test – Notes Note 61 [Continuous Tests Specifications] The continuous tests shall include: - A test aiming to detect whether some value is consecutively repeated many more times than expected. This shall consist of one of the follow...
- Evidence notes: [[EV_p090_nptrng_06_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_61_Continuous_Tests_Specifications|Note 61 [Continuous Tests Specifications]]]
- `constrained_by` -> [[Note_62_Failure_Modes|Note 62 [Failure Modes]]]
- `constrained_by` -> [[Note_63_Performance_Justification_-_NP|Note 63 [Performance Justification - NP]]]
- `evidenced_by` -> [[EV_p090_nptrng_06_001]]
- `part_of` -> [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]]
- `part_of` -> [[CCN-NPTRNG-HEALTH]]
- `requires_input` -> [[I_HEALTH_NP]]
- `validated_by` -> [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]]

## Incoming edges
- [[4.4.1.3.1_Continuous_Tests|4.4.1.3.1 Continuous Tests]] -> `has_requirement`
- [[CCN-NPTRNG]] -> `has_requirement`
- [[CCN-NPTRNG-HEALTH]] -> `has_requirement`
- [[EV_p090_nptrng_06_001]] -> `references`
- [[Table_27_Continuous_Test_Notes|Table 27. Continuous Test – Notes]] -> `summarizes`
- [[I_HEALTH_NP]] -> `supports`
- [[CCN-NPTRNG-HEALTH_ContinuousTest|CCN-NPTRNG-HEALTH/ContinuousTest]] -> `validates`
