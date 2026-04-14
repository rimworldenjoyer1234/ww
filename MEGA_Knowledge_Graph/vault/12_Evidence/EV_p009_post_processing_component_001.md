---
id: evidence-component-post-processing-component
title: EV_p009_post_processing_component_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 9
page_end: 9
section_refs: []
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
  - Post-Processing Component
---

# EV_p009_post_processing_component_001

## Evidence text
- CCN-NPTRNG: Non-Physical True Random Number Generator. RNGs based on non-dedicated or system-level sources. - CCN-HPTRNG: Hybrid True Random Number Generator. RNGs that combine a CCN-PTRNG and a CCN-DRNG as the post-processing component. - CCN-DRNG: Deterministic Random Number Generator. RNGs that use deterministic cryptographic constructions seeded with sufficient entropy. - CCN-EDRNG: Deterministic RNG with enhanced assurance. Deterministic RNGs that comply with additional requirements. 8. The vendor shall declare the functionality class for the TOE. This declaration determines the applicable set of evaluation tasks within this methodology. 9. The definition of the requirements to be met by the TOE and the evaluation tasks to be performed by the tester have been made following this structure: - The requirements start with the words “The TOE shall [XRNG.YY]”, (where “XRNG” corresponds to the declared functionality class, and “YY” is a numerical tag) followed by the description of the requirement to be met by the TOE. - The evaluation tasks are defined in a table which specifies an evaluation task ID and a brief description of the tasks to be performed by the tester, which begins with the words “The tester shall” followed by a brief description and the required inputs by the tester to carry out the evaluation. The task ID is denoted using bold typography with the following format CCN-XRNG-NAME, where “NAME” is the name assigned to the task. The format of an evaluation task is as detailed below:

## Role in Source Document
This evidence chunk is grounded in MEGA. It supports [[Post-Processing_Component|Post-Processing Component]].

## Relations
- Parent: [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Post-Processing_Component|Post-Processing Component]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Post-Processing_Component|Post-Processing Component]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Post-Processing_Component|Post-Processing Component]]

## Incoming edges
- [[Post-Processing_Component|Post-Processing Component]] -> `evidenced_by`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
