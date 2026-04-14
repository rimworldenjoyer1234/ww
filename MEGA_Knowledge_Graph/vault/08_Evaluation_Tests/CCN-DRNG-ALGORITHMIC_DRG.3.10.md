---
id: test-ccn-drng-algorithmic-drg-3-10
title: CCN-DRNG-ALGORITHMIC/DRG.3.10
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 115
page_end: 115
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.10 Statistical Inconspicuousness
requirement_ids: []
task_ids:
  - CCN-DRNG-ALGORITHMIC
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# CCN-DRNG-ALGORITHMIC/DRG.3.10

## Procedural description
CCN-DRNG-ALGORITHMIC/DRG.3.10 Inputs

Review I_VQ_DRNG to verify that: - The TOE outputs internal random numbers that have statistical inconspicuousness. - The TOE complies with the specific note listed in Table I_VQ_DRNG 42. If the tester suspects that the TOE design does not have the property of statistical inconspicuousness, targeted statistical tests should be applied to test for these possibilities.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.10 Statistical Inconspicuousness. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.14]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p115_ccn_drng_algorithmic_drg_3_10_001]]

## Evidence
- Pages 115 to 115: CCN-DRNG-ALGORITHMIC/DRG.3.10 Inputs Review I_VQ_DRNG to verify that: - The TOE outputs internal random numbers that have statistical inconspicuousness. - The TOE complies with the specific note listed in Table I_VQ_DRNG 42. If the tester suspects that the TOE design does not have the property of statistical inconspicuousness, targeted statistical tests should be applied to test for these possibilities.
- Evidence notes: [[EV_p115_ccn_drng_algorithmic_drg_3_10_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_87_Justification|Note 87 [Justification]]]
- `evidenced_by` -> [[EV_p115_ccn_drng_algorithmic_drg_3_10_001]]
- `part_of` -> [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.14]]

## Incoming edges
- [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p115_ccn_drng_algorithmic_drg_3_10_001]] -> `references`
- [[Table_42_Statistical_Inconspicuousness_Notes|Table 42. Statistical Inconspicuousness – Notes]] -> `summarizes`
- [[DRNG.14]] -> `validated_by`
