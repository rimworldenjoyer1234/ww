---
id: evidence-section-6-2-ccn-edrng-definition
title: EV_p116_6_2_ccn_edrng_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 116
page_end: 117
section_refs:
  - 6.2 CCN-EDRNG DEFINITION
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
  - 6.2 CCN-EDRNG DEFINITION
---

# EV_p116_6_2_ccn_edrng_definition_001

## Evidence text
6.2 CCN-EDRNG DEFINITION 305. Enhanced Deterministic Random Number Generators, denoted by EDRNG, are a type of RNG that generates random numbers through deterministic algorithms supported by the injection of fresh entropy. 306. A EDRNG is claimed to belong to the CCN-EDRNG functionality class if has been successfully evaluated under the present methodology. CCN-EDRNG is a CCN class that extends the security requirements of CCN-DRNG class by adding the enhanced forward secrecy capability. 307. The general structure of the CCN-EDRNG is shown in Figure 5.

Figure 5. CCN-EDRNG Design Scheme 308. For a DRNG to comply with CCN-EDRNG functionality class: - The DRNG must be capable of performing at least one of the following: triggering a reseeding procedure or accepting high-entropy additional input— provided by at least 240 bits of min-entropy—through its state transition function. - Any fresh entropy—i.e., the seed material used in the reseeding process and the high-entropy additional input—inserted into the DRNG must be provided by a validated CCN-PTRNG.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6.2 CCN-EDRNG DEFINITION. It supports [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]].

## Relations
- Parent: [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]]

## Incoming edges
- [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]] -> `evidenced_by`
- [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
