---
id: evidence-note-28
title: EV_p053_note_28_post_processing_types_001
type: evidence_chunk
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
aliases: []
tags:
  - mega
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - "Note 28 [Post-Processing Types]"
---

# EV_p053_note_28_post_processing_types_001

## Evidence text
Note 28 [Post-Processing Types]

To verify the above-mentioned requirements ([PTRNG.10] and Note 27) the effect of the post-processing function (applied to the raw random numbers) on the entropy of the internal random numbers shall be justified. The post-processing function shall be algorithmically defined and belong to one of the following types: - No post-processing: this requires that the raw random numbers have 𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚𝑚 enough min-entropy (ℎ𝑟𝑟𝑟𝑟𝑟𝑟 ≥ 0.98) In this case, the post-processing shall be defined as the identity function. - Algorithmic post-processing: in this case, the post-processing function can be defined as a simple mapping such as XORing consecutive raw random numbers. - Cryptographic post-processing. A demonstration that ℎ𝑖𝑖𝑖𝑖𝑖𝑖 ≥ 0.98 shall be provided. If the raw random numbers already provide sufficient entropy, it suffices to show that the post- processing function does not decrease it. Note 28 [Post-Processing Types] Note: The post-processing function can be defined as a composition of several post-processing steps. In that case, each step shall be analyzed on its own.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.4 POST-PROCESSING EVALUATION, 2.4.1.4.1 Internal Random Numbers Entropy. It supports [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]].

## Relations
- Parent: [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]]

## Incoming edges
- [[Note_28_Post-Processing_Types|Note 28 [Post-Processing Types]]] -> `evidenced_by`
- [[2.4.1.4.1_Internal_Random_Numbers_Entropy|2.4.1.4.1 Internal Random Numbers Entropy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
