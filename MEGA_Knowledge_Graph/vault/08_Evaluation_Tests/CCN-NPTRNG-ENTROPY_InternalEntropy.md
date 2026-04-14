---
id: test-ccn-nptrng-entropy-internalentropy
title: CCN-NPTRNG-ENTROPY/InternalEntropy
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 89
page_end: 89
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.2 ENTROPY ESTIMATION
  - 4.4.1.2.2 Internal Random Numbers Entropy
requirement_ids: []
task_ids:
  - CCN-NPTRNG-ENTROPY
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# CCN-NPTRNG-ENTROPY/InternalEntropy

## Procedural description
CCN-NPTRNG-ENTROPY/InternalEntropy Inputs

Verify, using I_ENT_NP, that: - The TOE generates internal random numbers for which the min-entropy per bit is greater than or equal to 0.98. - The TOE complies with the specific note listed in Table 26. I_ENT_NP In order to do so, the tester shall review the evidence provided in I_ENT, verify the validity of the methods used to support the justification, and reproduce the results by applying those methods.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.2 ENTROPY ESTIMATION, 4.4.1.2.2 Internal Random Numbers Entropy. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[NPTRNG.05]]
- Inputs: [[I_ENT]], [[I_ENT_NP]]
- Tasks: None recorded.
- Tests: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]], [[CCN-NPTRNG-ENTROPY]]
- Standards: None recorded.
- Evidence: [[EV_p089_ccn_nptrng_entropy_internalentropy_001]]

## Evidence
- Pages 89 to 89: CCN-NPTRNG-ENTROPY/InternalEntropy Inputs Verify, using I_ENT_NP, that: - The TOE generates internal random numbers for which the min-entropy per bit is greater than or equal to 0.98. - The TOE complies with the specific note listed in Table 26. I_ENT_NP In order to do so, the tester shall review the evidence provided in I_ENT, verify the validity of the methods used to support the justification, and reproduce the results by applying those methods.
- Evidence notes: [[EV_p089_ccn_nptrng_entropy_internalentropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_60_Entropy_Content|Note 60 [Entropy Content]]]
- `evidenced_by` -> [[EV_p089_ccn_nptrng_entropy_internalentropy_001]]
- `part_of` -> [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]]
- `requires_input` -> [[I_ENT]]
- `requires_input` -> [[I_ENT_NP]]
- `validates` -> [[NPTRNG.05]]

## Incoming edges
- [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]] -> `has_test`
- [[CCN-NPTRNG-ENTROPY]] -> `has_test`
- [[EV_p089_ccn_nptrng_entropy_internalentropy_001]] -> `references`
- [[Table_26_Entropy_Estimation_Notes|Table 26. Entropy Estimation – Notes]] -> `summarizes`
- [[NPTRNG.05]] -> `validated_by`
