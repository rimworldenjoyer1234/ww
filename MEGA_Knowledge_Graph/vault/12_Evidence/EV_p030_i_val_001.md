---
id: evidence-input-i-val
title: EV_p030_i_val_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 30
page_end: 30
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
  - I_VAL
---

# EV_p030_i_val_001

## Evidence text
I_VAL: Stochastic Model Validation Report 169. This input shall provide the experimental and statistical evidence necessary to validate the stochastic model defined in I_SM. It shall demonstrate that the model’s assumptions are consistent with the actual behavior of the noise source and that its parameters have been estimated from real data under representative operational conditions. 170. It shall also include all procedures, tools, and datasets used to justify that the stochastic model provides a conservative and defensible estimate of the min- entropy per raw random number bit. This includes empirical validation of model assumptions, estimation of physical parameters, and attempts to refute the entropy claim through tailored statistical methods. 171. All in all, this input shall include the concrete evidence necessary to fulfill each requirement established in in [PTRNG.07], [PTRNG.08], [PTRNG.09], and their associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It supports [[I_VAL]].

## Relations
- Parent: [[2.3_INPUTS|2.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_VAL]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_VAL]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_VAL]]

## Incoming edges
- [[I_VAL]] -> `evidenced_by`
- [[2.3_INPUTS|2.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
