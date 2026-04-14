---
id: evidence-note-52
title: EV_p083_note_52_noise_source_conditions_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 52 [Noise Source Conditions]"
---

# EV_p083_note_52_noise_source_conditions_001

## Evidence text
Note 52 [Noise Source Conditions]

A CCN-NPTRNG-compliant NPTRNG may use any data source as a noise source, provided it is subject to heuristic analysis and there is a compelling technical explanation of its unpredictability under the defined operational environment (e.g., physical platform, CPU type, virtualization constraints, entropy relevant parameters, or required security features). Note that non-physical noise sources exhibit a strong dependence on the operational environment of the TOE. Thus, the evaluation of a CCN-NPTRNG shall be performed for a concrete operational environment, and results from one shall not be extrapolated to others. The TOE may collect raw random numbers from (extra) non-evaluated noise sources, but in that case, no entropy content shall be accounted for.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.1 DESIGN REVIEW, 4.4.1.1.1 Noise Sources. It supports [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]].

## Relations
- Parent: [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]]

## Incoming edges
- [[Note_52_Noise_Source_Conditions|Note 52 [Noise Source Conditions]]] -> `evidenced_by`
- [[4.4.1.1.1_Noise_Sources|4.4.1.1.1 Noise Sources]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
