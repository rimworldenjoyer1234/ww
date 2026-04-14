---
id: evidence-note-30
title: EV_p054_note_30_cryptographic_post_processing_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 54
page_end: 55
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.4 POST-PROCESSING EVALUATION
  - 2.4.1.4.1 Internal Random Numbers Entropy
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
  - "Note 30 [Cryptographic Post-Processing]"
---

# EV_p054_note_30_cryptographic_post_processing_001

## Evidence text
Note 30 [Cryptographic Post-Processing]

If the TOE implements a cryptographic post-processing function, the justification and evaluation effort is significantly reduced: - The requirement stated in Note 27 shall be justified based on distributional assumptions derived from the widely recognized cryptographic assumptions in relation with the employed construction. For example, this applies when the employed cryptographic construction can be modeled as a pseudorandom function (PRF) under standard assumptions. - To demonstrate the effect of the cryptographic post-processing function on the entropy of the internal random numbers (requirement [PTRNG.10]), the method described in [SP 800-90B], Section 3.1.5 shall be applied considering the following: o The narrowest internal width, 𝑛𝑛𝑛𝑛, of the post-processing function shall be defined and justified based on the employed cryptographic construction. o The min-entropy per internal random number bit, shall be estimated as: Note 30 [Cryptographic Post-Processing] ℎ𝑜𝑜𝑜𝑜𝑜𝑜 ℎ𝑖𝑖𝑖𝑖𝑖𝑖 = 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 where ℎ𝑜𝑜𝑜𝑜𝑜𝑜 is the min-entropy of the output as computed by the Output_Entropy() function defined in [SP 800-90B], and 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 is the bit length of the internal random numbers, as defined in the same specification. In any case, the above-mentioned methods can be applied provided that the cryptographic construction can be successfully evaluated under the [CCN- MEMeC] evaluation framework. Note: The tester shall accept that the post-processing function qualifies as cryptographic. For instance, constructions such as LFSRs shall not be considered cryptographic.

- The tester shall perform the following evaluation test:

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.1 Internal Random Numbers Entropy. It supports [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]].

## Relations
- Parent: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]]

## Incoming edges
- [[Note_30_Cryptographic_Post-Processing|Note 30 [Cryptographic Post-Processing]]] -> `evidenced_by`
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
