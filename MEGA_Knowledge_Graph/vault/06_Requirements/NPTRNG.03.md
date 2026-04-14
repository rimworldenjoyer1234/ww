---
id: req-nptrng-03
title: NPTRNG.03
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 86
page_end: 86
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.1 DESIGN REVIEW
  - 4.4.1.1.3 DRNG Component
requirement_ids: []
task_ids: []
test_ids:
  - CCN-NPTRNG-DESIGN/DRNG
note_ids:
  - Note 56
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# NPTRNG.03

## Normative text
- The TOE shall [NPTRNG.03]: - Employ a DRNG that is compliant to the CCN-DRNG functionality class acting as its post-processing component, which takes the intermediate random numbers as input and outputs the internal random numbers. - Comply with the specific note listed in the table below:

DRNG Component CCN Class Notes CCN-NPTRNG Note 56

Table 24. DRNG Component – Notes

Note 56 [Fresh Entropy]

The TOE shall input its intermediate random numbers into the DRNG post- processing component by its reseeding procedure or as additional input, and it shall be guaranteed that it never outputs more internal random number bits than indicated by the current value of the entropy counter. If the reseeding procedure is used to incorporate the intermediate random numbers, the state transition function of the DRNG shall be applied after the last internal random number has been generated. When the PTRNG starts, the internal state of the DRNG (used as the cryptographic post-processing component) has not yet received any entropy from the intermediate random numbers. Thus, only during start-up may a seeding procedure be used instead of a reseeding procedure. Note: The requirement [NPTRNG.03] shall be justified in the context of the seeding and reseeding procedures and/or the additional input mechanism of the DRNG component used by the TOE.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.3 DRNG Component. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]], [[CCN-NPTRNG-DESIGN]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]], [[CCN-NPTRNG-DESIGN]], [[CCN-NPTRNG]], [[I_IMP_NP]], [[I_TDS_NP]]
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]]
- Standards: None recorded.
- Evidence: [[EV_p086_nptrng_03_001]]

## Evidence
- Pages 86 to 86: - The TOE shall [NPTRNG.03]: - Employ a DRNG that is compliant to the CCN-DRNG functionality class acting as its post-processing component, which takes the intermediate random numbers as input and outputs the internal random numbers. - Comply with the specific note listed in the table below: DRNG Component CCN Class Notes CCN-NPTRNG Note 56 Table 24. DRNG Component – Notes Note 56 [Fresh Entropy] The TOE shall input its intermediate random numbers into the DRNG post- processing component by its reseeding procedure or as additional input, and it shall be guaranteed that it never outputs more...
- Evidence notes: [[EV_p086_nptrng_03_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_56_Fresh_Entropy|Note 56 [Fresh Entropy]]]
- `evidenced_by` -> [[EV_p086_nptrng_03_001]]
- `part_of` -> [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]]
- `part_of` -> [[CCN-NPTRNG-DESIGN]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]]

## Incoming edges
- [[4.4.1.1.3_DRNG_Component|4.4.1.1.3 DRNG Component]] -> `has_requirement`
- [[CCN-NPTRNG]] -> `has_requirement`
- [[CCN-NPTRNG-DESIGN]] -> `has_requirement`
- [[EV_p086_nptrng_03_001]] -> `references`
- [[Table_24_DRNG_Component_Notes|Table 24. DRNG Component – Notes]] -> `summarizes`
- [[I_IMP_NP]] -> `supports`
- [[I_TDS_NP]] -> `supports`
- [[CCN-NPTRNG-DESIGN_DRNG|CCN-NPTRNG-DESIGN/DRNG]] -> `validates`
