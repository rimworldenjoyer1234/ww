---
id: evidence-section-3-2-ccn-hptrng-definition
title: EV_p066_3_2_ccn_hptrng_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 66
page_end: 67
section_refs:
  - 3.2 CCN-HPTRNG DEFINITION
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
  - 3.2 CCN-HPTRNG DEFINITION
---

# EV_p066_3_2_ccn_hptrng_definition_001

## Evidence text
3.2 CCN-HPTRNG DEFINITION 204. A Hybrid Physical True Random Number Generator (HPTRNG) is a type of Physical True Random Number Generator (PTRNG) that includes cryptographic post-processing with memory, based on a DRNG. 205. A CCN-HPTRNG is a HPTRNG that has been successfully evaluated under the present methodology. 206. The general structure of the CCN-HPTRNG is shown in Figure 2. It indicates that a CCN-HPTRNG consists of the combination of an inner PTRNG and a DRNG post- processing component, both of which must comply with the CCN-PTRNG and CCN-DRNG functionality classes, respectively. Consequently, the evaluation of a CCN-HPTRNG necessarily involves the evaluation of both a CCN-PTRNG and a CCN-DRNG.

Figure 2. CCN-HPTRNG Design Scheme 207. The goal of this functionality class is to ensure computational security in addition to the information-theoretical security provided by its physical noise source (as in CCN-PTRNG). This is achieved through the following requirements: - Using a stateful cryptographic post-processing component compliant to CCN-DRNG class, as opposed to the (optional) simple algorithmic post- processing used in CCN-PTRNG functionality class. The DRNG post- processing component may be viewed as an additional security anchor for a situation where the entropy from the noise source per output bit is smaller than assumed. - Data compression to increase entropy per bit. The CCN-HPTRNG class requires that 𝑐𝑐𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 > 1. Unlike in CCN-EDRNG, the cryptographic post- processing in CCN-HPTRNG cannot extend its input data, its role is strictly to enhance the quality of the already present entropy.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3.2 CCN-HPTRNG DEFINITION. It supports [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]].

## Relations
- Parent: [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]]

## Incoming edges
- [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]] -> `evidenced_by`
- [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
