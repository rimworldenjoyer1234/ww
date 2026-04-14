---
id: req-drng-07
title: DRNG.07
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 109
page_end: 109
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.3 Request Length
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/DRG.3.2
note_ids:
  - Note 78
  - Note 79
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

# DRNG.07

## Normative text
- The TOE shall [DRNG.07] accept requests that comprise a maximum length of 219 bits, and comply with the specific notes listed in the table below:

Request Length CCN Class Notes Note 78 CCN-DRNG Note 79

Table 36. Request Length – Notes

Note 78 [Request Counter]

The TOE shall implement a counter for the number of internal random numbers necessary per request.

Note 79 [Zeroize Non-Output Bits]

Any internal random number bits not included in the response to the request shall not be stored and must be securely destroyed.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.3 Request Length. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Inputs: [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]]
- Standards: None recorded.
- Evidence: [[EV_p109_drng_07_001]]

## Evidence
- Pages 109 to 109: - The TOE shall [DRNG.07] accept requests that comprise a maximum length of 219 bits, and comply with the specific notes listed in the table below: Request Length CCN Class Notes Note 78 CCN-DRNG Note 79 Table 36. Request Length – Notes Note 78 [Request Counter] The TOE shall implement a counter for the number of internal random numbers necessary per request. Note 79 [Zeroize Non-Output Bits] Any internal random number bits not included in the response to the request shall not be stored and must be securely destroyed. - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p109_drng_07_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_78_Request_Counter|Note 78 [Request Counter]]]
- `constrained_by` -> [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]]
- `evidenced_by` -> [[EV_p109_drng_07_001]]
- `part_of` -> [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]]

## Incoming edges
- [[5.4.1.3.3_Request_Length|5.4.1.3.3 Request Length]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p109_drng_07_001]] -> `references`
- [[Table_36_Request_Length_Notes|Table 36. Request Length – Notes]] -> `summarizes`
- [[CCN-DRNG-ALGORITHMIC_DRG.3.2|CCN-DRNG-ALGORITHMIC/DRG.3.2]] -> `validates`
