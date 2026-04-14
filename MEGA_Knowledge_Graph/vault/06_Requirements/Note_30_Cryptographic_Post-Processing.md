---
id: note-30
title: "Note 30 [Cryptographic Post-Processing]"
type: note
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
aliases:
  - Cryptographic Post-Processing
  - Note 30
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 30 [Cryptographic Post-Processing]

## Normative note
Note 30 [Cryptographic Post-Processing]

If the TOE implements a cryptographic post-processing function, the justification and evaluation effort is significantly reduced: - The requirement stated in Note 27 shall be justified based on distributional assumptions derived from the widely recognized cryptographic assumptions in relation with the employed construction. For example, this applies when the employed cryptographic construction can be modeled as a pseudorandom function (PRF) under standard assumptions. - To demonstrate the effect of the cryptographic post-processing function on the entropy of the internal random numbers (requirement [PTRNG.10]), the method described in [SP 800-90B], Section 3.1.5 shall be applied considering the following: o The narrowest internal width, 𝑛𝑛𝑛𝑛, of the post-processing function shall be defined and justified based on the employed cryptographic construction. o The min-entropy per internal random number bit, shall be estimated as: Note 30 [Cryptographic Post-Processing] ℎ𝑜𝑜𝑜𝑜𝑜𝑜 ℎ𝑖𝑖𝑖𝑖𝑖𝑖 = 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 where ℎ𝑜𝑜𝑜𝑜𝑜𝑜 is the min-entropy of the output as computed by the Output_Entropy() function defined in [SP 800-90B], and 𝑛𝑛𝑜𝑜𝑜𝑜𝑜𝑜 is the bit length of the internal random numbers, as defined in the same specification. In any case, the above-mentioned methods can be applied provided that the cryptographic construction can be successfully evaluated under the [CCN- MEMeC] evaluation framework. Note: The tester shall accept that the post-processing function qualifies as cryptographic. For instance, constructions such as LFSRs shall not be considered cryptographic.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.1 Internal Random Numbers Entropy.

## Relations
- Parent: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[CCN-PTRNG]], [[CCN-PTRNG-CONDITIONING]], [[Table_10_Internal_Random_Numbers_Entropy_Notes|Table 10. Internal Random Numbers Entropy – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p054_note_30_cryptographic_post_processing_001]]

## Evidence
- Pages 54 to 55: Note 30 [Cryptographic Post-Processing] If the TOE implements a cryptographic post-processing function, the justification and evaluation effort is significantly reduced: - The requirement stated in Note 27 shall be justified based on distributional assumptions derived from the widely recognized cryptographic assumptions in relation with the employed construction. For example, this applies when the employed cryptographic construction can be modeled as a pseudorandom function (PRF) under standard assumptions. - To demonstrate the effect of the cryptographic post-processing function on the ent...
- Evidence notes: [[EV_p054_note_30_cryptographic_post_processing_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p054_note_30_cryptographic_post_processing_001]]
- `part_of` -> [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]

## Incoming edges
- [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]] -> `constrained_by`
- [[PTRNG.10]] -> `constrained_by`
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-CONDITIONING]] -> `has_note`
- [[Table_10_Internal_Random_Numbers_Entropy_Notes|Table 10. Internal Random Numbers Entropy – Notes]] -> `has_note`
- [[EV_p054_note_30_cryptographic_post_processing_001]] -> `references`
