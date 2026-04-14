---
id: req-edrng-01
title: EDRNG.01
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 120
page_end: 120
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.1 EDRNG IMPLEMENTATION
  - 6.4.1.1.1 Cryptographic Evaluation
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-IMPLEMENTATION/MEMeC
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# EDRNG.01

## Normative text
- The TOE shall [EDRNG.01] be evaluated in accordance with the Cryptographic Mechanisms Evaluation Methodology ([CCN-MEMeC]) at evaluation level CL2 or CL3 and, in the context of this evaluation, comply with the specific note listed in the table below:

Cryptographic Evaluation CCN Class Notes CCN-EDRNG Note 70

Table 44. Cryptographic Evaluation – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.1 EDRNG IMPLEMENTATION, 6.4.1.1.1 Cryptographic Evaluation. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.1.1_Cryptographic_Evaluation|6.4.1.1.1 Cryptographic Evaluation]], [[CCN-EDRNG-IMPLEMENTATION]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.1.1_Cryptographic_Evaluation|6.4.1.1.1 Cryptographic Evaluation]], [[CCN-EDRNG-IMPLEMENTATION]], [[CCN-EDRNG]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]]
- Standards: None recorded.
- Evidence: [[EV_p120_edrng_01_001]]

## Evidence
- Pages 120 to 120: - The TOE shall [EDRNG.01] be evaluated in accordance with the Cryptographic Mechanisms Evaluation Methodology ([CCN-MEMeC]) at evaluation level CL2 or CL3 and, in the context of this evaluation, comply with the specific note listed in the table below: Cryptographic Evaluation CCN Class Notes CCN-EDRNG Note 70 Table 44. Cryptographic Evaluation – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p120_edrng_01_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p120_edrng_01_001]]
- `part_of` -> [[6.4.1.1.1_Cryptographic_Evaluation|6.4.1.1.1 Cryptographic Evaluation]]
- `part_of` -> [[CCN-EDRNG-IMPLEMENTATION]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]]

## Incoming edges
- [[6.4.1.1.1_Cryptographic_Evaluation|6.4.1.1.1 Cryptographic Evaluation]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-IMPLEMENTATION]] -> `has_requirement`
- [[EV_p120_edrng_01_001]] -> `references`
- [[Table_44_Cryptographic_Evaluation_Notes|Table 44. Cryptographic Evaluation – Notes]] -> `summarizes`
- [[CCN-EDRNG-IMPLEMENTATION_MEMeC|CCN-EDRNG-IMPLEMENTATION/MEMeC]] -> `validates`
