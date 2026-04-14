---
id: component-post-processing-component
title: Post-Processing Component
type: component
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
  - component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Post-Processing Component

## Definition
- CCN-NPTRNG: Non-Physical True Random Number Generator. RNGs based on non-dedicated or system-level sources. - CCN-HPTRNG: Hybrid True Random Number Generator. RNGs that combine a CCN-PTRNG and a CCN-DRNG as the post-processing component. - CCN-DRNG: Deterministic Random Number Generator. RNGs that use deterministic cryptographic constructions seeded with sufficient entropy. - CCN-EDRNG: Deterministic RNG with enhanced assurance. Deterministic RNGs that comply with additional requirements. 8. The vendor shall declare the functionality class for the TOE. This declaration determines the applicable set of evaluation tasks within this methodology. 9. The definition of the requirements to be met by the TOE and the evaluation tasks to be performed by the tester have been made following this structure: - The requirements start with the words “The TOE shall [XRNG.YY]”, (where “XRNG” corresponds to the declared functionality class, and “YY” is a numerical tag) followed by the description of the requirement to be met by the TOE. - The evaluation tasks are defined in a table which specifies an evaluation task ID and a brief description of the tasks to be performed by the tester, which begins with the words “The tester shall” followed by a brief description and the required inputs by the tester to carry out the evaluation. The task ID is denoted using bold typography with the following format CCN-XRNG-NAME, where “NAME” is the name assigned to the task. The format of an evaluation task is as detailed below:

## Role in Source Document
This component is grounded in MEGA.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[DRBG_Mechanism|DRBG Mechanism]], [[Internal_Random_Numbers|Internal Random Numbers]], [[Raw_Random_Numbers|Raw Random Numbers]], [[SP800-90B_Conditioning_Component|Conditioning Component]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p009_post_processing_component_001]]

## Evidence
- Pages 9 to 9: - CCN-NPTRNG: Non-Physical True Random Number Generator. RNGs based on non-dedicated or system-level sources. - CCN-HPTRNG: Hybrid True Random Number Generator. RNGs that combine a CCN-PTRNG and a CCN-DRNG as the post-processing component. - CCN-DRNG: Deterministic Random Number Generator. RNGs that use deterministic cryptographic constructions seeded with sufficient entropy. - CCN-EDRNG: Deterministic RNG with enhanced assurance. Deterministic RNGs that comply with additional requirements. 8. The vendor shall declare the functionality class for the TOE. This declaration determines the appl...
- Evidence notes: [[EV_p009_post_processing_component_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p009_post_processing_component_001]]
- `outputs` -> [[Internal_Random_Numbers|Internal Random Numbers]]
- `partially_equivalent_to` -> [[SP800-90B_Conditioning_Component|Conditioning Component]]
- `related_to` -> [[DRBG_Mechanism|DRBG Mechanism]]
- `uses` -> [[Raw_Random_Numbers|Raw Random Numbers]]

## Incoming edges
- [[Post-Processing_Block|Post-Processing Block]] -> `alias_of`
- [[CCN-PTRNG]] -> `has_component`
- [[EV_p009_post_processing_component_001]] -> `references`
