---
id: evidence-input-i-irn
title: EV_p030_i_irn_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 30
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
  - I_IRN
---

# EV_p030_i_irn_001

## Evidence text
I_IRN: Output Entropy and Post-Processing Justification 172. This input shall contain all the evidence required to justify the entropy and statistical quality of the internal random numbers produced by the TOE. It shall include the rationale and validation supporting that the internal random numbers achieve a minimum min-entropy per bit of 0.98, as required by the evaluation methodology. 173. The documentation shall clearly describe the post-processing function applied to the raw random numbers, including its algorithmic structure and justification. Whether the function is algorithmic or cryptographic, the corresponding assumptions, analytical arguments, and supporting statistical results shall be provided to demonstrate that the required entropy level is maintained. The tester shall be able to verify that the implemented post-processing matches the declared design and preserves the security guarantees. 174. In particular, this input shall include the concrete evidence necessary to fulfill the requirements established in [PTRNG.10], [PTRNG.11] and their associated specific notes.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.3 INPUTS. It supports [[I_IRN]].

## Relations
- Parent: [[2.3_INPUTS|2.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_IRN]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_IRN]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_IRN]]

## Incoming edges
- [[I_IRN]] -> `evidenced_by`
- [[2.3_INPUTS|2.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
