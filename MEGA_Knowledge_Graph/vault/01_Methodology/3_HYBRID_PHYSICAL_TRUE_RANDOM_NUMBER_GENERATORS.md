---
id: section-3-hybrid-physical-true-random-number-generators
title: 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
type: section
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
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS

## Definition
3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS

3.1 OBJECTIVE 201. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-HPTRNG functionality class. 202. The requirements defined in this section are based on those of the PTG.3 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG]. They have been adapted according to CCN’s selection criteria and evaluation methodology, taking into account the “typical design” referenced in [FCRNG] for PTG.3, where the inner PTRNG is PTG.2 compliant. 203. However, the CCN-HPTRNG is more than the sum of its individual components. Therefore, this section defines the specific requirements and evaluation tasks that apply to the composite design of the TOE, addressing the correct interaction and operation of the CCN-PTRNG and CCN-DRNG components as a unified construction; the CCN-HPTRNG.

3.2 CCN-HPTRNG DEFINITION 204. A Hybrid Physical True Random Number Generator (HPTRNG) is a type of Physical True Random Number Generator (PTRNG) that includes cryptographic post-processing with memory, based on a DRNG. 205. A CCN-HPTRNG is a HPTRNG that has been successfully evaluated under the present methodology. 206. The general structure of the CCN-HPTRNG is shown in Figure 2. It indicates that a CCN-HPTRNG consists of the combination of an inner PTRNG and a DRNG post- processing component, both of which must comply with the CCN-PTRNG and CCN-DRNG functionality classes, respectively. Consequently, the evaluation of a CCN-HPTRNG necessarily involves the evaluation of both a CCN-PTRNG and a CCN-DRNG.

Figure 2. CCN-HPTRNG Design Scheme 207. The goal of this functionality class is to ensure computational security in addition to the information-theoretical security provided by its physical noise source (as in CCN-PTRNG). This is achieved through the following requirements: - Using a stateful cryptographic post-processing component compliant to CCN-DRNG class, as opposed to the (optional) simple algorithmic post- processing used in CCN-PTRNG functionality class. The DRNG post- processing component may be viewed as an additional security anchor for a situation where the entropy from the noise source per output bit is smaller than assumed. - Data compression to increase entropy per bit. The CCN-HPTRNG class requires that 𝑐𝑐𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 > 1. Unlike in CCN-EDRNG, the cryptographic post- processing in CCN-HPTRNG cannot extend its input data, its role is strictly to enhance the quality of the already present entropy.

3.3 INPUTS 208. In order to simplify the revision of the documentation and reduce the evaluation effort, this section defines the set of Inputs that the vendor shall provide for the evaluation of a Hybrid Physical True Random Number Generator (HPTRNG) according to the present methodology. 209. The amount of evidence required to support the evaluation of a CCN-HPTRNG is significantly reduced compared to other classes, as

## Role in Source Document
This section is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS.

## Relations
- Parent: [[MEGA]]
- Children: [[3.1_OBJECTIVE|3.1 OBJECTIVE]], [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]], [[3.3_INPUTS|3.3 INPUTS]], [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]], [[EV_p066_3_hybrid_physical_true_random_number_generators_001]]
- Related concepts: [[AIS-31]], [[FCRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: [[AIS-31]], [[FCRNG]]
- Evidence: [[EV_p066_3_hybrid_physical_true_random_number_generators_001]]

## Evidence
- Pages 66 to 75: 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS 3.1 OBJECTIVE 201. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-HPTRNG functionality class. 202. The requirements defined in this section are based on those of the PTG.3 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG]. They have been adapted according to CCN’s selection criteria and evaluation methodology, taking into account the “typical design” referenced in [FCRNG] for PTG.3, where the inner PTRNG is PTG.2 complian...
- Evidence notes: [[EV_p066_3_hybrid_physical_true_random_number_generators_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[MEGA_Source_Document|mega.pdf]]
- `evidenced_by` -> [[EV_p066_3_hybrid_physical_true_random_number_generators_001]]
- `has_section` -> [[3.1_OBJECTIVE|3.1 OBJECTIVE]]
- `has_section` -> [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]]
- `has_section` -> [[3.3_INPUTS|3.3 INPUTS]]
- `has_section` -> [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]]
- `includes` -> [[EV_p066_3_hybrid_physical_true_random_number_generators_001]]
- `references` -> [[AIS-31]]
- `references` -> [[FCRNG]]

## Incoming edges
- [[MEGA]] -> `has_section`
- [[3.1_OBJECTIVE|3.1 OBJECTIVE]] -> `part_of`
- [[3.2_CCN-HPTRNG_DEFINITION|3.2 CCN-HPTRNG DEFINITION]] -> `part_of`
- [[3.3_INPUTS|3.3 INPUTS]] -> `part_of`
- [[3.4_CCN-HPTRNG_EVALUATION_TASKS|3.4 CCN-HPTRNG EVALUATION TASKS]] -> `part_of`
- [[EV_p066_3_hybrid_physical_true_random_number_generators_001]] -> `references`
