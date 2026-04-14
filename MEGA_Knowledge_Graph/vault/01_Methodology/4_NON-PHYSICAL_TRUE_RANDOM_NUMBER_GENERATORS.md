---
id: section-4-non-physical-true-random-number-generators
title: 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
type: section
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
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS

## Definition
4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS

4.1 OBJECTIVE 222. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-NPTRNG functionality class. 223. The requirements defined in this section are based on those of the NTG.1 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-NPTRNG successfully evaluated under this methodology can be considered NTG.1 compliant. 224. Additionally, specific requirements and evaluation procedures from [SP 800- 90B] have been incorporated. Therefore, a CCN-NPTRNG successfully evaluated under this methodology facilitates its evaluation as a non-physical entropy source in accordance with [SP 800-90B].

4.2 CCN-NPTRNG DEFINITION 225. A Non-Physical True Random Number Generator (NPTRNG) is a type of True Random Number Generator that collects entropy from non-physical noise sources, typically derived from asynchronous system events or external interactions such as user input timings, network traffic, or system-level interrupts. These sources are not intentionally designed to generate randomness but are nevertheless exploited to extract unpredictable behavior. 226. A CCN-NPTRNG is an NPTRNG that has been successfully evaluated under the present methodology. 227. As shown in Figure 3. The generic design of an NPTRNG comprises four conceptual components: two or more external non-physical noise sources, an entropy mixing function, an entropy pool with an associated entropy counter, and a post-processing component compliant with the CCN-DRNG functionality class. The non-physical noise sources lie outside the NPTRNG boundary, although they are exploited by the device on which the NPTRNG is implemented. The entropy pool may coincide with the internal state of the DRNG component, or exist as a separate component that collects and stores entropy to be periodically injected into the DRNG through reseeding. Figure 3. CCN-NPTRNG Design Scheme 228. The non-physical noise sources used by NPTRNGs are not internal components of the TOE, but rather external data sources available to the platform. While they may belong to the system hosting the NPTRNG, their behavior is not directly controlled by the designer. These sources must be individually identified and analyzed through heuristic justification, which shall demonstrate that their output is sufficiently unpredictable under the declared operational conditions. Due to their strong dependence on platform-specific configurations and external influences, the evaluation of a CCN-NPTRNG is valid only for the specified operational environment and shall not be extrapolated to others. 229. The raw random numbers collected from non-physical noise sources are combined and accumulated within an entropy pool. This process is performed through a mi

## Role in Source Document
This section is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS.

## Relations
- Parent: [[MEGA]]
- Children: [[4.1_OBJECTIVE|4.1 OBJECTIVE]], [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]], [[4.3_INPUTS|4.3 INPUTS]], [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]], [[EV_p076_4_non_physical_true_random_number_generators_001]]
- Related concepts: [[AIS-31]], [[FCRNG]], [[SP_800-90B|SP 800-90B]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: [[AIS-31]], [[FCRNG]], [[SP_800-90B|SP 800-90B]]
- Evidence: [[EV_p076_4_non_physical_true_random_number_generators_001]]

## Evidence
- Pages 76 to 96: 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS 4.1 OBJECTIVE 222. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-NPTRNG functionality class. 223. The requirements defined in this section are based on those of the NTG.1 functionality class from AIS-31, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-NPTRNG successfully evaluated under this methodology can be consi...
- Evidence notes: [[EV_p076_4_non_physical_true_random_number_generators_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[MEGA_Source_Document|mega.pdf]]
- `evidenced_by` -> [[EV_p076_4_non_physical_true_random_number_generators_001]]
- `has_section` -> [[4.1_OBJECTIVE|4.1 OBJECTIVE]]
- `has_section` -> [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]]
- `has_section` -> [[4.3_INPUTS|4.3 INPUTS]]
- `has_section` -> [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]]
- `includes` -> [[EV_p076_4_non_physical_true_random_number_generators_001]]
- `references` -> [[AIS-31]]
- `references` -> [[FCRNG]]
- `references` -> [[SP_800-90B|SP 800-90B]]

## Incoming edges
- [[MEGA]] -> `has_section`
- [[4.1_OBJECTIVE|4.1 OBJECTIVE]] -> `part_of`
- [[4.2_CCN-NPTRNG_DEFINITION|4.2 CCN-NPTRNG DEFINITION]] -> `part_of`
- [[4.3_INPUTS|4.3 INPUTS]] -> `part_of`
- [[4.4_CCN-NPTRNG_EVALUATION_TASKS|4.4 CCN-NPTRNG EVALUATION TASKS]] -> `part_of`
- [[EV_p076_4_non_physical_true_random_number_generators_001]] -> `references`
