---
id: evidence-section-4-2-ccn-nptrng-definition
title: EV_p076_4_2_ccn_nptrng_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 76
page_end: 77
section_refs:
  - 4.2 CCN-NPTRNG DEFINITION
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
  - 4.2 CCN-NPTRNG DEFINITION
---

# EV_p076_4_2_ccn_nptrng_definition_001

## Evidence text
4.2 CCN-NPTRNG DEFINITION 225. A Non-Physical True Random Number Generator (NPTRNG) is a type of True Random Number Generator that collects entropy from non-physical noise sources, typically derived from asynchronous system events or external interactions such as user input timings, network traffic, or system-level interrupts. These sources are not intentionally designed to generate randomness but are nevertheless exploited to extract unpredictable behavior. 226. A CCN-NPTRNG is an NPTRNG that has been successfully evaluated under the present methodology. 227. As shown in Figure 3. The generic design of an NPTRNG comprises four conceptual components: two or more external non-physical noise sources, an entropy mixing function, an entropy pool with an associated entropy counter, and a post-processing component compliant with the CCN-DRNG functionality class. The non-physical noise sources lie outside the NPTRNG boundary, although they are exploited by the device on which the NPTRNG is implemented. The entropy pool may coincide with the internal state of the DRNG component, or exist as a separate component that collects and stores entropy to be periodically injected into the DRNG through reseeding. Figure 3. CCN-NPTRNG Design Scheme 228. The non-physical noise sources used by NPTRNGs are not internal components of the TOE, but rather external data sources available to the platform. While they may belong to the system hosting the NPTRNG, their behavior is not directly controlled by the designer. These sources must be individually identified and analyzed through heuristic justification, which shall demonstrate that their output is sufficiently unpredictable under the declared operational conditions. Due to their strong dependence on platform-specific configurations and external influences, the evaluation of a CCN-NPTRNG is valid only for the specified operational environment and shall not be extrapolated to others. 229. The raw random numbers collected from non-physical

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4.2 CCN-NPTRNG DEFINITION. It supports [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]].

## Relations
- Parent: [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]]

## Incoming edges
- [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]] -> `evidenced_by`
- [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
