---
id: evidence-section-2-3-inputs
title: EV_p028_2_3_inputs_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 28
page_end: 31
section_refs:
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
  - 2.3 INPUTS
---

# EV_p028_2_3_inputs_001

## Evidence text
2.3 INPUTS 154. In order to simplify the revision of the documentation and reduce the evaluation effort, this section defines the set of Inputs that the vendor shall provide for the evaluation of a Physical True Random Number Generator (PTRNG) according to the present methodology. 155. The amount and variety of evidence required to support the evaluation of a CCN- PTRNG is significant. Thus, to structure this evidence, this methodology groups the required evidence into well-defined inputs. 156. Although an Input may be composed of multiple documents or files, the vendor shall clearly organize and present them in a way that allows testers to easily understand the content and locate each required element. For each Input, the vendor shall include a main document that summarizes its content and clearly points to all the associated materials. 157. Given the challenges associated with evaluating PTRNGs, the tester may request additional evidence. In such cases, the vendor shall supply these supplementary materials. I_TDS: Technical Design Specification 158. This input shall provide a structured and high-level description of the PTRNG design. It shall present the main functional blocks, their interactions, and the boundary of the TOE. 159. The specification serves as the basis for the design review and shall be coherent with the rest of the inputs. It shall allow testers to assess the completeness and soundness of the design without requiring access to low-level implementation details. 160. In particular, this input shall include the concrete evidence necessary to fulfill each requirement established in [PTRNG.01] and its associated specific notes. I_IMP: Implementation Evidence 161. Low-level implementation artifacts of the PTRNG shall be provided, including all relevant files (e.g., HDL descriptions, gate-level netlists, layouts, or equivalent) that reflect the actual hardware realization of the TOE. 162. The materials delivered in this input shall enable a direct compar

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.3 INPUTS. It supports [[2.3_INPUTS|2.3 INPUTS]].

## Relations
- Parent: [[2.3_INPUTS|2.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.3_INPUTS|2.3 INPUTS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.3_INPUTS|2.3 INPUTS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.3_INPUTS|2.3 INPUTS]]

## Incoming edges
- [[2.3_INPUTS|2.3 INPUTS]] -> `evidenced_by`
- [[2.3_INPUTS|2.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
