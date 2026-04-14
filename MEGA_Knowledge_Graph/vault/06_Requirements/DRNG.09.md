---
id: req-drng-09
title: DRNG.09
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 110
page_end: 111
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.5 Forward Secrecy
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/DRG.3.5
note_ids:
  - Note 81
  - Note 82
  - Note 83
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

# DRNG.09

## Normative text
- The TOE shall [DRNG.09] provide forward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below:

Forward Secrecy CCN Class Notes Note 81 CCN-DRNG Note 82 Note 83

Table 38. Forward Secrecy – Notes

Note 81 [Algorithmic Properties.1]

Forward secrecy and backward secrecy requirements shall be guaranteed by the algorithmic properties of the DRNG, i.e., by the interaction of the state transition function and the output function. A lack of algorithmic properties cannot be compensated for by other measures, e.g., by high-entropy additional input. Note 82 [Attacker Assumption.2]

When providing the forward secrecy and the backward secrecy properties, it shall be assumed that an attacker knows a sequence of internal random numbers generated within one or several requests.

Note 83 [Security Strength]

In the context of forward secrecy, backward secrecy and enhanced backward secrecy for k-bit output strings the security strength (of cryptographic mechanisms) shall not be significantly lower than 240 bits.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.5 Forward Secrecy. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]]
- Standards: None recorded.
- Evidence: [[EV_p110_drng_09_001]]

## Evidence
- Pages 110 to 111: - The TOE shall [DRNG.09] provide forward secrecy on the granularity level of internal random numbers, and comply with the specific notes listed in the table below: Forward Secrecy CCN Class Notes Note 81 CCN-DRNG Note 82 Note 83 Table 38. Forward Secrecy – Notes Note 81 [Algorithmic Properties.1] Forward secrecy and backward secrecy requirements shall be guaranteed by the algorithmic properties of the DRNG, i.e., by the interaction of the state transition function and the output function. A lack of algorithmic properties cannot be compensated for by other measures, e.g., by high-entropy ad...
- Evidence notes: [[EV_p110_drng_09_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_81_Algorithmic_Properties.1|Note 81 [Algorithmic Properties.1]]]
- `constrained_by` -> [[Note_82_Attacker_Assumption.2|Note 82 [Attacker Assumption.2]]]
- `constrained_by` -> [[Note_83_Security_Strength|Note 83 [Security Strength]]]
- `evidenced_by` -> [[EV_p110_drng_09_001]]
- `part_of` -> [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]]

## Incoming edges
- [[5.4.1.3.5_Forward_Secrecy|5.4.1.3.5 Forward Secrecy]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p110_drng_09_001]] -> `references`
- [[Table_38_Forward_Secrecy_Notes|Table 38. Forward Secrecy – Notes]] -> `summarizes`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.5|CCN-DRNG-ALGORITHMIC/DRG.3.5]] -> `validates`
