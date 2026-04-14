---
id: evidence-note-49
title: EV_p073_note_49_compression_rate_001
type: evidence_chunk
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
  - "Note 49 [Compression Rate]"
---

# EV_p073_note_49_compression_rate_001

## Evidence text
Note 49 [Compression Rate]

The compression rate of the DRNG, defined as the ratio between the number of input bits and the number of output bits, shall be explicitly determined. The compression rate shall fulfill the following requirements: - It shall be greater than or equal than one, ensuring that the DRNG does not expand its input. - It shall be effective, in the sense that the number of internal random bits output after each seeding or reseeding procedure shall not exceed the size of the internal state. The internal state shall be treated as the narrowest internal width of the DRNG. Example: The intermediate random numbers provided by the inner CCN- PTRNG comprise 4096 bits per reseeding. If the DRNG used as cryptographic post-processing has an internal state of only 256 bits, outputting 4096 internal random number bits before the next reseeding would yield a compression rate of 1, but the compression would not be considered effective. Since the Note 49 [Compression Rate] DRNG’s internal state can only retain 256 bits of entropy, no more than 256 bits may be output after each reseeding. Note: If the above conditions are met, the internal random numbers of the TOE can be assumed to have a min-entropy of at least 0.98 bits per bit, as guaranteed by the inner CCN-PTRNG component. However, if a higher min-entropy claim is desired for the internal random numbers, it shall be shown that the DRNG performs effective compression up to the claimed level. For this, the DRNG shall be modeled as a composition of random mappings, and the results described in Section 4.4.2 of [FCRNG] for random mappings shall be employed to support the entropy claim.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.3 POST-PROCESSING EVALUATION, 3.4.1.3.2 Entropy Injection. It supports [[Note_49_Compression_Rate|Note 49 [Compression Rate]]].

## Relations
- Parent: [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_49_Compression_Rate|Note 49 [Compression Rate]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_49_Compression_Rate|Note 49 [Compression Rate]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_49_Compression_Rate|Note 49 [Compression Rate]]]

## Incoming edges
- [[Note_49_Compression_Rate|Note 49 [Compression Rate]]] -> `evidenced_by`
- [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
