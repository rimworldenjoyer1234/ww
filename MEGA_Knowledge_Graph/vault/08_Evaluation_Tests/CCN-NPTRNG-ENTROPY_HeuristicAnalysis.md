---
id: test-ccn-nptrng-entropy-heuristicanalysis
title: CCN-NPTRNG-ENTROPY/HeuristicAnalysis
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 88
page_end: 88
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.2 ENTROPY ESTIMATION
  - 4.4.1.2.1 Heuristic Analysis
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

# CCN-NPTRNG-ENTROPY/HeuristicAnalysis

## Procedural description
CCN-NPTRNG-ENTROPY/HeuristicAnalysis Inputs

Verify, using I_ENT_NP, that: - A heuristic analysis for each noise source credited with entropy in the TOE is provided, from which a conservative ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 value for ℎ𝑟𝑟𝑟𝑟𝑟𝑟 is derived. I_ENT_NP - The heuristic analysis complies with the specific notes listed in Table 25. In order to do so, the tester shall review the evidence provided in I_ENT_NP, verify the validity of the methods used to support the

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.2 ENTROPY ESTIMATION, 4.4.1.2.1 Heuristic Analysis. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[NPTRNG.04]]
- Inputs: [[I_ENT_NP]]
- Tasks: None recorded.
- Tests: [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]], [[CCN-NPTRNG-ENTROPY]]
- Standards: None recorded.
- Evidence: [[EV_p088_ccn_nptrng_entropy_heuristicanalysis_001]]

## Evidence
- Pages 88 to 88: CCN-NPTRNG-ENTROPY/HeuristicAnalysis Inputs Verify, using I_ENT_NP, that: - A heuristic analysis for each noise source credited with entropy in the TOE is provided, from which a conservative ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 value for ℎ𝑟𝑟𝑟𝑟𝑟𝑟 is derived. I_ENT_NP - The heuristic analysis complies with the specific notes listed in Table 25. In order to do so, the tester shall review the evidence provided in I_ENT_NP, verify the validity of the methods used to support the
- Evidence notes: [[EV_p088_ccn_nptrng_entropy_heuristicanalysis_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_57_Unpredictability_Justification|Note 57 [Unpredictability Justification]]]
- `constrained_by` -> [[Note_58_Heuristic_Estimate|Note 58 [Heuristic Estimate]]]
- `constrained_by` -> [[Note_59_Rigor_Requirement|Note 59 [Rigor Requirement]]]
- `evidenced_by` -> [[EV_p088_ccn_nptrng_entropy_heuristicanalysis_001]]
- `part_of` -> [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]]
- `requires_input` -> [[I_ENT_NP]]
- `validates` -> [[NPTRNG.04]]

## Incoming edges
- [[4.4.1.2.1_Heuristic_Analysis|4.4.1.2.1 Heuristic Analysis]] -> `has_test`
- [[CCN-NPTRNG-ENTROPY]] -> `has_test`
- [[EV_p088_ccn_nptrng_entropy_heuristicanalysis_001]] -> `references`
- [[Table_25_Heuristic_Analysis_Notes|Table 25. Heuristic Analysis – Notes]] -> `summarizes`
- [[NPTRNG.04]] -> `validated_by`
