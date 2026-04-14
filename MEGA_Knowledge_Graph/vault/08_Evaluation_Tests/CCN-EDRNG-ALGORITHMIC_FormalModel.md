---
id: test-ccn-edrng-algorithmic-formalmodel
title: CCN-EDRNG-ALGORITHMIC/FormalModel
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 124
page_end: 124
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.2 DRNG Formal Model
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

# CCN-EDRNG-ALGORITHMIC/FormalModel

## Procedural description
CCN-EDRNG-ALGORITHMIC/FormalModel Inputs

Review I_VQ_DRNG to verify that: - It provides a formal model of the TOE that complies with the specific notes listed in Table 47. - The formal model has been employed as the I_VQ_DRNG theoretical ground for the justification of the security I_IMP_DRNG requirements addressed across the rest of evaluation tests within the CCN-EDRNG-ALGORITHMIC evaluation task. Additionally, perform an implementation code review (using I_IMP_DRNG) to verify that the TOE complies with Note 77.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.2 DRNG Formal Model. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.2_DRNG_Formal_Model|6.4.1.3.2 DRNG Formal Model]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[EDRNG.06]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[6.4.1.3.2_DRNG_Formal_Model|6.4.1.3.2 DRNG Formal Model]], [[CCN-EDRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p124_ccn_edrng_algorithmic_formalmodel_001]]

## Evidence
- Pages 124 to 124: CCN-EDRNG-ALGORITHMIC/FormalModel Inputs Review I_VQ_DRNG to verify that: - It provides a formal model of the TOE that complies with the specific notes listed in Table 47. - The formal model has been employed as the I_VQ_DRNG theoretical ground for the justification of the security I_IMP_DRNG requirements addressed across the rest of evaluation tests within the CCN-EDRNG-ALGORITHMIC evaluation task. Additionally, perform an implementation code review (using I_IMP_DRNG) to verify that the TOE complies with Note 77.
- Evidence notes: [[EV_p124_ccn_edrng_algorithmic_formalmodel_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p124_ccn_edrng_algorithmic_formalmodel_001]]
- `part_of` -> [[6.4.1.3.2_DRNG_Formal_Model|6.4.1.3.2 DRNG Formal Model]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[EDRNG.06]]

## Incoming edges
- [[6.4.1.3.2_DRNG_Formal_Model|6.4.1.3.2 DRNG Formal Model]] -> `has_test`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p124_ccn_edrng_algorithmic_formalmodel_001]] -> `references`
- [[Table_47_DRNG_Formal_Model_Notes|Table 47. DRNG Formal Model – Notes]] -> `summarizes`
- [[EDRNG.06]] -> `validated_by`
