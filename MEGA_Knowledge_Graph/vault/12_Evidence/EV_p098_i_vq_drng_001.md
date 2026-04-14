---
id: evidence-input-i-vq-drng
title: EV_p098_i_vq_drng_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 98
page_end: 99
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
  - 5.3 INPUTS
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
  - I_VQ_DRNG
---

# EV_p098_i_vq_drng_001

## Evidence text
I_VQ_DRNG: DRNG Vendor Questionnaire 277. The vendor shall provide this input in case the DRNG is based on a generic scheme not compliant with the standardized Hash_DRBG or HMAC_DRBG constructions from [SP 800-90A] 278. This input consists of a Vendor Questionnaire (VQ), which contains the vendor’s answers to a structured set of questions provided by the laboratory. These questions are designed to extract all relevant information required to evaluate generic DRNG designs, with a focus on the formal justification of the AIS-20 security properties from [FCRNG]. 279. All in all, this input contains all the evidence related to the DRNG’s algorithmic design, formal model, entropy acquisition, seeding and reseeding procedures, and security properties.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS, 5.3 INPUTS. It supports [[I_VQ_DRNG]].

## Relations
- Parent: [[5.3_INPUTS|5.3 INPUTS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[I_VQ_DRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[I_VQ_DRNG]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[I_VQ_DRNG]]

## Incoming edges
- [[I_VQ_DRNG]] -> `evidenced_by`
- [[5.3_INPUTS|5.3 INPUTS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
