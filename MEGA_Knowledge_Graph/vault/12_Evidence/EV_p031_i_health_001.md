---
id: evidence-input-i-health
title: EV_p031_i_health_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 31
page_end: 31
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.3 INPUTS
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
  - I_HEALTH
---

# EV_p031_i_health_001

## Evidence text
I_HEALTH: Health Testing Evidence 175. This input shall include the documentation and evidence necessary to demonstrate that the Start-Up Test, Online Test, and Total Failure Test are correctly implemented and meet the requirements of this methodology. It shall describe each test’s purpose, design, and rationale, with a focus on their ability to detect critical failures or entropy degradation. 176. The input shall justify the alignment of the Online Test with the stochastic model and include simulation methods and results supporting its detection performance. The Total Failure Test design shall be linked to identified failure modes, and the Start-Up Test shall be shown to block output until successful execution. 177. Finally, the alarm logic shall be described, ensuring that the TOE does not output any internal random number if a failure is detected. 178. This input shall support all requirements established in [PTRNG.12], [PTRNG.13], [PTRNG.14], [PTRNG.15] and their associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It supports [[I_HEALTH]].

## Relations
- Parent: [[2.3_INPUTS|2.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_HEALTH]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_HEALTH]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_HEALTH]]

## Incoming edges
- [[I_HEALTH]] -> `evidenced_by`
- [[2.3_INPUTS|2.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
