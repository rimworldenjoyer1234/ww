---
id: evidence-mega
title: EV_p008_mega_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 8
page_end: 10
section_refs:
  - 1.1 OBJECTIVE
  - 1.2 STRUCTURE OF THE DOCUMENT
  - 1.3 EVALUATION PROCESS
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
  - MEGA
---

# EV_p008_mega_001

## Evidence text
1.1 OBJECTIVE 3. The objective of this document is to define the CCN-MEGA methodology, a common methodology for the evaluation of Random Number Generators (RNGs) integrated in technological products undergoing evaluation within the Spanish certification scheme. 4. In particular, this methodology supports the Cryptographic Mechanisms Evaluation Methodology [CCN-MEMeC], which, when random number generators are used, mandates that they belong to the functionality classes recommended by the CCN and have been successfully evaluated in accordance with the present methodology. 5. The present methodology establishes requirements and evaluation criteria aligned with both the German AIS 20/31 standards—developed by the Bundesamt für Sicherheit in der Informationstechnik (BSI)—and the random bit generation standards of the U.S. National Institute of Standards and Technology (NIST), the Special Publications [SP 800-90A], [SP 800-90B], and [SP 800-90C]. As such, the methodology adds value to ongoing efforts aimed at harmonizing global frameworks for the evaluation of random number generators.

1.2 STRUCTURE OF THE DOCUMENT 6. This methodology applies to different CCN-approved functionality classes for random number generators. A generator belongs to a given functionality class if it is successfully evaluated according to the specific set of tasks defined in this methodology for that class. 7. The supported functionality classes are: - CCN-PTRNG: Physical True Random Number Generator. RNGs that extract entropy from dedicated hardware components exploiting physical noise phenomena. - CCN-NPTRNG: Non-Physical True Random Number Generator. RNGs based on non-dedicated or system-level sources. - CCN-HPTRNG: Hybrid True Random Number Generator. RNGs that combine a CCN-PTRNG and a CCN-DRNG as the post-processing component. - CCN-DRNG: Deterministic Random Number Generator. RNGs that use deterministic cryptographic constructions seeded with sufficient entropy. - CCN-EDRNG: Deterministic

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 1.1 OBJECTIVE, 1.2 STRUCTURE OF THE DOCUMENT, 1.3 EVALUATION PROCESS. It supports [[MEGA]].

## Relations
- Parent: [[1.3_EVALUATION_PROCESS|1.3 EVALUATION PROCESS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[MEGA]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[MEGA]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[MEGA]]

## Incoming edges
- [[MEGA]] -> `evidenced_by`
- [[1.3_EVALUATION_PROCESS|1.3 EVALUATION PROCESS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
