---
id: concept-online-test
title: Online Test
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 18
page_end: 18
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Online Test

## Definition
88. A statistical test applied to the raw random numbers (or to random data from earlier stages of the generation process) while the PTRNG is in operation. Its objective is to detect in a timely manner any unacceptable degradation of entropy, typically caused by changes in the noise source behavior or in the environmental conditions. Upon detecting such degradation, the system must raise an alarm and prevent the output of insufficiently random data. 89. Online Test is tailored to the specific stochastic model of the PTRNG and operates over fixed-size windows of consecutive random values. Due to the finite sample size, these tests are subject to statistical limitations, such as false positives (false alarms) and false negatives (silent failures). Therefore, the choice of window size and decision thresholds must balance prompt detection with statistical reliability. 90. The effectiveness of the Online Test is defined by its ability to distinguish between normal operation (model parameters within acceptable bounds) and degraded states (parameters outside of those bounds), and to do so early enough to avoid the use of low-entropy outputs in cryptographic functions.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]], [[Health_Tests|Health Tests]]
- Children: None recorded.
- Related concepts: [[SP800-90B_Continuous_test|Continuous test]], [[Stochastic_Model|Stochastic Model]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p018_online_test_001]]

## Evidence
- Pages 18 to 18: 88. A statistical test applied to the raw random numbers (or to random data from earlier stages of the generation process) while the PTRNG is in operation. Its objective is to detect in a timely manner any unacceptable degradation of entropy, typically caused by changes in the noise source behavior or in the environmental conditions. Upon detecting such degradation, the system must raise an alarm and prevent the output of insufficiently random data. 89. Online Test is tailored to the specific stochastic model of the PTRNG and operates over fixed-size windows of consecutive random values. Du...
- Evidence notes: [[EV_p018_online_test_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p018_online_test_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `partially_equivalent_to` -> [[SP800-90B_Continuous_test|Continuous test]]
- `tailored_to` -> [[Stochastic_Model|Stochastic Model]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[Health_Tests|Health Tests]] -> `includes`
- [[EV_p018_online_test_001]] -> `references`
- [[Time-Local_Stationary|(Time-Local) Stationary]] -> `related_to`
- [[Start-Up_Test|Start-Up Test]] -> `related_to`
