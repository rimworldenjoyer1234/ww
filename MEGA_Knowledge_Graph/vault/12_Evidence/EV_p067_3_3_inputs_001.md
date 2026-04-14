---
id: evidence-section-3-3-inputs
title: EV_p067_3_3_inputs_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 67
page_end: 68
section_refs:
  - 3.3 INPUTS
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
  - 3.3 INPUTS
---

# EV_p067_3_3_inputs_001

## Evidence text
3.3 INPUTS 208. In order to simplify the revision of the documentation and reduce the evaluation effort, this section defines the set of Inputs that the vendor shall provide for the evaluation of a Hybrid Physical True Random Number Generator (HPTRNG) according to the present methodology. 209. The amount of evidence required to support the evaluation of a CCN-HPTRNG is significantly reduced compared to other classes, as most of the evaluation relies on the existing evaluations of the underlying CCN-PTRNG and CCN-DRNG components. Nonetheless, to structure the evidence relevant to the composite design, this methodology defines a single specific Input. 210. Given the challenges associated with evaluating HPTRNGs, the tester may request additional evidence. In such cases, the vendor shall supply these supplementary materials. 211. Some requirements of this functionality class must be demonstrated in the context of the evaluations of the CCN-PTRNG and CCN-DRNG components that form part of the TOE. Therefore, the evidence related to such requirements shall be provided within the corresponding Inputs of the evaluations of the CCN- PTRNG and CCN-DRNG integrated into the TOE. In particular: - The evidence required to demonstrate compliance with [HPTRNG.02] and its associated specific note shall be included in the I_HEALTH input of the internal CCN-PTRNG evaluation, as defined in Section 2.3 “Inputs”. - The evidence required to demonstrate compliance with [HPTRNG.03] and its associated specific notes shall be included in the I_VQ_DRNG (or I_90A) input of the evaluation of the CCN-DRNG implemented by the TOE, as defined in Section 5.3 “Inputs”. I_HPTRNG: Composite Design Evidence 212. This input shall include the design and implementation evidence necessary to demonstrate how the CCN-PTRNG and CCN-DRNG components are integrated within the TOE as a composite construction. It shall provide an identification of the employed PTRNG and DRNG, a clear and structured description of th

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3.3 INPUTS. It supports [[3.3_INPUTS|3.3 INPUTS]].

## Relations
- Parent: [[3.3_INPUTS|3.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[3.3_INPUTS|3.3 INPUTS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[3.3_INPUTS|3.3 INPUTS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[3.3_INPUTS|3.3 INPUTS]]

## Incoming edges
- [[3.3_INPUTS|3.3 INPUTS]] -> `evidenced_by`
- [[3.3_INPUTS|3.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
