---
id: evidence-section-2-4-1-5-health-testing-review
title: EV_p056_2_4_1_5_health_testing_review_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 56
page_end: 61
section_refs:
  - 2.4.1.5 HEALTH TESTING REVIEW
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
  - 2.4.1.5 HEALTH TESTING REVIEW
---

# EV_p056_2_4_1_5_health_testing_review_001

## Evidence text
2.4.1.5 HEALTH TESTING REVIEW

197. This topic defines the evaluation tests required to fulfill the CCN-PTRNG-HEALTH evaluation task.

2.4.1.5.1 Online Test - The TOE shall [PTRNG.12] implement an Online Test that checks the quality of the raw random numbers while the RNG is in operation, detects non-tolerable entropy defects of the raw random numbers sufficiently soon and complies with the following specific notes:

Online Test CCN Class Notes Note 31 Note 32 CCN-PTRNG Note 33 Note 34

Table 11. Online Test – Notes

Note 31 [Tailored to the Stochastic Model]

The Online Test shall be tailored to the stochastic model. This means that it shall be designed to detect whether the values of the stochastic model parameters (the physical parameters {𝑝𝑝𝑖𝑖 }𝑛𝑛𝑖𝑖=1 and the design parameters {𝑞𝑞𝑖𝑖 }𝑚𝑚 𝑖𝑖=1 , that should be fixed by design) are inside the set 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 while the TOE is in operation, or have deviated from it, thus generating non-tolerable entropy defects. In particular: - The null hypothesis shall state that stochastic model parameters values lie within 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 . - The alternative hypothesis shall state that the stochastic model parameters values lie within 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 . - To decide between these hypotheses, the Online Test shall compute, for each window of 𝑚𝑚 consecutive raw random numbers, a test value 𝑐𝑐 = 𝜉𝜉(𝑟𝑟1 , … , 𝑟𝑟ₘ) using a test function 𝜉𝜉 specifically adjusted to the stochastic model. Note 31 [Tailored to the Stochastic Model] - The Online Test shall raise an alarm based on decision thresholds (cutoff values) defining the acceptance region for the test value.

Note 32 [Performance Justification]

The Online Test shall be effective in the sense that it reliably detects any non- tolerable degradation of entropy and does so early enough to prevent the generation of excessive weak random numbers. To ensure this: - An acceptance region [𝐿𝐿, 𝑈𝑈] shall be defined for the chosen statistic to reliable separate 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 . - The false alarm pro

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.4.1.5 HEALTH TESTING REVIEW. It supports [[2.4.1.5_HEALTH_TESTING_REVIEW|2.4.1.5 HEALTH TESTING REVIEW]].

## Relations
- Parent: [[2.4.1.5_HEALTH_TESTING_REVIEW|2.4.1.5 HEALTH TESTING REVIEW]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.4.1.5_HEALTH_TESTING_REVIEW|2.4.1.5 HEALTH TESTING REVIEW]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.4.1.5_HEALTH_TESTING_REVIEW|2.4.1.5 HEALTH TESTING REVIEW]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.4.1.5_HEALTH_TESTING_REVIEW|2.4.1.5 HEALTH TESTING REVIEW]]

## Incoming edges
- [[2.4.1.5_HEALTH_TESTING_REVIEW|2.4.1.5 HEALTH TESTING REVIEW]] -> `evidenced_by`
- [[2.4.1.5_HEALTH_TESTING_REVIEW|2.4.1.5 HEALTH TESTING REVIEW]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
