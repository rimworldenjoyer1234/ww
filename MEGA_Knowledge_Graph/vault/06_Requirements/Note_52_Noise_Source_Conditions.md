---
id: note-52
title: "Note 52 [Noise Source Conditions]"
type: note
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
test_ids: []
note_ids: []
aliases:
  - Noise Source Conditions
  - Note 52
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 52 [Noise Source Conditions]

## Normative note
Note 52 [Noise Source Conditions]

A CCN-NPTRNG-compliant NPTRNG may use any data source as a noise source, provided it is subject to heuristic analysis and there is a compelling technical explanation of its unpredictability under the defined operational environment (e.g., physical platform, CPU type, virtualization constraints, entropy relevant parameters, or required security features). Note that non-physical noise sources exhibit a strong dependence on the operational environment of the TOE. Thus, the evaluation of a CCN-NPTRNG shall be performed for a concrete operational environment, and results from one shall not be extrapolated to others. The TOE may collect raw random numbers from (extra) non-evaluated noise sources, but in that case, no entropy content shall be accounted for.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.1 Noise Sources.

## Relations
- Parent: [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]], [[CCN-NPTRNG]], [[CCN-NPTRNG-DESIGN]], [[Table_22_Noise_Sources_Notes|Table 22. Noise Sources – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p083_note_52_noise_source_conditions_001]]

## Evidence
- Pages 83 to 83: Note 52 [Noise Source Conditions] A CCN-NPTRNG-compliant NPTRNG may use any data source as a noise source, provided it is subject to heuristic analysis and there is a compelling technical explanation of its unpredictability under the defined operational environment (e.g., physical platform, CPU type, virtualization constraints, entropy relevant parameters, or required security features). Note that non-physical noise sources exhibit a strong dependence on the operational environment of the TOE. Thus, the evaluation of a CCN-NPTRNG shall be performed for a concrete operational environment, an...
- Evidence notes: [[EV_p083_note_52_noise_source_conditions_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p083_note_52_noise_source_conditions_001]]
- `part_of` -> [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]]

## Incoming edges
- [[CCN-NPTRNG-DESIGN_Sources|CCN-NPTRNG-DESIGN/Sources]] -> `constrained_by`
- [[NPTRNG.01]] -> `constrained_by`
- [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-DESIGN]] -> `has_note`
- [[Table_22_Noise_Sources_Notes|Table 22. Noise Sources – Notes]] -> `has_note`
- [[EV_p083_note_52_noise_source_conditions_001]] -> `references`
