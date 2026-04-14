---
id: evidence-section-3-4-ccn-hptrng-evaluation-tasks
title: EV_p068_3_4_ccn_hptrng_evaluation_tasks_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 68
page_end: 75
section_refs:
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
  - 3.4 CCN-HPTRNG EVALUATION TASKS
---

# EV_p068_3_4_ccn_hptrng_evaluation_tasks_001

## Evidence text
3.4 CCN-HPTRNG EVALUATION TASKS 215. This section defines the specific requirements for Hybrid Physical Random Numbers Generators, as established by CCN, which must be successfully evaluated for the TOE to be recognized as a CCN-HPTRNG approved RNG. 216. The following list of evaluation tasks related to the CCN-HPTRNG requirements have been defined:

CCN-HPTRNG CCN-HPTRNG-DESIGN EVALUATION TASK

The tester shall review I_HPTRNG to verify that the TOE is designed as a composite construction integrating an inner PTRNG acting as entropy source and a DRNG post -processing component, and that the interface between both components is clearly described and faithfully implemented.

CCN-HPTRNG CCN-HPTRNG-SOURCE EVALUATION TASK

The tester shall perform an evaluation of the inner PTRNG component in accordance with the present methodology to confirm that it belongs to the CCN-PTRNG functionality class or verify that the TOE uses a previously certified CCN-PTRNG to generate intermediate random numbers. CCN-HPTRNG CCN-HPTRNG-POSTPROCESSING EVALUATION TASK

The tester shall perform an evaluation of the DRNG post-processing component in accordance with the present methodology to confirm that it belongs to the CCN-DRNG functionality class. Additionally, the tester shall verify that: - Intermediate random numbers are properly injected into the DRNG via seeding (at instantiation) and via reseeding and/or additional input for entropy refresh. - Compression is explicitly defined, guarantees that the DRNG does not expand its input, and is effectively implemented.

217. For the correct completion of the evaluation tasks, each one has been divided into a set of evaluation tests. The tester shall perform the associated tests.

CCN-HPTRNG Evaluation Task Evaluation Test

CCN-HPTRNG-DESIGN CCN-HPTRNG- Design Review DESIGN/CompositeDesign

CCN-HPTRNG-SOURCE CCN-HPTRNG-SOURCE/PTRNG Entropy Source Evaluation

CCN-HPTRNG- CCN-HPTRNG-POSTPROCESSING POSTPROCESSING/DRNG Post-Processing Evaluation C

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3.4 CCN-HPTRNG EVALUATION TASKS. It supports [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]].

## Relations
- Parent: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]]

## Incoming edges
- [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]] -> `evidenced_by`
- [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
