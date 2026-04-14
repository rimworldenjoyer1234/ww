---
id: evidence-note-32
title: EV_p057_note_32_performance_justification_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 57
page_end: 57
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.5 HEALTH TESTING REVIEW
  - 2.4.1.5.1 Online Test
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
  - "Note 32 [Performance Justification]"
---

# EV_p057_note_32_performance_justification_001

## Evidence text
Note 32 [Performance Justification]

The Online Test shall be effective in the sense that it reliably detects any non- tolerable degradation of entropy and does so early enough to prevent the generation of excessive weak random numbers. To ensure this: - An acceptance region [𝐿𝐿, 𝑈𝑈] shall be defined for the chosen statistic to reliable separate 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 . - The false alarm probability (𝛼𝛼) and the silent failure probability (𝛽𝛽) shall be explicitly determined and justified. These probabilities shall be determined with respect to the sample size (window) of the Online Test and shall be as low as possible. A correct estimation of the false alarm probability (𝛼𝛼) and the silent failure probability (𝛽𝛽) shall involve performing representative stochastic simulations covering both: situations where the PTRNG operates with its parameters within 𝐴𝐴𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 and scenarios where the parameters have deviated into 𝐴𝐴𝑏𝑏𝑏𝑏𝑏𝑏 . The resulting test data shall be used to estimate these probabilities and to justify the chosen acceptance region [𝐿𝐿, 𝑈𝑈] and the window size. The estimation of both probabilities shall achieve an acceptable statistical confidence level by providing a confidence interval of at least 95%, or an equivalent uncertainty bound. The sample sizes employed for the simulation shall be justified accordingly.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.5 HEALTH TESTING REVIEW, 2.4.1.5.1 Online Test. It supports [[Note_32_Performance_Justification|Note 32 [Performance Justification]]].

## Relations
- Parent: [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_32_Performance_Justification|Note 32 [Performance Justification]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_32_Performance_Justification|Note 32 [Performance Justification]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_32_Performance_Justification|Note 32 [Performance Justification]]]

## Incoming edges
- [[Note_32_Performance_Justification|Note 32 [Performance Justification]]] -> `evidenced_by`
- [[2.4.1.5.1_Online_Test|2.4.1.5.1 Online Test]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
