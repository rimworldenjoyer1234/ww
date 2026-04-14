---
id: evidence-section-3-4-1-2-entropy-source-evaluation
title: EV_p071_3_4_1_2_entropy_source_evaluation_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 71
page_end: 72
section_refs:
  - 3.4.1.2 ENTROPY SOURCE EVALUATION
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
  - 3.4.1.2 ENTROPY SOURCE EVALUATION
---

# EV_p071_3_4_1_2_entropy_source_evaluation_001

## Evidence text
3.4.1.2 ENTROPY SOURCE EVALUATION

220. This topic defines the evaluation tests required to fulfill the CCN-HPTRNG- SOURCE evaluation task.

3.4.1.2.1 PTRNG Evaluation - The TOE shall [HPTRNG.02] employ a CCN-PTRNG-compliant PTRNG to generate the intermediate random numbers that are input into the DRNG post-processing component and comply with the specific note listed in the table below:

PTRNG Evaluation CCN Class Notes CCN-HPTRNG Note 48

Table 19. PTRNG Evaluation – Notes

Note 48 [Inner PTRNG Health]

The health tests implemented by the inner CCN-PTRNG shall take into account that the CCN-DRNG post-processing component acts as the consuming application of the intermediate random numbers. In particular, the DRNG shall be treated as an entropy buffer that may hold some residual entropy even after the failure of the physical noise source. Therefore, alarms raised by the inner PTRNG Health Test must trigger output control logic at the CCN-HPTRNG level. In particular, in the case of the Total Failure Test, after a total failure: - If no intermediate random numbers are available, the TOE shall not output any further internal random numbers. Note 48 [Inner PTRNG Health] - Alternatively, if intermediate random numbers are available and - taking into account the role of the DRNG’s effective internal state - the TOE shall output at most t′ bits, where t′ is the amount of entropy remaining in the DRNG’s internal state prior to failure. This note shall be evaluated (and the vendor shall provide evidence for it) in the context of the CCN-PTRNG-HEALTH evaluation task of the inner PTRNG employed by the TOE.

- The tester shall perform the following evaluation test:

CCN-HPTRNG-SOURCE/PTRNG Inputs

Verify that the implemented internal PTRNG is compliant with the CCN-PTRNG functionality class. Both of the following options are valid for this verification: - Perform an evaluation in accordance with the present I_TDS methodology to verify compliance with the corresponding requirem

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 3.4.1.2 ENTROPY SOURCE EVALUATION. It supports [[3.4.1.2_ENTROPY_SOURCE_EVALUATION|3.4.1.2 ENTROPY SOURCE EVALUATION]].

## Relations
- Parent: [[3.4.1.2_ENTROPY_SOURCE_EVALUATION|3.4.1.2 ENTROPY SOURCE EVALUATION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[3.4.1.2_ENTROPY_SOURCE_EVALUATION|3.4.1.2 ENTROPY SOURCE EVALUATION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[3.4.1.2_ENTROPY_SOURCE_EVALUATION|3.4.1.2 ENTROPY SOURCE EVALUATION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[3.4.1.2_ENTROPY_SOURCE_EVALUATION|3.4.1.2 ENTROPY SOURCE EVALUATION]]

## Incoming edges
- [[3.4.1.2_ENTROPY_SOURCE_EVALUATION|3.4.1.2 ENTROPY SOURCE EVALUATION]] -> `evidenced_by`
- [[3.4.1.2_ENTROPY_SOURCE_EVALUATION|3.4.1.2 ENTROPY SOURCE EVALUATION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
