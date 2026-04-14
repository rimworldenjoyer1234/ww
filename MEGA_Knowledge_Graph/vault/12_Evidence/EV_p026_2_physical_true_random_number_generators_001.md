---
id: evidence-section-2-physical-true-random-number-generators
title: EV_p026_2_physical_true_random_number_generators_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 26
page_end: 65
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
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
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
---

# EV_p026_2_physical_true_random_number_generators_001

## Evidence text
2 PHYSICAL TRUE RANDOM NUMBER GENERATORS

2.1 OBJECTIVE 138. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-PTRNG functionality class. 139. The requirements defined in this section are based on those of the PTG.2 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-PTRNG successfully evaluated under this methodology can be considered PTG.2 compliant. 140. Additionally, specific requirements and evaluation procedures from [SP 800- 90B] have been incorporated. Therefore, any CCN-PTRNG successfully evaluated under this methodology greatly facilitates the compliance with [SP 800-90B] as a physical entropy source.

2.2 CCN-PTRNG DEFINITION 141. A Physical True Random Number Generator (PTRNG) is a type of True Random Number Generator that relies on dedicated hardware that has been designed to extract entropy from a physical random phenomenon. 142. A CCN-PTRNG is a PTRNG that has been successfully evaluated under the present methodology.

Figure 1. CCN-PTRNG Design Scheme 143. As indicated in Figure 1, four functional blocks—analog noise source, digitizer, post-processing, and Health Tests—are contained within the CCN-PTRNG boundary. Moreover, the analog noise source block and the digitizer together form a larger block identified as the noise source.

Noise Source 144. The Noise Source exploits an inherently unpredictable physical phenomenon to extract their stochastic behavior, generating a digitalized signal that exhibits randomness. 145. Examples of physical phenomena include thermal noise, shot noise, jitter, metastability, and radioactive decay. These may originate from dedicated hardware designs (e.g., using diodes, logic gates, or ring oscillators) or from physical experiments (e.g., measuring radioactive dec

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS. It supports [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]].

## Relations
- Parent: [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]]

## Incoming edges
- [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `evidenced_by`
- [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
