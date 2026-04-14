---
id: req-drng-11
title: DRNG.11
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 112
page_end: 113
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.7 Enhanced Backward Secrecy
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/DRG.3.7
note_ids:
  - Note 84
  - Note 85
  - Note 86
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

# DRNG.11

## Normative text
- The TOE shall [DRNG.11] provide enhanced backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below: - Alternatively, provide enhanced backward secrecy on the granularity level of requests, provided that the requests meet the condition of conceptual atomicity.

Enhanced Backward Secrecy CCN Class Notes Note 83 Note 84 CCN-DRNG Note 85 Note 86

Table 40. Enhanced Backward Secrecy – Notes

Note 84 [Algorithmic Properties.2]

Enhanced backward secrecy is an algorithmic property, as forward and backward secrecy properties, it shall be guaranteed by the algorithmic properties of the DRNG. It shall not be compensated for or supported by technical security measures that (are claimed to) prevent the internal state from being compromised or modified.

Note 85 [Attacker Assumption.3]

When providing enhanced backward secrecy property, it shall be assumed that an attacker knows the current internal state of the DRNG (after the request is performed) and (if relevant) the last additional input. In contrast to forward secrecy and backward secrecy, the size of the effective internal state is not relevant for enhanced backward secrecy—assuming that Note 85 [Attacker Assumption.3] sufficient entropy has been injected—since the attacker is assumed to have full knowledge of the internal state in any case.

Note 86 [One-way function]

The enhanced backward secrecy property essentially requires a state transition function that is a one-way function. This specific note is addressed in the CCN-DRNG-ALGORITHMIC/DRG.3.9 evaluation test.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.7 Enhanced Backward Secrecy. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]], [[I_IMP_DRNG]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]]
- Standards: None recorded.
- Evidence: [[EV_p112_drng_11_001]]

## Evidence
- Pages 112 to 113: - The TOE shall [DRNG.11] provide enhanced backward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below: - Alternatively, provide enhanced backward secrecy on the granularity level of requests, provided that the requests meet the condition of conceptual atomicity. Enhanced Backward Secrecy CCN Class Notes Note 83 Note 84 CCN-DRNG Note 85 Note 86 Table 40. Enhanced Backward Secrecy – Notes Note 84 [Algorithmic Properties.2] Enhanced backward secrecy is an algorithmic property, as forward and backward secrecy properties, it...
- Evidence notes: [[EV_p112_drng_11_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_84_Algorithmic_Properties.2|Note 84 [Algorithmic Properties.2]]]
- `constrained_by` -> [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]]
- `constrained_by` -> [[Note_86_One-way_function|Note 86 [One-way function]]]
- `evidenced_by` -> [[EV_p112_drng_11_001]]
- `part_of` -> [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]]

## Incoming edges
- [[5.4.1.3.7_Enhanced_Backward_Secrecy|5.4.1.3.7 Enhanced Backward Secrecy]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p112_drng_11_001]] -> `references`
- [[Table_40_Enhanced_Backward_Secrecy_Notes|Table 40. Enhanced Backward Secrecy – Notes]] -> `summarizes`
- [[I_IMP_DRNG]] -> `supports`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.7|CCN-DRNG-ALGORITHMIC/DRG.3.7]] -> `validates`
