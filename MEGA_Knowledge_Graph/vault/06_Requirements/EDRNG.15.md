---
id: req-edrng-15
title: EDRNG.15
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 129
page_end: 129
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.11 Statistical Inconspicuousness
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/DRG.3.10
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

# EDRNG.15

## Normative text
- The TOE shall [EDRNG.15] output internal random numbers that have statistical inconspicuousness and comply with the specific note listed in the table below:

Statistical Inconspicuousness CCN Class Notes CCN-EDRNG Note 87

Table 55. Statistical Inconspicuousness – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.11 Statistical Inconspicuousness. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.11_Statistical_Inconspicuousness|6.4.1.3.11 Statistical Inconspicuousness]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.11_Statistical_Inconspicuousness|6.4.1.3.11 Statistical Inconspicuousness]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]]
- Standards: None recorded.
- Evidence: [[EV_p129_edrng_15_001]]

## Evidence
- Pages 129 to 129: - The TOE shall [EDRNG.15] output internal random numbers that have statistical inconspicuousness and comply with the specific note listed in the table below: Statistical Inconspicuousness CCN Class Notes CCN-EDRNG Note 87 Table 55. Statistical Inconspicuousness – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p129_edrng_15_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p129_edrng_15_001]]
- `part_of` -> [[6.4.1.3.11_Statistical_Inconspicuousness|6.4.1.3.11 Statistical Inconspicuousness]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]]

## Incoming edges
- [[6.4.1.3.11_Statistical_Inconspicuousness|6.4.1.3.11 Statistical Inconspicuousness]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p129_edrng_15_001]] -> `references`
- [[Table_55_Statistical_Inconspicuousness_Notes|Table 55. Statistical Inconspicuousness – Notes]] -> `summarizes`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]] -> `validates`
