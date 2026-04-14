---
id: evidence-section-6-enhanced-deterministic-random-number-generators
title: EV_p116_6_enhanced_deterministic_random_number_generators_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 116
page_end: 130
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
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
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
---

# EV_p116_6_enhanced_deterministic_random_number_generators_001

## Evidence text
6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS

6.1 OBJECTIVE 303. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-EDRNG functionality class. 304. The requirements defined in this section are based on those of the DRG.4 functionality class from AIS-20, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. Many of the requirements and evaluation tasks coincide with those defined for the CCN-DRNG functionality class, as the CCN- EDRNG builds upon it by incorporating enhanced forward secrecy capabilities. The evaluation tasks have been designed so that any CCN-EDRNG successfully evaluated under this methodology can be considered DRG.4 compliant.

6.2 CCN-EDRNG DEFINITION 305. Enhanced Deterministic Random Number Generators, denoted by EDRNG, are a type of RNG that generates random numbers through deterministic algorithms supported by the injection of fresh entropy. 306. A EDRNG is claimed to belong to the CCN-EDRNG functionality class if has been successfully evaluated under the present methodology. CCN-EDRNG is a CCN class that extends the security requirements of CCN-DRNG class by adding the enhanced forward secrecy capability. 307. The general structure of the CCN-EDRNG is shown in Figure 5.

Figure 5. CCN-EDRNG Design Scheme 308. For a DRNG to comply with CCN-EDRNG functionality class: - The DRNG must be capable of performing at least one of the following: triggering a reseeding procedure or accepting high-entropy additional input— provided by at least 240 bits of min-entropy—through its state transition function. - Any fresh entropy—i.e., the seed material used in the reseeding process and the high-entropy additional input—inserted into the DRNG must be provided by a validated CCN-PTRNG.

6.3 INPUTS 309. For EDRNGs, the evidence to be provided shall consist of the same inputs defined for DRNGs

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS. It supports [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]].

## Relations
- Parent: [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]]

## Incoming edges
- [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]] -> `evidenced_by`
- [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
