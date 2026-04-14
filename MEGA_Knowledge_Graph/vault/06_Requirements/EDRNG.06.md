---
id: req-edrng-06
title: EDRNG.06
type: requirement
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
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/FormalModel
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

# EDRNG.06

## Normative text
326. The TOE shall [EDRNG.06] be defined by a Formal Model for its algorithmic structure, and a Formal Model for the seeding and reseeding procedures which comply with the specific notes listed in the table below:

DRNG Formal Model CCN Class Notes Note 74 Note 75 CCN-EDRNG Note 76 Note 77

Table 47. DRNG Formal Model – Notes - The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.2 DRNG Formal Model. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.2_DRNG_Formal_Model|6.4.1.3.2 DRNG Formal Model]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.2_DRNG_Formal_Model|6.4.1.3.2 DRNG Formal Model]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]]
- Standards: None recorded.
- Evidence: [[EV_p124_edrng_06_001]]

## Evidence
- Pages 124 to 124: 326. The TOE shall [EDRNG.06] be defined by a Formal Model for its algorithmic structure, and a Formal Model for the seeding and reseeding procedures which comply with the specific notes listed in the table below: DRNG Formal Model CCN Class Notes Note 74 Note 75 CCN-EDRNG Note 76 Note 77 Table 47. DRNG Formal Model – Notes - The tester shall perform the following evaluation test:
- Evidence notes: [[EV_p124_edrng_06_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p124_edrng_06_001]]
- `part_of` -> [[6.4.1.3.2_DRNG_Formal_Model|6.4.1.3.2 DRNG Formal Model]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]]

## Incoming edges
- [[6.4.1.3.2_DRNG_Formal_Model|6.4.1.3.2 DRNG Formal Model]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p124_edrng_06_001]] -> `references`
- [[Table_47_DRNG_Formal_Model_Notes|Table 47. DRNG Formal Model – Notes]] -> `summarizes`
- [[CCN-EDRNG-ALGORITHMIC_FormalModel|CCN-EDRNG-ALGORITHMIC/FormalModel]] -> `validates`
