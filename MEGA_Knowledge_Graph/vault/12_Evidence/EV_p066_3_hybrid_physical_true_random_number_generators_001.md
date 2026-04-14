---
id: evidence-section-3-hybrid-physical-true-random-number-generators
title: EV_p066_3_hybrid_physical_true_random_number_generators_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 66
page_end: 75
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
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
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
---

# EV_p066_3_hybrid_physical_true_random_number_generators_001

## Evidence text
3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS

3.1 OBJECTIVE 201. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-HPTRNG functionality class. 202. The requirements defined in this section are based on those of the PTG.3 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG]. They have been adapted according to CCN’s selection criteria and evaluation methodology, taking into account the “typical design” referenced in [FCRNG] for PTG.3, where the inner PTRNG is PTG.2 compliant. 203. However, the CCN-HPTRNG is more than the sum of its individual components. Therefore, this section defines the specific requirements and evaluation tasks that apply to the composite design of the TOE, addressing the correct interaction and operation of the CCN-PTRNG and CCN-DRNG components as a unified construction; the CCN-HPTRNG.

3.2 CCN-HPTRNG DEFINITION 204. A Hybrid Physical True Random Number Generator (HPTRNG) is a type of Physical True Random Number Generator (PTRNG) that includes cryptographic post-processing with memory, based on a DRNG. 205. A CCN-HPTRNG is a HPTRNG that has been successfully evaluated under the present methodology. 206. The general structure of the CCN-HPTRNG is shown in Figure 2. It indicates that a CCN-HPTRNG consists of the combination of an inner PTRNG and a DRNG post- processing component, both of which must comply with the CCN-PTRNG and CCN-DRNG functionality classes, respectively. Consequently, the evaluation of a CCN-HPTRNG necessarily involves the evaluation of both a CCN-PTRNG and a CCN-DRNG.

Figure 2. CCN-HPTRNG Design Scheme 207. The goal of this functionality class is to ensure computational security in addition to the information-theoretical security provided by its physical noise source (as in CCN-PTRNG). This is achieved through the following requirements: - Using a stateful cryptographic post-processing component compliant t

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS. It supports [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]].

## Relations
- Parent: [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]]

## Incoming edges
- [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `evidenced_by`
- [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
