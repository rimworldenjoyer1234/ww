---
id: evidence-task-ccn-hptrng-postprocessing
title: EV_p069_ccn_hptrng_postprocessing_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 69
page_end: 69
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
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
  - CCN-HPTRNG-POSTPROCESSING
---

# EV_p069_ccn_hptrng_postprocessing_001

## Evidence text
CCN-HPTRNG CCN-HPTRNG-POSTPROCESSING EVALUATION TASK

The tester shall perform an evaluation of the DRNG post-processing component in accordance with the present methodology to confirm that it belongs to the CCN-DRNG functionality class. Additionally, the tester shall verify that: - Intermediate random numbers are properly injected into the DRNG via seeding (at instantiation) and via reseeding and/or additional input for entropy refresh. - Compression is explicitly defined, guarantees that the DRNG does not expand its input, and is effectively implemented.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS. It supports [[CCN-HPTRNG-POSTPROCESSING]].

## Relations
- Parent: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[CCN-HPTRNG-POSTPROCESSING]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[CCN-HPTRNG-POSTPROCESSING]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[CCN-HPTRNG-POSTPROCESSING]]

## Incoming edges
- [[CCN-HPTRNG-POSTPROCESSING]] -> `evidenced_by`
- [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
