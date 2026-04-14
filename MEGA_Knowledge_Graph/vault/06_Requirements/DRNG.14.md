---
id: req-drng-14
title: DRNG.14
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 114
page_end: 115
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.10 Statistical Inconspicuousness
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/DRG.3.10
note_ids:
  - Note 87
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

# DRNG.14

## Normative text
- The TOE shall [DRNG.14] output internal random numbers that have statistical inconspicuousness and comply with the specific note listed in the table below:

Statistical Inconspicuousness CCN Class Notes CCN-DRNG Note 87

Table 42. Statistical Inconspicuousness – Notes

Note 87 [Justification]

The statistical inconspicuousness justification shall be supported by theorical considerations supported by statistical tests, with justification of the choice. Note 87 [Justification] Usually, evidence that the DRNG fulfills this requirement can be given by theoretical arguments about the implemented cryptographic mechanisms, by leveraging widely recognized distributional assumptions.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.10 Statistical Inconspicuousness. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]]
- Standards: None recorded.
- Evidence: [[EV_p114_drng_14_001]]

## Evidence
- Pages 114 to 115: - The TOE shall [DRNG.14] output internal random numbers that have statistical inconspicuousness and comply with the specific note listed in the table below: Statistical Inconspicuousness CCN Class Notes CCN-DRNG Note 87 Table 42. Statistical Inconspicuousness – Notes Note 87 [Justification] The statistical inconspicuousness justification shall be supported by theorical considerations supported by statistical tests, with justification of the choice. Note 87 [Justification] Usually, evidence that the DRNG fulfills this requirement can be given by theoretical arguments about the implemented c...
- Evidence notes: [[EV_p114_drng_14_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_87_Justification|Note 87 [Justification]]]
- `evidenced_by` -> [[EV_p114_drng_14_001]]
- `part_of` -> [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]]

## Incoming edges
- [[5.4.1.3.10_Statistical_Inconspicuousness|5.4.1.3.10 Statistical Inconspicuousness]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p114_drng_14_001]] -> `references`
- [[Table_42_Statistical_Inconspicuousness_Notes|Table 42. Statistical Inconspicuousness – Notes]] -> `summarizes`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]] -> `validates`
