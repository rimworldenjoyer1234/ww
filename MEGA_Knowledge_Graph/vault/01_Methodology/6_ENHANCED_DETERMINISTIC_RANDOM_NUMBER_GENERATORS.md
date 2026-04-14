---
id: section-6-enhanced-deterministic-random-number-generators
title: 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
type: section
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
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS

## Definition
6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS

6.1 OBJECTIVE 303. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-EDRNG functionality class. 304. The requirements defined in this section are based on those of the DRG.4 functionality class from AIS-20, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. Many of the requirements and evaluation tasks coincide with those defined for the CCN-DRNG functionality class, as the CCN- EDRNG builds upon it by incorporating enhanced forward secrecy capabilities. The evaluation tasks have been designed so that any CCN-EDRNG successfully evaluated under this methodology can be considered DRG.4 compliant.

6.2 CCN-EDRNG DEFINITION 305. Enhanced Deterministic Random Number Generators, denoted by EDRNG, are a type of RNG that generates random numbers through deterministic algorithms supported by the injection of fresh entropy. 306. A EDRNG is claimed to belong to the CCN-EDRNG functionality class if has been successfully evaluated under the present methodology. CCN-EDRNG is a CCN class that extends the security requirements of CCN-DRNG class by adding the enhanced forward secrecy capability. 307. The general structure of the CCN-EDRNG is shown in Figure 5.

Figure 5. CCN-EDRNG Design Scheme 308. For a DRNG to comply with CCN-EDRNG functionality class: - The DRNG must be capable of performing at least one of the following: triggering a reseeding procedure or accepting high-entropy additional input— provided by at least 240 bits of min-entropy—through its state transition function. - Any fresh entropy—i.e., the seed material used in the reseeding process and the high-entropy additional input—inserted into the DRNG must be provided by a validated CCN-PTRNG.

6.3 INPUTS 309. For EDRNGs, the evidence to be provided shall consist of the same inputs defined for DRNGs (I_IMP_DRNG and either I_VQ_DRNG or I_90A) supplemented with the specific evidence required to demonstrate compliance with the enhanced forward secrecy requirement [EDRNG.14]. This includes a clear description of the mechanism used to inject fresh entropy and justification that it guarantees at least 240 bits of min-entropy when required, in accordance with the applicable reseeding or additional input procedures.

6.4 CCN-EDRNG EVALUATION TASKS 310. This section defines the specific requirements for Enhanced Deterministic Random Number Generators, as established by CCN, which must be successfully evaluated for the TOE generator to be recognized as a CCN-EDRNG approved RNG. 311. The following list of evaluation tasks related to the CCN-EDRNG requirements have been defined:

CCN-EDRNG CCN-EDRNG-IMPLEMENTATION EVALUATION TASK

The tester shall. verify, using I_VQ_DRNG (or I_90A), that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology at level CL2 or CL3. This ta

## Role in Source Document
This section is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS.

## Relations
- Parent: [[MEGA]]
- Children: [[6.1_OBJECTIVE|6.1 OBJECTIVE]], [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]], [[6.3_INPUTS|6.3 INPUTS]], [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]], [[EV_p116_6_enhanced_deterministic_random_number_generators_001]]
- Related concepts: [[AIS-20]], [[CCN-MEMeC]], [[FCRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: [[AIS-20]], [[CCN-MEMeC]], [[FCRNG]]
- Evidence: [[EV_p116_6_enhanced_deterministic_random_number_generators_001]]

## Evidence
- Pages 116 to 130: 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS 6.1 OBJECTIVE 303. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-EDRNG functionality class. 304. The requirements defined in this section are based on those of the DRG.4 functionality class from AIS-20, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. Many of the requirements and evaluation tasks coincide with those defined for the CCN-DRNG functionality class, as th...
- Evidence notes: [[EV_p116_6_enhanced_deterministic_random_number_generators_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[MEGA_Source_Document|mega.pdf]]
- `evidenced_by` -> [[EV_p116_6_enhanced_deterministic_random_number_generators_001]]
- `has_section` -> [[6.1_OBJECTIVE|6.1 OBJECTIVE]]
- `has_section` -> [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]]
- `has_section` -> [[6.3_INPUTS|6.3 INPUTS]]
- `has_section` -> [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]]
- `includes` -> [[EV_p116_6_enhanced_deterministic_random_number_generators_001]]
- `references` -> [[AIS-20]]
- `references` -> [[CCN-MEMeC]]
- `references` -> [[FCRNG]]

## Incoming edges
- [[MEGA]] -> `has_section`
- [[6.1_OBJECTIVE|6.1 OBJECTIVE]] -> `part_of`
- [[6.2_CCN-EDRNG_DEFINITION|6.2 CCN-EDRNG DEFINITION]] -> `part_of`
- [[6.3_INPUTS|6.3 INPUTS]] -> `part_of`
- [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]] -> `part_of`
- [[EV_p116_6_enhanced_deterministic_random_number_generators_001]] -> `references`
