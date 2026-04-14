---
id: evidence-section-5-deterministic-random-number-generators
title: EV_p097_5_deterministic_random_number_generators_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 97
page_end: 115
section_refs:
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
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
  - 5 DETERMINISTIC RANDOM NUMBER GENERATORS
---

# EV_p097_5_deterministic_random_number_generators_001

## Evidence text
5 DETERMINISTIC RANDOM NUMBER GENERATORS

5.1 OBJECTIVE 263. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-DRNG functionality class. 264. The requirements defined in this section are based on those of the DRG.3 functionality class from AIS-20, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-DRNG successfully evaluated under this methodology can be considered DRG.3 compliant. 265. This methodology explicitly accounts for the security guarantees already established for constructions such as Hash_DRBG and HMAC_DRBG. As a result, CCN-DRNG implementations based on these mechanisms may be subject to a more streamlined evaluation process.

5.2 CCN-DRNG DEFINITION 266. Deterministic Random Number Generators (DRNGs) is a type of RNG that produces pseudo-random numbers using deterministic algorithms. 267. DRNGs are cryptographic components that generate pseudo-random bit sequences through fully deterministic algorithms. Their operation is entirely defined by an initial internal state—typically derived from seed material obtained during instantiation—and by a combination of cryptographically secure state transition and output functions. 268. A DRNG is claimed to belong to the CCN-DRNG functionality class if has been successfully evaluated under the present methodology.

Figure 4. CCN-DRNG Design Scheme 269. The general structure of the CCN-DRNG is shown in Figure 4 and its operation is based on the following procedures: DRNG Instantiation 270. First, the DRNG is instantiated. The instantiation process of a DRNG begins by acquiring seed material by means of the seeding procedure. The seed material may be combined with a personalization string, to generate a seed. This seed is then used to create the initial internal state of the DRNG. In the case

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS. It supports [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]].

## Relations
- Parent: [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]]

## Incoming edges
- [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]] -> `evidenced_by`
- [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
