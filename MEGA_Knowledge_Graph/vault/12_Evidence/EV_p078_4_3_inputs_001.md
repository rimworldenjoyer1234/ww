---
id: evidence-section-4-3-inputs
title: EV_p078_4_3_inputs_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 78
page_end: 80
section_refs:
  - 4.3 INPUTS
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
  - 4.3 INPUTS
---

# EV_p078_4_3_inputs_001

## Evidence text
4.3 INPUTS 231. In order to simplify the revision of the documentation and reduce the evaluation effort, this section defines the set of Inputs that the vendor shall provide for the evaluation of a Non-Physical True Random Number Generator (NPTRNG) according to the present methodology. 232. The amount and variety of evidence required to support the evaluation of a CCN- NPTRNG is significant. Thus, to structure this evidence, this methodology groups the required evidence into well-defined inputs. 233. Although an Input may be composed of multiple documents or files, the vendor shall clearly organize and present them in a way that allows testers to easily understand the content and locate each required element. For each Input, the vendor shall include a main document that summarizes its content and clearly points to all the associated materials. 234. Given the challenges associated with evaluating NPTRNGs, the tester may request additional evidence. In such cases, the vendor shall supply these supplementary materials. I_TDS_NP: Technical Design Specification for NPTRNGs 235. This input shall provide a structured and high-level description of the NPTRNG design. It shall describe the architecture of the TOE, clearly identifying the different non-physical noise sources, the entropy pool, and the DRNG post- processing component, along with their interactions and the internal data flows. 236. The specification shall explicitly define the boundary of the TOE and the operational conditions required for the noise sources to function correctly. It shall also describe the assumptions under which the claimed entropy levels hold. 237. This input shall include sufficient information to understand how the TOE collects and mixes entropy, how the entropy counter is maintained, and how the intermediate random numbers are delivered to the DRNG post-processing component. 238. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4.3 INPUTS. It supports [[4.3_INPUTS|4.3 INPUTS]].

## Relations
- Parent: [[4.3_INPUTS|4.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4.3_INPUTS|4.3 INPUTS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4.3_INPUTS|4.3 INPUTS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4.3_INPUTS|4.3 INPUTS]]

## Incoming edges
- [[4.3_INPUTS|4.3 INPUTS]] -> `evidenced_by`
- [[4.3_INPUTS|4.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
