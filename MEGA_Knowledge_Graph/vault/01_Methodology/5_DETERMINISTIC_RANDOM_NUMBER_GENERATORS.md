---
id: section-5-deterministic-random-number-generators
title: 5 DETERMINISTIC RANDOM NUMBER GENERATORS
type: section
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
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 5 DETERMINISTIC RANDOM NUMBER GENERATORS

## Definition
5 DETERMINISTIC RANDOM NUMBER GENERATORS

5.1 OBJECTIVE 263. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-DRNG functionality class. 264. The requirements defined in this section are based on those of the DRG.3 functionality class from AIS-20, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-DRNG successfully evaluated under this methodology can be considered DRG.3 compliant. 265. This methodology explicitly accounts for the security guarantees already established for constructions such as Hash_DRBG and HMAC_DRBG. As a result, CCN-DRNG implementations based on these mechanisms may be subject to a more streamlined evaluation process.

5.2 CCN-DRNG DEFINITION 266. Deterministic Random Number Generators (DRNGs) is a type of RNG that produces pseudo-random numbers using deterministic algorithms. 267. DRNGs are cryptographic components that generate pseudo-random bit sequences through fully deterministic algorithms. Their operation is entirely defined by an initial internal state—typically derived from seed material obtained during instantiation—and by a combination of cryptographically secure state transition and output functions. 268. A DRNG is claimed to belong to the CCN-DRNG functionality class if has been successfully evaluated under the present methodology.

Figure 4. CCN-DRNG Design Scheme 269. The general structure of the CCN-DRNG is shown in Figure 4 and its operation is based on the following procedures: DRNG Instantiation 270. First, the DRNG is instantiated. The instantiation process of a DRNG begins by acquiring seed material by means of the seeding procedure. The seed material may be combined with a personalization string, to generate a seed. This seed is then used to create the initial internal state of the DRNG. In the case of a CCN- DRNG, the seed material must originate from a valid entropy source, which shall be evaluated by the present methodology. Internal State Evolution 271. Once instantiated, the state transition function, denoted as 𝜙𝜙, updates the internal state during the life cycle of the DRNG instance. 272. For the CCN-DRNG functionality class, both the reseeding procedure and the insertion of the additional input are optional. In DRNGs that do not support either feature, identical seed material will lead to identical internal random numbers, due to the deterministic nature of the generation process. Output Generation 273. Upon receiving an external request from the consuming application, the output function, denoted as 𝜓𝜓, generates internal random numbers from the current internal state in response to the request. These internal random numbers represent the cryptographic output of the DRNG, which supports a concrete security strength.

5.3 INPUTS 274. In order to simplify the revision of th

## Role in Source Document
This section is grounded in MEGA and traced to 5 DETERMINISTIC RANDOM NUMBER GENERATORS.

## Relations
- Parent: [[MEGA]]
- Children: [[5.1_OBJECTIVE|5.1 OBJECTIVE]], [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]], [[5.3_INPUTS|5.3 INPUTS]], [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[EV_p097_5_deterministic_random_number_generators_001]]
- Related concepts: [[AIS-20]], [[FCRNG]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: [[AIS-20]], [[FCRNG]]
- Evidence: [[EV_p097_5_deterministic_random_number_generators_001]]

## Evidence
- Pages 97 to 115: 5 DETERMINISTIC RANDOM NUMBER GENERATORS 5.1 OBJECTIVE 263. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-DRNG functionality class. 264. The requirements defined in this section are based on those of the DRG.3 functionality class from AIS-20, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-DRNG successfully evaluated under this methodology can be considered DR...
- Evidence notes: [[EV_p097_5_deterministic_random_number_generators_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[MEGA_Source_Document|mega.pdf]]
- `evidenced_by` -> [[EV_p097_5_deterministic_random_number_generators_001]]
- `has_section` -> [[5.1_OBJECTIVE|5.1 OBJECTIVE]]
- `has_section` -> [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]]
- `has_section` -> [[5.3_INPUTS|5.3 INPUTS]]
- `has_section` -> [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]]
- `includes` -> [[EV_p097_5_deterministic_random_number_generators_001]]
- `references` -> [[AIS-20]]
- `references` -> [[FCRNG]]

## Incoming edges
- [[MEGA]] -> `has_section`
- [[5.1_OBJECTIVE|5.1 OBJECTIVE]] -> `part_of`
- [[5.2_CCN-DRNG_DEFINITION|5.2 CCN-DRNG DEFINITION]] -> `part_of`
- [[5.3_INPUTS|5.3 INPUTS]] -> `part_of`
- [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]] -> `part_of`
- [[EV_p097_5_deterministic_random_number_generators_001]] -> `references`
