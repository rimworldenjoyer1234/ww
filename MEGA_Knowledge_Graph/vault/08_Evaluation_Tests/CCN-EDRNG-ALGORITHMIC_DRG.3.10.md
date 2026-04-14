---
id: test-ccn-edrng-algorithmic-drg-3-10
title: CCN-EDRNG-ALGORITHMIC/DRG.3.10
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 130
page_end: 130
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.11 Statistical Inconspicuousness
requirement_ids: []
task_ids:
  - CCN-EDRNG-ALGORITHMIC
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# CCN-EDRNG-ALGORITHMIC/DRG.3.10

## Procedural description
CCN-EDRNG-ALGORITHMIC/DRG.3.10 Inputs

Review I_VQ_DRNG to verify that: - The TOE outputs internal random numbers that have statistical inconspicuousness. - The TOE complies with the specific note listed in Table I_VQ_DRNG 55. If the tester suspects that the TOE design does not have the property of statistical inconspicuousness, targeted statistical tests should be applied to test for these possibilities.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.11 Statistical Inconspicuousness. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.11_Statistical_Inconspicuousness|6.4.1.3.11 Statistical Inconspicuousness]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.13]], [[EDRNG.15]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.11_Statistical_Inconspicuousness|6.4.1.3.11 Statistical Inconspicuousness]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p130_ccn_edrng_algorithmic_drg_3_10_001]]

## Evidence
- Pages 130 to 130: CCN-EDRNG-ALGORITHMIC/DRG.3.10 Inputs Review I_VQ_DRNG to verify that: - The TOE outputs internal random numbers that have statistical inconspicuousness. - The TOE complies with the specific note listed in Table I_VQ_DRNG 55. If the tester suspects that the TOE design does not have the property of statistical inconspicuousness, targeted statistical tests should be applied to test for these possibilities.
- Evidence notes: [[EV_p130_ccn_edrng_algorithmic_drg_3_10_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p130_ccn_edrng_algorithmic_drg_3_10_001]]
- `part_of` -> [[6.4.1.3.11_Statistical_Inconspicuousness|6.4.1.3.11 Statistical Inconspicuousness]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.13]]
- `validates` -> [[EDRNG.15]]

## Incoming edges
- [[6.4.1.3.11_Statistical_Inconspicuousness|6.4.1.3.11 Statistical Inconspicuousness]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p130_ccn_edrng_algorithmic_drg_3_10_001]] -> `references`
- [[Table_55_Statistical_Inconspicuousness_Notes|Table 55. Statistical Inconspicuousness – Notes]] -> `summarizes`
- [[EDRNG.13]] -> `validated_by`
- [[EDRNG.15]] -> `validated_by`
