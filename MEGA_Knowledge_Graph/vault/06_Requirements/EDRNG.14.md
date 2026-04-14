---
id: req-edrng-14
title: EDRNG.14
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 128
page_end: 129
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.10 Enhanced Forward Secrecy
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/DRG.4.10
note_ids:
  - Note 88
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

# EDRNG.14

## Normative text
- The TOE shall [EDRNG.14] provide enhanced forward secrecy and comply with the specific note listed in the table below: Enhanced Forward Secrecy CCN Class Notes CCN-EDRNG Note 88

Table 54. Enhanced Forward Secrecy – Notes

Note 88 [DRG.4.10]

Enhanced forward secrecy shall be achieved by the reseeding procedure or by high-entropy additional input such as that the effective internal state has a min-entropy of, at least, 240 bits. Both methods can be applied by the EDRNG. By employing the above-mentioned methods, enhanced forward secrecy can be provided on demand, based on a designated condition or by following a time-based policy. As a minimum requirement, until the next reseeding procedure, or the next high-entropy additional input is injected, at most 217 internal random number bits shall be generated. The concrete procedure followed by the TOE to achieve enhanced forward secrecy shall be documented and justified.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.10 Enhanced Forward Secrecy. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_90A]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]]
- Standards: None recorded.
- Evidence: [[EV_p128_edrng_14_001]]

## Evidence
- Pages 128 to 129: - The TOE shall [EDRNG.14] provide enhanced forward secrecy and comply with the specific note listed in the table below: Enhanced Forward Secrecy CCN Class Notes CCN-EDRNG Note 88 Table 54. Enhanced Forward Secrecy – Notes Note 88 [DRG.4.10] Enhanced forward secrecy shall be achieved by the reseeding procedure or by high-entropy additional input such as that the effective internal state has a min-entropy of, at least, 240 bits. Both methods can be applied by the EDRNG. By employing the above-mentioned methods, enhanced forward secrecy can be provided on demand, based on a designated conditi...
- Evidence notes: [[EV_p128_edrng_14_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_88_DRG.4.10|Note 88 [DRG.4.10]]]
- `evidenced_by` -> [[EV_p128_edrng_14_001]]
- `part_of` -> [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]]

## Incoming edges
- [[6.4.1.3.10_Enhanced_Forward_Secrecy|6.4.1.3.10 Enhanced Forward Secrecy]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p128_edrng_14_001]] -> `references`
- [[Table_54_Enhanced_Forward_Secrecy_Notes|Table 54. Enhanced Forward Secrecy – Notes]] -> `summarizes`
- [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]] -> `validates`
