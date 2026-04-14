---
id: req-drng-06
title: DRNG.06
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 107
page_end: 108
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.4 CCN-DRNG EVALUATION TASKS
  - 5.4.1 EVALUATION TESTS DEFINITION
  - 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 5.4.1.3.2 DRNG Formal Model
requirement_ids: []
task_ids: []
test_ids:
  - CCN-DRNG-ALGORITHMIC/FormalModel
note_ids:
  - Note 74
  - Note 75
  - Note 76
  - Note 77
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

# DRNG.06

## Normative text
300. The TOE shall [DRNG.06] be defined by a Formal Model for its algorithmic structure, and a Formal Model for the seeding and (optional) reseeding procedures which comply with the specific notes listed in the table below:

DRNG Formal Model CCN Class Notes Note 74 Note 75 CCN-DRNG Note 76 Note 77

Table 35. DRNG Formal Model – Notes

Note 74 [Algorithmic Structure Formal Model]

The general DRNG algorithmic structure shall be defined by a formal model comprising a 9-tuple (𝑆𝑆, 𝑆𝑆𝑟𝑟𝑟𝑟𝑟𝑟 , 𝑅𝑅, 𝐴𝐴, 𝐼𝐼, 𝜙𝜙, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟 , 𝜙𝜙0 , 𝜓𝜓) which follows the structure and interpretation as presented in paragraph 129 and the subsequent paragraphs of [FCRNG]. Note 75 [Seeding and Reseeding Formal Model]

The seeding procedure shall be defined by a formal model which comprises a 4-tuple, (𝑆𝑆𝑆𝑆, 𝑃𝑃𝑃𝑃, 𝑆𝑆, 𝜙𝜙𝑠𝑠𝑠𝑠𝑠𝑠𝑠𝑠 ) which follows the structure and interpretation as presented in paragraph 143 and the subsequent paragraphs of [FCRNG]. If employed, the reseeding procedure shall be defined by a formal model which comprises a 4-tuple (𝑆𝑆𝑆𝑆, 𝑃𝑃𝑃𝑃, 𝑆𝑆, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 ) which follows the structure and interpretation as presented in paragraph 147 and the subsequent paragraphs of [FCRNG].

Note 76 [Parameters]

If public parameters and/or secret parameters affect any of the mappings 𝜙𝜙, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟 , 𝜙𝜙0 , then these data items shall be part of 𝑆𝑆.

Note 77 [Link to Implementation]

Evidence shall be provided to demonstrate that the formal modelling of the DRNG is aligned with its concrete implementation. A mapping shall be provided between the elements of the different tuples in the model and the corresponding functions, algorithms, processes and variables in the actual implementation.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.4 CCN-DRNG EVALUATION TASKS, 5.4.1 EVALUATION TESTS DEFINITION, 5.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 5.4.1.3.2 DRNG Formal Model. It is associated with CCN-DRNG.

## Relations
- Parent: [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG]], [[I_IMP_DRNG]]
- Inputs: [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]]
- Standards: None recorded.
- Evidence: [[EV_p107_drng_06_001]]

## Evidence
- Pages 107 to 108: 300. The TOE shall [DRNG.06] be defined by a Formal Model for its algorithmic structure, and a Formal Model for the seeding and (optional) reseeding procedures which comply with the specific notes listed in the table below: DRNG Formal Model CCN Class Notes Note 74 Note 75 CCN-DRNG Note 76 Note 77 Table 35. DRNG Formal Model – Notes Note 74 [Algorithmic Structure Formal Model] The general DRNG algorithmic structure shall be defined by a formal model comprising a 9-tuple (𝑆𝑆, 𝑆𝑆𝑟𝑟𝑟𝑟𝑟𝑟 , 𝑅𝑅, 𝐴𝐴, 𝐼𝐼, 𝜙𝜙, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟 , 𝜙𝜙0 , 𝜓𝜓) which follows the structure and interpretation as presented in paragr...
- Evidence notes: [[EV_p107_drng_06_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_74_Algorithmic_Structure_Formal_Model|Note 74 [Algorithmic Structure Formal Model]]]
- `constrained_by` -> [[Note_75_Seeding_and_Reseeding_Formal_Model|Note 75 [Seeding and Reseeding Formal Model]]]
- `constrained_by` -> [[Note_76_Parameters|Note 76 [Parameters]]]
- `constrained_by` -> [[Note_77_Link_to_Implementation|Note 77 [Link to Implementation]]]
- `evidenced_by` -> [[EV_p107_drng_06_001]]
- `part_of` -> [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]]
- `part_of` -> [[CCN-DRNG-ALGORITHMIC]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]]

## Incoming edges
- [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]] -> `has_requirement`
- [[CCN-DRNG]] -> `has_requirement`
- [[CCN-DRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p107_drng_06_001]] -> `references`
- [[Table_35_DRNG_Formal_Model_Notes|Table 35. DRNG Formal Model – Notes]] -> `summarizes`
- [[I_IMP_DRNG]] -> `supports`
- [[CCN-DRNG-ALGORITHMIC_FormalModel|CCN-DRNG-ALGORITHMIC/FormalModel]] -> `validates`
