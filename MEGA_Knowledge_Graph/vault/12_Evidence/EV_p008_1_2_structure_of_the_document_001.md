---
id: evidence-section-1-2-structure-of-the-document
title: EV_p008_1_2_structure_of_the_document_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 8
page_end: 9
section_refs:
  - 1.2 STRUCTURE OF THE DOCUMENT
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
  - 1.2 STRUCTURE OF THE DOCUMENT
---

# EV_p008_1_2_structure_of_the_document_001

## Evidence text
1.2 STRUCTURE OF THE DOCUMENT 6. This methodology applies to different CCN-approved functionality classes for random number generators. A generator belongs to a given functionality class if it is successfully evaluated according to the specific set of tasks defined in this methodology for that class. 7. The supported functionality classes are: - CCN-PTRNG: Physical True Random Number Generator. RNGs that extract entropy from dedicated hardware components exploiting physical noise phenomena. - CCN-NPTRNG: Non-Physical True Random Number Generator. RNGs based on non-dedicated or system-level sources. - CCN-HPTRNG: Hybrid True Random Number Generator. RNGs that combine a CCN-PTRNG and a CCN-DRNG as the post-processing component. - CCN-DRNG: Deterministic Random Number Generator. RNGs that use deterministic cryptographic constructions seeded with sufficient entropy. - CCN-EDRNG: Deterministic RNG with enhanced assurance. Deterministic RNGs that comply with additional requirements. 8. The vendor shall declare the functionality class for the TOE. This declaration determines the applicable set of evaluation tasks within this methodology. 9. The definition of the requirements to be met by the TOE and the evaluation tasks to be performed by the tester have been made following this structure: - The requirements start with the words “The TOE shall [XRNG.YY]”, (where “XRNG” corresponds to the declared functionality class, and “YY” is a numerical tag) followed by the description of the requirement to be met by the TOE. - The evaluation tasks are defined in a table which specifies an evaluation task ID and a brief description of the tasks to be performed by the tester, which begins with the words “The tester shall” followed by a brief description and the required inputs by the tester to carry out the evaluation. The task ID is denoted using bold typography with the following format CCN-XRNG-NAME, where “NAME” is the name assigned to the task. The format of an evaluation task is a

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1.2 STRUCTURE OF THE DOCUMENT. It supports [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]].

## Relations
- Parent: [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]]

## Incoming edges
- [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]] -> `evidenced_by`
- [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
