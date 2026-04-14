---
id: test-ccn-drng-algorithmic-formalmodel
title: CCN-DRNG-ALGORITHMIC/FormalModel
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 108
page_end: 108
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.2 DRNG Formal Model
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

# CCN-DRNG-ALGORITHMIC/FormalModel

## Procedural description
CCN-DRNG-ALGORITHMIC/FormalModel Inputs

Review I_VQ_DRNG to verify that: - It provides a formal model of the TOE that complies with the specific notes listed in Table 35. - The formal model has been employed as the theoretical ground for the justification of the security I_VQ_DRNG requirements addressed across the rest of evaluation I_IMP_DRNG tests within the CCN-DRNG-ALGORITHMIC evaluation task. Additionally, perform an implementation code review (using I_IMP_DRNG) to verify that the TOE complies with Note 77.

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.2 DRNG Formal Model. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[DRNG.06]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]], [[CCN-DRNG-ALGORITHMIC]]
- Standards: None recorded.
- Evidence: [[EV_p108_ccn_drng_algorithmic_formalmodel_001]]

## Evidence
- Pages 108 to 108: CCN-DRNG-ALGORITHMIC/FormalModel Inputs Review I_VQ_DRNG to verify that: - It provides a formal model of the TOE that complies with the specific notes listed in Table 35. - The formal model has been employed as the theoretical ground for the justification of the security I_VQ_DRNG requirements addressed across the rest of evaluation I_IMP_DRNG tests within the CCN-DRNG-ALGORITHMIC evaluation task. Additionally, perform an implementation code review (using I_IMP_DRNG) to verify that the TOE complies with Note 77.
- Evidence notes: [[EV_p108_ccn_drng_algorithmic_formalmodel_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_74_Algorithmic_Structure_Formal_Model|Note 74 [Algorithmic Structure Formal Model]]]
- `constrained_by` -> [[Note_75_Seeding_and_Reseeding_Formal_Model|Note 75 [Seeding and Reseeding Formal Model]]]
- `constrained_by` -> [[Note_76_Parameters|Note 76 [Parameters]]]
- `constrained_by` -> [[Note_77_Link_to_Implementation|Note 77 [Link to Implementation]]]
- `evidenced_by` -> [[EV_p108_ccn_drng_algorithmic_formalmodel_001]]
- `part_of` -> [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[DRNG.06]]

## Incoming edges
- [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]] -> `has_test`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_test`
- [[EV_p108_ccn_drng_algorithmic_formalmodel_001]] -> `references`
- [[Table_35_DRNG_Formal_Model_Notes|Table 35. DRNG Formal Model – Notes]] -> `summarizes`
- [[DRNG.06]] -> `validated_by`
