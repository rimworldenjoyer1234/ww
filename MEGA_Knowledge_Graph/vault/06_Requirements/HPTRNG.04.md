---
id: req-hptrng-04
title: HPTRNG.04
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 73
page_end: 74
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.3 POST-PROCESSING EVALUATION
  - 3.4.1.3.2 Entropy Injection
requirement_ids: []
task_ids: []
test_ids:
  - CCN-HPTRNG-POSTPROCESSING/EntropyInjection
note_ids:
  - Note 49
  - Note 50
  - Note 51
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# HPTRNG.04

## Normative text
- The TOE shall [HPTRNG.04]: - Input its intermediate random numbers into the DRNG via seeding (at instantiation) and via reseeding and/or additional input for entropy refresh, and it shall be guaranteed that the DRNG does not expand its input sequence. - Comply with the specific notes listed in the table below:

Entropy Injection CCN Class Notes Note 49 CCN-HPTRNG Note 50 Note 51

Table 20. Entropy Injection – Notes

Note 49 [Compression Rate]

The compression rate of the DRNG, defined as the ratio between the number of input bits and the number of output bits, shall be explicitly determined. The compression rate shall fulfill the following requirements: - It shall be greater than or equal than one, ensuring that the DRNG does not expand its input. - It shall be effective, in the sense that the number of internal random bits output after each seeding or reseeding procedure shall not exceed the size of the internal state. The internal state shall be treated as the narrowest internal width of the DRNG. Example: The intermediate random numbers provided by the inner CCN- PTRNG comprise 4096 bits per reseeding. If the DRNG used as cryptographic post-processing has an internal state of only 256 bits, outputting 4096 internal random number bits before the next reseeding would yield a compression rate of 1, but the compression would not be considered effective. Since the Note 49 [Compression Rate] DRNG’s internal state can only retain 256 bits of entropy, no more than 256 bits may be output after each reseeding. Note: If the above conditions are met, the internal random numbers of the TOE can be assumed to have a min-entropy of at least 0.98 bits per bit, as guaranteed by the inner CCN-PTRNG component. However, if a higher min-entropy claim is desired for the internal random numbers, it shall be shown that the DRNG performs effective compression up to the claimed level. For this, the DRNG shall be modeled as a composition of random mappings, and the results described in Section 4.4.2 of [FCRNG] for random mappings shall be employed to support the entropy claim.

Note 50 [Reseeding Option]

If the reseeding procedure is used to incorporate the intermediate random numbers, the state transition function of the DRNG shall be applied after the last internal random number has been generated. When the PTRNG starts, the internal state of the DRNG (used as the cryptographic post-processing component) has not yet received any entropy from the intermediate random numbers. Thus, only during start-up may a seeding procedure be used instead of a reseeding procedure.

Note 51 [Entropy Injection Justification]

The requirements defined in [HPTRNG.04] and the associated previous notes shall be justified in the context of the seeding and reseeding procedures and/or the additional input mechanism of the DRNG component used by the TOE. Accordingly, during the evaluation of the DRNG as a CCN-DRNG in accordance with the present methodology, the vendor shall provide the necessary evidence that the DRNG complies with these requirements, and the tester shall verify such compliance within the scope of the DRNG evaluation.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.3 POST-PROCESSING EVALUATION, 3.4.1.3.2 Entropy Injection. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]], [[CCN-HPTRNG-POSTPROCESSING]], [[CCN-HPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]], [[CCN-HPTRNG-POSTPROCESSING]], [[CCN-HPTRNG]], [[I_HPTRNG]]
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]]
- Standards: None recorded.
- Evidence: [[EV_p073_hptrng_04_001]]

## Evidence
- Pages 73 to 74: - The TOE shall [HPTRNG.04]: - Input its intermediate random numbers into the DRNG via seeding (at instantiation) and via reseeding and/or additional input for entropy refresh, and it shall be guaranteed that the DRNG does not expand its input sequence. - Comply with the specific notes listed in the table below: Entropy Injection CCN Class Notes Note 49 CCN-HPTRNG Note 50 Note 51 Table 20. Entropy Injection – Notes Note 49 [Compression Rate] The compression rate of the DRNG, defined as the ratio between the number of input bits and the number of output bits, shall be explicitly determined....
- Evidence notes: [[EV_p073_hptrng_04_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_49_Compression_Rate|Note 49 [Compression Rate]]]
- `constrained_by` -> [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]]
- `constrained_by` -> [[Note_51_Entropy_Injection_Justification|Note 51 [Entropy Injection Justification]]]
- `evidenced_by` -> [[EV_p073_hptrng_04_001]]
- `part_of` -> [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]]
- `part_of` -> [[CCN-HPTRNG-POSTPROCESSING]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]]

## Incoming edges
- [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]] -> `has_requirement`
- [[CCN-HPTRNG]] -> `has_requirement`
- [[CCN-HPTRNG-POSTPROCESSING]] -> `has_requirement`
- [[EV_p073_hptrng_04_001]] -> `references`
- [[Table_20_Entropy_Injection_Notes|Table 20. Entropy Injection – Notes]] -> `summarizes`
- [[I_HPTRNG]] -> `supports`
- [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]] -> `validates`
