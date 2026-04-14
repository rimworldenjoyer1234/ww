---
id: req-edrng-07
title: EDRNG.07
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 124
page_end: 125
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.3 Request Length
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/DRG.3.2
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

# EDRNG.07

## Normative text
- The TOE shall [EDRNG.07] accept requests that comprise a maximum length of 219 bits, and comply with the specific notes listed in the table below: Request Length CCN Class Notes Note 78 CCN-EDRNG Note 79

Table 48. Request Length – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.3 Request Length. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.3_Request_Length|6.4.1.3.3 Request Length]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.3_Request_Length|6.4.1.3.3 Request Length]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_DRG.3.2|CCN-EDRNG-ALGORITHMIC/DRG.3.2]]
- Standards: None recorded.
- Evidence: [[EV_p124_edrng_07_001]]

## Evidence
- Pages 124 to 125: - The TOE shall [EDRNG.07] accept requests that comprise a maximum length of 219 bits, and comply with the specific notes listed in the table below: Request Length CCN Class Notes Note 78 CCN-EDRNG Note 79 Table 48. Request Length – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p124_edrng_07_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p124_edrng_07_001]]
- `part_of` -> [[6.4.1.3.3_Request_Length|6.4.1.3.3 Request Length]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.2|CCN-EDRNG-ALGORITHMIC/DRG.3.2]]

## Incoming edges
- [[6.4.1.3.3_Request_Length|6.4.1.3.3 Request Length]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p124_edrng_07_001]] -> `references`
- [[Table_48_Request_Length_Notes|Table 48. Request Length – Notes]] -> `summarizes`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.2|CCN-EDRNG-ALGORITHMIC/DRG.3.2]] -> `validates`
