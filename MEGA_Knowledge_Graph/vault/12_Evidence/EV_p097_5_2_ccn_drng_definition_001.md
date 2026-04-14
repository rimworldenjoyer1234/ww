---
id: evidence-section-5-2-ccn-drng-definition
title: EV_p097_5_2_ccn_drng_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 97
page_end: 98
section_refs:
  - 5.2 CCN-DRNG DEFINITION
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
  - 5.2 CCN-DRNG DEFINITION
---

# EV_p097_5_2_ccn_drng_definition_001

## Evidence text
5.2 CCN-DRNG DEFINITION 266. Deterministic Random Number Generators (DRNGs) is a type of RNG that produces pseudo-random numbers using deterministic algorithms. 267. DRNGs are cryptographic components that generate pseudo-random bit sequences through fully deterministic algorithms. Their operation is entirely defined by an initial internal state—typically derived from seed material obtained during instantiation—and by a combination of cryptographically secure state transition and output functions. 268. A DRNG is claimed to belong to the CCN-DRNG functionality class if has been successfully evaluated under the present methodology.

Figure 4. CCN-DRNG Design Scheme 269. The general structure of the CCN-DRNG is shown in Figure 4 and its operation is based on the following procedures: DRNG Instantiation 270. First, the DRNG is instantiated. The instantiation process of a DRNG begins by acquiring seed material by means of the seeding procedure. The seed material may be combined with a personalization string, to generate a seed. This seed is then used to create the initial internal state of the DRNG. In the case of a CCN- DRNG, the seed material must originate from a valid entropy source, which shall be evaluated by the present methodology. Internal State Evolution 271. Once instantiated, the state transition function, denoted as 𝜙𝜙, updates the internal state during the life cycle of the DRNG instance. 272. For the CCN-DRNG functionality class, both the reseeding procedure and the insertion of the additional input are optional. In DRNGs that do not support either feature, identical seed material will lead to identical internal random numbers, due to the deterministic nature of the generation process. Output Generation 273. Upon receiving an external request from the consuming application, the output function, denoted as 𝜓𝜓, generates internal random numbers from the current internal state in response to the request. These internal random numbers represent the cryptograph

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.2 CCN-DRNG DEFINITION. It supports [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]].

## Relations
- Parent: [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]]

## Incoming edges
- [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]] -> `evidenced_by`
- [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
