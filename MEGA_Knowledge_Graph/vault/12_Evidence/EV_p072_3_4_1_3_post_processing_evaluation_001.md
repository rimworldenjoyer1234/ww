---
id: evidence-section-3-4-1-3-post-processing-evaluation
title: EV_p072_3_4_1_3_post_processing_evaluation_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 72
page_end: 75
section_refs:
  - 3.4.1.3 POST-PROCESSING EVALUATION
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
  - 3.4.1.3 POST-PROCESSING EVALUATION
---

# EV_p072_3_4_1_3_post_processing_evaluation_001

## Evidence text
3.4.1.3 POST-PROCESSING EVALUATION

221. This topic defines the evaluation tests required to fulfill the CCN-HPTRNG- POSTPROCESSING evaluation task.

3.4.1.3.1 DRNG Evaluation - The TOE shall [HPTRNG.03] employ a DRNG that is algorithmically compliant to the CCN-DRNG functionality class acting as its post-processing component which takes the intermediate random numbers as input and outputs the internal random numbers. - The tester shall perform the following evaluation test: CCN-HPTRNG-POSTPROCESSING/DRNG Inputs

Perform tasks CCN-DRNG-IMPLEMENTATION and CCN-DRNG- ALGORITHMIC to confirm that the DRNG post-processing I_VQ_DRNG component implemented by the TOE complies with the I_90A corresponding requirements of the CCN-DRNG functionality I_IMP_DRNG class.

3.4.1.3.2 Entropy Injection - The TOE shall [HPTRNG.04]: - Input its intermediate random numbers into the DRNG via seeding (at instantiation) and via reseeding and/or additional input for entropy refresh, and it shall be guaranteed that the DRNG does not expand its input sequence. - Comply with the specific notes listed in the table below:

Entropy Injection CCN Class Notes Note 49 CCN-HPTRNG Note 50 Note 51

Table 20. Entropy Injection – Notes

Note 49 [Compression Rate]

The compression rate of the DRNG, defined as the ratio between the number of input bits and the number of output bits, shall be explicitly determined. The compression rate shall fulfill the following requirements: - It shall be greater than or equal than one, ensuring that the DRNG does not expand its input. - It shall be effective, in the sense that the number of internal random bits output after each seeding or reseeding procedure shall not exceed the size of the internal state. The internal state shall be treated as the narrowest internal width of the DRNG. Example: The intermediate random numbers provided by the inner CCN- PTRNG comprise 4096 bits per reseeding. If the DRNG used as cryptographic post-processing has an internal state of only

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3.4.1.3 POST-PROCESSING EVALUATION. It supports [[3.4.1.3_POST-PROCESSING_EVALUATION|3.4.1.3 POST-PROCESSING EVALUATION]].

## Relations
- Parent: [[3.4.1.3_POST-PROCESSING_EVALUATION|3.4.1.3 POST-PROCESSING EVALUATION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[3.4.1.3_POST-PROCESSING_EVALUATION|3.4.1.3 POST-PROCESSING EVALUATION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[3.4.1.3_POST-PROCESSING_EVALUATION|3.4.1.3 POST-PROCESSING EVALUATION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[3.4.1.3_POST-PROCESSING_EVALUATION|3.4.1.3 POST-PROCESSING EVALUATION]]

## Incoming edges
- [[3.4.1.3_POST-PROCESSING_EVALUATION|3.4.1.3 POST-PROCESSING EVALUATION]] -> `evidenced_by`
- [[3.4.1.3_POST-PROCESSING_EVALUATION|3.4.1.3 POST-PROCESSING EVALUATION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
