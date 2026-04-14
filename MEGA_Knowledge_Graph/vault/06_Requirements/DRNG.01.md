---
id: req-drng-01
title: DRNG.01
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 102
page_end: 103
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.1 DRNG IMPLEMENTATION
  - 5.4.1.1.1 Cryptographic Evaluation
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-IMPLEMENTATION/MEMeC
note_ids:
  - Note 70
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# DRNG.01

## Normative text
- The TOE shall [DRNG.01] be evaluated in accordance with the Cryptographic Mechanisms Evaluation Methodology ([CCN-MEMeC]) at evaluation level CL2 or CL3 and, in the context of this evaluation, comply with the specific note listed in the table below:

Cryptographic Evaluation CCN Class Notes CCN-DRNG Note 70

Table 32. Cryptographic Evaluation – Notes Note 70 [Self-Tests]

As part of the CCN-SELFTEST evaluation task defined in the [CCN-MEMeC] methodology, the TOE shall execute the implemented self-tests prior to the output of any internal random number.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.1 DRNG IMPLEMENTATION, 5.4.1.1.1 Cryptographic Evaluation. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]], [[CCN-DRNG-IMPLEMENTATION]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]], [[CCN-DRNG-IMPLEMENTATION]], [[CCN-DRNG]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]]
- Standards: None recorded.
- Evidence: [[EV_p102_drng_01_001]]

## Evidence
- Pages 102 to 103: - The TOE shall [DRNG.01] be evaluated in accordance with the Cryptographic Mechanisms Evaluation Methodology ([CCN-MEMeC]) at evaluation level CL2 or CL3 and, in the context of this evaluation, comply with the specific note listed in the table below: Cryptographic Evaluation CCN Class Notes CCN-DRNG Note 70 Table 32. Cryptographic Evaluation – Notes Note 70 [Self-Tests] As part of the CCN-SELFTEST evaluation task defined in the [CCN-MEMeC] methodology, the TOE shall execute the implemented self-tests prior to the output of any internal random number. - The tester shall perform the followin...
- Evidence notes: [[EV_p102_drng_01_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_70_Self-Tests|Note 70 [Self-Tests]]]
- `evidenced_by` -> [[EV_p102_drng_01_001]]
- `part_of` -> [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]]
- `part_of` -> [[CCN-DRNG-IMPLEMENTATION]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]]

## Incoming edges
- [[5.4.1.1.1_Cryptographic_Evaluation|5.4.1.1.1 Cryptographic Evaluation]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-IMPLEMENTATION]] -> `has_requirement`
- [[EV_p102_drng_01_001]] -> `references`
- [[Table_32_Cryptographic_Evaluation_Notes|Table 32. Cryptographic Evaluation – Notes]] -> `summarizes`
- [[CCN-DRNG-IMPLEMENTATION_MEMeC|CCN-DRNG-IMPLEMENTATION/MEMeC]] -> `validates`
