---
id: req-drng-08
title: DRNG.08
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 109
page_end: 110
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.4 Effective Internal State
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/DRG.3.3
note_ids:
  - Note 80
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

# DRNG.08

## Normative text
- The TOE shall [DRNG.08] have an effective internal state that comprises at least 246 bits, and comply with the specific note listed in the table below:

Effective Internal State CCN Class Notes CCN-DRNG Note 80

Table 37. Effective Internal State – Notes Note 80 [Attacker Assumption.1]

The effective internal state and its size shall be determined under the assumption that the attacker knows a large number of internal random numbers. For the reseeding procedure, the least favorable scenario shall be assumed where an attacker knows the previous internal state. In particular, the following (conceivable) reasoning will not be accepted for verifying this requirement: since immediately after the seeding procedure/reseeding procedure an attacker did not have a chance to collect any information about the DRNG, any part of the internal state (apart from publicly known input) is unknown and thus effective.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.4 Effective Internal State. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]]
- Standards: None recorded.
- Evidence: [[EV_p109_drng_08_001]]

## Evidence
- Pages 109 to 110: - The TOE shall [DRNG.08] have an effective internal state that comprises at least 246 bits, and comply with the specific note listed in the table below: Effective Internal State CCN Class Notes CCN-DRNG Note 80 Table 37. Effective Internal State – Notes Note 80 [Attacker Assumption.1] The effective internal state and its size shall be determined under the assumption that the attacker knows a large number of internal random numbers. For the reseeding procedure, the least favorable scenario shall be assumed where an attacker knows the previous internal state. In particular, the following (co...
- Evidence notes: [[EV_p109_drng_08_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]]
- `evidenced_by` -> [[EV_p109_drng_08_001]]
- `part_of` -> [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]]

## Incoming edges
- [[5.4.1.3.4_Effective_Internal_State|5.4.1.3.4 Effective Internal State]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p109_drng_08_001]] -> `references`
- [[Table_37_Effective_Internal_State_Notes|Table 37. Effective Internal State – Notes]] -> `summarizes`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.3|CCN-DRNG-ALGORITHMIC/DRG.3.3]] -> `validates`
