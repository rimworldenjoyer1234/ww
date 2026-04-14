---
id: evidence-section-5-4-1-3-2-drng-formal-model
title: EV_p107_5_4_1_3_2_drng_formal_model_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 107
page_end: 108
section_refs:
  - 5.4.1.3.2 DRNG Formal Model
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 5.4.1.3.2 DRNG Formal Model
---

# EV_p107_5_4_1_3_2_drng_formal_model_001

## Evidence text
5.4.1.3.2 DRNG Formal Model 300. The TOE shall [DRNG.06] be defined by a Formal Model for its algorithmic structure, and a Formal Model for the seeding and (optional) reseeding procedures which comply with the specific notes listed in the table below:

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

CCN-DRNG-ALGORITHMIC/FormalModel Inputs

Review I_VQ_DRNG to verify that: - It provides a formal model of the TOE that complies with the specific notes listed in Table 35. - The formal model has been employed as the theoretica

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4.1.3.2 DRNG Formal Model. It supports [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]].

## Relations
- Parent: [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]]

## Incoming edges
- [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]] -> `evidenced_by`
- [[5.4.1.3.2_DRNG_Formal_Model|5.4.1.3.2 DRNG Formal Model]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
