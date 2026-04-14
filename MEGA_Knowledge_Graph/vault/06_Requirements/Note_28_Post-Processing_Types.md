---
id: note-28
title: "Note 28 [Post-Processing Types]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 53
page_end: 54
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
  - Note 28
  - Post-Processing Types
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 28 [Post-Processing Types]

## Normative note
Note 28 [Post-Processing Types]

To verify the above-mentioned requirements ([PTRNG.10] and Note 27) the effect of the post-processing function (applied to the raw random numbers) on the entropy of the internal random numbers shall be justified. The post-processing function shall be algorithmically defined and belong to one of the following types: - No post-processing: this requires that the raw random numbers have 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 enough min-entropy (ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ≥ 0.98) In this case, the post-processing shall be defined as the identity function. - Algorithmic post-processing: in this case, the post-processing function can be defined as a simple mapping such as XORing consecutive raw random numbers. - Cryptographic post-processing. A demonstration that ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98 shall be provided. If the raw random numbers already provide sufficient entropy, it suffices to show that the post- processing function does not decrease it. Note 28 [Post-Processing Types] Note: The post-processing function can be defined as a composition of several post-processing steps. In that case, each step shall be analyzed on its own.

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
- Evidence: [[EV_p053_note_28_post_processing_types_001]]

## Evidence
- Pages 53 to 54: Note 28 [Post-Processing Types] To verify the above-mentioned requirements ([PTRNG.10] and Note 27) the effect of the post-processing function (applied to the raw random numbers) on the entropy of the internal random numbers shall be justified. The post-processing function shall be algorithmically defined and belong to one of the following types: - No post-processing: this requires that the raw random numbers have 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 enough min-entropy (ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ≥ 0.98) In this case, the post-processing shall be defined as the identity function. - Algorithmic post-processing: in this case, the post-p...
- Evidence notes: [[EV_p053_note_28_post_processing_types_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p053_note_28_post_processing_types_001]]
- `part_of` -> [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]]

## Incoming edges
- [[CCN-PTRNG-CONDITIONING_InternalEntropy|CCN-PTRNG-CONDITIONING/InternalEntropy]] -> `constrained_by`
- [[PTRNG.10]] -> `constrained_by`
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `has_note`
- [[CCN-PTRNG]] -> `has_note`
- [[CCN-PTRNG-CONDITIONING]] -> `has_note`
- [[Table_10_Internal_Random_Numbers_Entropy_Notes|Table 10. Internal Random Numbers Entropy – Notes]] -> `has_note`
- [[EV_p053_note_28_post_processing_types_001]] -> `references`
