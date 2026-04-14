---
id: req-nptrng-01
title: NPTRNG.01
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 83
page_end: 83
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.1 DESIGN REVIEW
  - 4.4.1.1.1 Noise Sources
requirement_ids: []
task_ids: []
test_ids:
  - CCN-NPTRNG-DESIGN/Sources
note_ids:
  - Note 52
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

# NPTRNG.01

## Normative text
- The TOE shall [NPTRNG.01] collect raw random numbers from different non- physical noise sources and comply with the specific notes listed in the table below:

Noise Sources CCN Class Notes CCN-NPTRNG Note 52

Table 22. Noise Sources – Notes

Note 52 [Noise Source Conditions]

A CCN-NPTRNG-compliant NPTRNG may use any data source as a noise source, provided it is subject to heuristic analysis and there is a compelling technical explanation of its unpredictability under the defined operational environment (e.g., physical platform, CPU type, virtualization constraints, entropy relevant parameters, or required security features). Note that non-physical noise sources exhibit a strong dependence on the operational environment of the TOE. Thus, the evaluation of a CCN-NPTRNG shall be performed for a concrete operational environment, and results from one shall not be extrapolated to others. The TOE may collect raw random numbers from (extra) non-evaluated noise sources, but in that case, no entropy content shall be accounted for.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.1 Noise Sources. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]], [[CCN-NPTRNG-DESIGN]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]], [[CCN-NPTRNG-DESIGN]], [[CCN-NPTRNG]], [[I_IMP_NP]], [[I_TDS_NP]]
- Inputs: [[I_IMP_NP]], [[I_TDS_NP]]
- Tasks: None recorded.
- Tests: [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]]
- Standards: None recorded.
- Evidence: [[EV_p083_nptrng_01_001]]

## Evidence
- Pages 83 to 83: - The TOE shall [NPTRNG.01] collect raw random numbers from different non- physical noise sources and comply with the specific notes listed in the table below: Noise Sources CCN Class Notes CCN-NPTRNG Note 52 Table 22. Noise Sources – Notes Note 52 [Noise Source Conditions] A CCN-NPTRNG-compliant NPTRNG may use any data source as a noise source, provided it is subject to heuristic analysis and there is a compelling technical explanation of its unpredictability under the defined operational environment (e.g., physical platform, CPU type, virtualization constraints, entropy relevant parameter...
- Evidence notes: [[EV_p083_nptrng_01_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]]
- `evidenced_by` -> [[EV_p083_nptrng_01_001]]
- `part_of` -> [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]]
- `part_of` -> [[CCN-NPTRNG-DESIGN]]
- `requires_input` -> [[I_IMP_NP]]
- `requires_input` -> [[I_TDS_NP]]
- `validated_by` -> [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]]

## Incoming edges
- [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]] -> `has_requirement`
- [[CCN-NPTRNG]] -> `has_requirement`
- [[CCN-NPTRNG-DESIGN]] -> `has_requirement`
- [[EV_p083_nptrng_01_001]] -> `references`
- [[Table_22_Noise_Sources_Notes|Table 22. Noise Sources – Notes]] -> `summarizes`
- [[I_IMP_NP]] -> `supports`
- [[I_TDS_NP]] -> `supports`
- [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]] -> `validates`
