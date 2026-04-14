---
id: test-ccn-nptrng-design-entropypool
title: CCN-NPTRNG-DESIGN/EntropyPool
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 86
page_end: 86
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.1 DESIGN REVIEW
  - 4.4.1.1.2 Entropy Pool
requirement_ids: []
task_ids:
  - CCN-NPTRNG-DESIGN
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

# CCN-NPTRNG-DESIGN/EntropyPool

## Procedural description
CCN-NPTRNG-DESIGN/EntropyPool Inputs

Verify (using I_TDS_NP and I_IMP_NP) that: - The TOE implements an entropy pool and an entropy counter that tracks the estimated amount of entropy I_TDS_NP currently stored in the entropy pool. I_IMP_NP - Verify that the evidence complies with the specific notes listed in Table 23.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.2 Entropy Pool. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[NPTRNG.02]]
- Inputs: [[I_IMP_NP]], [[I_TDS_NP]]
- Tasks: None recorded.
- Tests: [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]], [[CCN-NPTRNG-DESIGN]]
- Standards: None recorded.
- Evidence: [[EV_p086_ccn_nptrng_design_entropypool_001]]

## Evidence
- Pages 86 to 86: CCN-NPTRNG-DESIGN/EntropyPool Inputs Verify (using I_TDS_NP and I_IMP_NP) that: - The TOE implements an entropy pool and an entropy counter that tracks the estimated amount of entropy I_TDS_NP currently stored in the entropy pool. I_IMP_NP - Verify that the evidence complies with the specific notes listed in Table 23.
- Evidence notes: [[EV_p086_ccn_nptrng_design_entropypool_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_53_Entropy_Counter|Note 53 [Entropy Counter]]]
- `constrained_by` -> [[Note_54_Mixing_Entropy|Note 54 [Mixing Entropy]]]
- `constrained_by` -> [[Note_55_NTG.1.4|Note 55 [NTG.1.4]]]
- `evidenced_by` -> [[EV_p086_ccn_nptrng_design_entropypool_001]]
- `part_of` -> [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]]
- `requires_input` -> [[I_IMP_NP]]
- `requires_input` -> [[I_TDS_NP]]
- `validates` -> [[NPTRNG.02]]

## Incoming edges
- [[4.4.1.1.2_Entropy_Pool|4.4.1.1.2 Entropy Pool]] -> `has_test`
- [[CCN-NPTRNG-DESIGN]] -> `has_test`
- [[EV_p086_ccn_nptrng_design_entropypool_001]] -> `references`
- [[Table_23_Entropy_Pool_Notes|Table 23. Entropy Pool – Notes]] -> `summarizes`
- [[NPTRNG.02]] -> `validated_by`
