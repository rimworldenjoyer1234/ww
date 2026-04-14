---
id: evidence-section-4-non-physical-true-random-number-generators
title: EV_p076_4_non_physical_true_random_number_generators_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 76
page_end: 96
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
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
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
---

# EV_p076_4_non_physical_true_random_number_generators_001

## Evidence text
4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS

4.1 OBJECTIVE 222. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-NPTRNG functionality class. 223. The requirements defined in this section are based on those of the NTG.1 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-NPTRNG successfully evaluated under this methodology can be considered NTG.1 compliant. 224. Additionally, specific requirements and evaluation procedures from [SP 800- 90B] have been incorporated. Therefore, a CCN-NPTRNG successfully evaluated under this methodology facilitates its evaluation as a non-physical entropy source in accordance with [SP 800-90B].

4.2 CCN-NPTRNG DEFINITION 225. A Non-Physical True Random Number Generator (NPTRNG) is a type of True Random Number Generator that collects entropy from non-physical noise sources, typically derived from asynchronous system events or external interactions such as user input timings, network traffic, or system-level interrupts. These sources are not intentionally designed to generate randomness but are nevertheless exploited to extract unpredictable behavior. 226. A CCN-NPTRNG is an NPTRNG that has been successfully evaluated under the present methodology. 227. As shown in Figure 3. The generic design of an NPTRNG comprises four conceptual components: two or more external non-physical noise sources, an entropy mixing function, an entropy pool with an associated entropy counter, and a post-processing component compliant with the CCN-DRNG functionality class. The non-physical noise sources lie outside the NPTRNG boundary, although they are exploited by the device on which the NPTRNG is implemented. The entropy pool may coincide with the internal state of the DRNG component, or exist as a sep

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS. It supports [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]].

## Relations
- Parent: [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]]

## Incoming edges
- [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `evidenced_by`
- [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
