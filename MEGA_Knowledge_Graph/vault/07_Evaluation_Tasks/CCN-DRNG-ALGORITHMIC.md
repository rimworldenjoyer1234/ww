---
id: task-ccn-drng-algorithmic
title: CCN-DRNG-ALGORITHMIC
type: evaluation_task
source_document: MEGA
source_file: mega.pdf
page_start: 100
page_end: 100
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_task
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-DRNG
extraction_confidence: high
---

# CCN-DRNG-ALGORITHMIC

## Task description
CCN-DRNG CCN-DRNG-ALGORITHMIC EVALUATION TASK

The tester shall: - If the TOE implements Hash_DRBG or HMAC_DRBG, review I_90A to verify that the implementation complies with the applicable requirements in [SP 800-90A]; if compliance is confirmed, the previous requirement is considered fulfilled. - Otherwise, review the formal model of the TOE provided in I_VQ_DRNG and (using I_IMP_DRNG) that it is aligned to the TOE implementation. In addition, verify that it is properly employed to justify the algorithmic security properties required for CCN-DRNG. In all cases, the tester shall verify that appropriate evidence supports the claimed security strength.

## Role in Source Document
This evaluation task is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[CCN-DRNG]]
- Children: [[Note_74_Algorithmic_Structure_Formal_Model|Note 74 [Algorithmic Structure Formal Model]]], [[Note_75_Seeding_and_Reseeding_Formal_Model|Note 75 [Seeding and Reseeding Formal Model]]], [[Note_76_Parameters|Note 76 [Parameters]]], [[Note_77_Link_to_Implementation|Note 77 [Link to Implementation]]], [[Note_78_Request_Counter|Note 78 [Request Counter]]], [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]], [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]], [[Note_81_Algorithmic_Properties.1|Note 81 [Algorithmic Properties.1]]], [[Note_82_Attacker_Assumption.2|Note 82 [Attacker Assumption.2]]], [[Note_83_Security_Strength|Note 83 [Security Strength]]], [[Note_84_Algorithmic_Properties.2|Note 84 [Algorithmic Properties.2]]], [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]], [[Note_86_One-way_function|Note 86 [One-way function]]], [[Note_87_Justification|Note 87 [Justification]]], [[DRNG.05]], [[DRNG.06]], [[DRNG.07]], [[DRNG.08]], [[DRNG.09]], [[DRNG.10]], [[DRNG.11]], [[DRNG.12]], [[DRNG.13]], [[DRNG.14]], [[DRNG.15]], [[CCN-DRNG-ALGORITHMIC_90A|CCN-DRNG-ALGORITHMIC/90A]], [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]], [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]], [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]], [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]], [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]], [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]], [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]], [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]], [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]], [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]]
- Related concepts: [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[CCN-DRNG]]
- Tests: [[CCN-DRNG-ALGORITHMIC_90A|CCN-DRNG-ALGORITHMIC/90A]], [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]], [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]], [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]], [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]], [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]], [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]], [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]], [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]], [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]], [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]]
- Standards: None recorded.
- Evidence: [[EV_p100_ccn_drng_algorithmic_001]]

## Evidence
- Pages 100 to 100: CCN-DRNG CCN-DRNG-ALGORITHMIC EVALUATION TASK The tester shall: - If the TOE implements Hash_DRBG or HMAC_DRBG, review I_90A to verify that the implementation complies with the applicable requirements in [SP 800-90A]; if compliance is confirmed, the previous requirement is considered fulfilled. - Otherwise, review the formal model of the TOE provided in I_VQ_DRNG and (using I_IMP_DRNG) that it is aligned to the TOE implementation. In addition, verify that it is properly employed to justify the algorithmic security properties required for CCN-DRNG. In all cases, the tester shall verify that...
- Evidence notes: [[EV_p100_ccn_drng_algorithmic_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p100_ccn_drng_algorithmic_001]]
- `has_note` -> [[Note_74_Algorithmic_Structure_Formal_Model|Note 74 [Algorithmic Structure Formal Model]]]
- `has_note` -> [[Note_75_Seeding_and_Reseeding_Formal_Model|Note 75 [Seeding and Reseeding Formal Model]]]
- `has_note` -> [[Note_76_Parameters|Note 76 [Parameters]]]
- `has_note` -> [[Note_77_Link_to_Implementation|Note 77 [Link to Implementation]]]
- `has_note` -> [[Note_78_Request_Counter|Note 78 [Request Counter]]]
- `has_note` -> [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]]
- `has_note` -> [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]]
- `has_note` -> [[Note_81_Algorithmic_Properties.1|Note 81 [Algorithmic Properties.1]]]
- `has_note` -> [[Note_82_Attacker_Assumption.2|Note 82 [Attacker Assumption.2]]]
- `has_note` -> [[Note_83_Security_Strength|Note 83 [Security Strength]]]
- `has_note` -> [[Note_84_Algorithmic_Properties.2|Note 84 [Algorithmic Properties.2]]]
- `has_note` -> [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]]
- `has_note` -> [[Note_86_One-way_function|Note 86 [One-way function]]]
- `has_note` -> [[Note_87_Justification|Note 87 [Justification]]]
- `has_requirement` -> [[DRNG.05]]
- `has_requirement` -> [[DRNG.06]]
- `has_requirement` -> [[DRNG.07]]
- `has_requirement` -> [[DRNG.08]]
- `has_requirement` -> [[DRNG.09]]
- `has_requirement` -> [[DRNG.10]]
- `has_requirement` -> [[DRNG.11]]
- `has_requirement` -> [[DRNG.12]]
- `has_requirement` -> [[DRNG.13]]
- `has_requirement` -> [[DRNG.14]]
- `has_requirement` -> [[DRNG.15]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_90A|CCN-DRNG-ALGORITHMIC/90A]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.10|CCN-DRNG-ALGORITHMIC/DRG.3.10]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.6|CCN-DRNG-ALGORITHMIC/DRG.3.6]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.8|CCN-DRNG-ALGORITHMIC/DRG.3.8]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.9|CCN-DRNG-ALGORITHMIC/DRG.3.9]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]]
- `has_test` -> [[CCN-DRNG-ALGORITHMIC_SecurityStrength|CCN-DRNG-ALGORITHMIC/SecurityStrength]]
- `maps_to` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- `part_of` -> [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]]

## Incoming edges
- [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]] -> `has_task`
- [[CCN-DRNG]] -> `has_task`
- [[DRNG.05]] -> `part_of`
- [[DRNG.06]] -> `part_of`
- [[DRNG.07]] -> `part_of`
- [[DRNG.08]] -> `part_of`
- [[DRNG.09]] -> `part_of`
- [[DRNG.10]] -> `part_of`
- [[DRNG.11]] -> `part_of`
- [[DRNG.12]] -> `part_of`
- [[DRNG.13]] -> `part_of`
- [[DRNG.14]] -> `part_of`
- [[DRNG.15]] -> `part_of`
- [[EV_p100_ccn_drng_algorithmic_001]] -> `references`
- [[Table_59_Summary_of_CCN-DRNG_Evaluation_Tasks|Table 59. Summary of CCN-DRNG Evaluation Tasks]] -> `summarizes`
- [[Annex_A_Traceability_of_Evaluation_Tasks|Annex A: Traceability of Evaluation Tasks]] -> `traces`
