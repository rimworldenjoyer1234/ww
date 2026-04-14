---
id: req-ptrng-12
title: PTRNG.12
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 56
page_end: 58
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.1 Online Test
requirement_ids: []
task_ids: []
test_ids:
  - CCN-PTRNG-HEALTH/OnlineTest
note_ids:
  - Note 31
  - Note 32
  - Note 33
  - Note 34
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-PTRNG
extraction_confidence: high
---

# PTRNG.12

## Normative text
- The TOE shall [PTRNG.12] implement an Online Test that checks the quality of the raw random numbers while the RNG is in operation, detects non-tolerable entropy defects of the raw random numbers sufficiently soon and complies with the following specific notes:

Online Test CCN Class Notes Note 31 Note 32 CCN-PTRNG Note 33 Note 34

Table 11. Online Test – Notes

Note 31 [Tailored to the Stochastic Model]

The Online Test shall be tailored to the stochastic model. This means that it shall be designed to detect whether the values of the stochastic model parameters (the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 , that should be fixed by design) are inside the set 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 while the TOE is in operation, or have deviated from it, thus generating non-tolerable entropy defects. In particular: - The null hypothesis shall state that stochastic model parameters values lie within 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . - The alternative hypothesis shall state that the stochastic model parameters values lie within 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 . - To decide between these hypotheses, the Online Test shall compute, for each window of 𝑚𝑚 consecutive raw random numbers, a test value 𝑐𝑐 = 𝜉𝜉(𝑟𝑟1 , … , 𝑟𝑟ₘ) using a test function 𝜉𝜉 specifically adjusted to the stochastic model. Note 31 [Tailored to the Stochastic Model] - The Online Test shall raise an alarm based on decision thresholds (cutoff values) defining the acceptance region for the test value.

Note 32 [Performance Justification]

The Online Test shall be effective in the sense that it reliably detects any non- tolerable degradation of entropy and does so early enough to prevent the generation of excessive weak random numbers. To ensure this: - An acceptance region [𝐿𝐿, 𝑈𝑈] shall be defined for the chosen statistic to reliable separate 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 . - The false alarm probability (𝛼𝛼) and the silent failure probability (𝛽𝛽) shall be explicitly determined and justified. These probabilities shall be determined with respect to the sample size (window) of the Online Test and shall be as low as possible. A correct estimation of the false alarm probability (𝛼𝛼) and the silent failure probability (𝛽𝛽) shall involve performing representative stochastic simulations covering both: situations where the PTRNG operates with its parameters within 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and scenarios where the parameters have deviated into 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 . The resulting test data shall be used to estimate these probabilities and to justify the chosen acceptance region [𝐿𝐿, 𝑈𝑈] and the window size. The estimation of both probabilities shall achieve an acceptable statistical confidence level by providing a confidence interval of at least 95%, or an equivalent uncertainty bound. The sample sizes employed for the simulation shall be justified accordingly.

Note 33 [Testing Real Parameters]

The Online Test may be designed to detect whether the parameter values while the TOE is in operation lie within 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 instead of the full set 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 , provided that it has been demonstrated that 𝐴𝐴𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 ⊆ 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . This can allow for more efficient Online Test.

Note 34 [Sufficiently Soon]

To ensure that any non-tolerable parameter deviation is detected sufficiently soon, the Online Test shall be executed continuously during operation of the PTRNG. Note 34 [Sufficiently Soon] Moreover, the size of the Online Test window shall be selected and justified to provide a balance between statistical reliability and timely detection, so that parameter drifts do not go undetected for an unacceptable duration.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.1 Online Test. It is associated with CCN-PTRNG.

## Relations
- Parent: [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]], [[CCN-PTRNG-HEALTH]], [[CCN-PTRNG]], [[I_HEALTH]]
- Inputs: [[I_HEALTH]]
- Tasks: None recorded.
- Tests: [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]]
- Standards: None recorded.
- Evidence: [[EV_p056_ptrng_12_001]]

## Evidence
- Pages 56 to 58: - The TOE shall [PTRNG.12] implement an Online Test that checks the quality of the raw random numbers while the RNG is in operation, detects non-tolerable entropy defects of the raw random numbers sufficiently soon and complies with the following specific notes: Online Test CCN Class Notes Note 31 Note 32 CCN-PTRNG Note 33 Note 34 Table 11. Online Test – Notes Note 31 [Tailored to the Stochastic Model] The Online Test shall be tailored to the stochastic model. This means that it shall be designed to detect whether the values of the stochastic model parameters (the physical parameters {𝑝𝑝𝑖𝑖...
- Evidence notes: [[EV_p056_ptrng_12_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_31_Tailored_to_the_Stochastic_Model|Note 31 [Tailored to the Stochastic Model]]]
- `constrained_by` -> [[Note_32_Performance_Justification|Note 32 [Performance Justification]]]
- `constrained_by` -> [[Note_33_Testing_Real_Parameters|Note 33 [Testing Real Parameters]]]
- `constrained_by` -> [[Note_34_Sufficiently_Soon|Note 34 [Sufficiently Soon]]]
- `evidenced_by` -> [[EV_p056_ptrng_12_001]]
- `part_of` -> [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]]
- `part_of` -> [[CCN-PTRNG-HEALTH]]
- `requires_input` -> [[I_HEALTH]]
- `validated_by` -> [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]]

## Incoming edges
- [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]] -> `has_requirement`
- [[CCN-PTRNG]] -> `has_requirement`
- [[CCN-PTRNG-HEALTH]] -> `has_requirement`
- [[EV_p056_ptrng_12_001]] -> `references`
- [[Table_11_Online_Test_Notes|Table 11. Online Test – Notes]] -> `summarizes`
- [[I_HEALTH]] -> `supports`
- [[CCN-PTRNG-HEALTH_OnlineTest|CCN-PTRNG-HEALTH/OnlineTest]] -> `validates`
