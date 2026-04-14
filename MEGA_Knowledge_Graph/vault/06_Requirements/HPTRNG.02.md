---
id: req-hptrng-02
title: HPTRNG.02
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 71
page_end: 72
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.2 ENTROPY SOURCE EVALUATION
  - 3.4.1.2.1 PTRNG Evaluation
requirement_ids: []
task_ids: []
test_ids:
  - CCN-HPTRNG-SOURCE/PTRNG
note_ids:
  - Note 48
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

# HPTRNG.02

## Normative text
- The TOE shall [HPTRNG.02] employ a CCN-PTRNG-compliant PTRNG to generate the intermediate random numbers that are input into the DRNG post-processing component and comply with the specific note listed in the table below:

PTRNG Evaluation CCN Class Notes CCN-HPTRNG Note 48

Table 19. PTRNG Evaluation – Notes

Note 48 [Inner PTRNG Health]

The health tests implemented by the inner CCN-PTRNG shall take into account that the CCN-DRNG post-processing component acts as the consuming application of the intermediate random numbers. In particular, the DRNG shall be treated as an entropy buffer that may hold some residual entropy even after the failure of the physical noise source. Therefore, alarms raised by the inner PTRNG Health Test must trigger output control logic at the CCN-HPTRNG level. In particular, in the case of the Total Failure Test, after a total failure: - If no intermediate random numbers are available, the TOE shall not output any further internal random numbers. Note 48 [Inner PTRNG Health] - Alternatively, if intermediate random numbers are available and - taking into account the role of the DRNG’s effective internal state - the TOE shall output at most t′ bits, where t′ is the amount of entropy remaining in the DRNG’s internal state prior to failure. This note shall be evaluated (and the vendor shall provide evidence for it) in the context of the CCN-PTRNG-HEALTH evaluation task of the inner PTRNG employed by the TOE.

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.2 ENTROPY SOURCE EVALUATION, 3.4.1.2.1 PTRNG Evaluation. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]], [[CCN-HPTRNG-SOURCE]], [[CCN-HPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]], [[CCN-HPTRNG-SOURCE]], [[CCN-HPTRNG]], [[I_HPTRNG]]
- Inputs: [[I_HEALTH]], [[I_IMP]], [[I_IRN]], [[I_SM]], [[I_TDS]], [[I_TEST]], [[I_VAL]]
- Tasks: None recorded.
- Tests: [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]
- Standards: None recorded.
- Evidence: [[EV_p071_hptrng_02_001]]

## Evidence
- Pages 71 to 72: - The TOE shall [HPTRNG.02] employ a CCN-PTRNG-compliant PTRNG to generate the intermediate random numbers that are input into the DRNG post-processing component and comply with the specific note listed in the table below: PTRNG Evaluation CCN Class Notes CCN-HPTRNG Note 48 Table 19. PTRNG Evaluation – Notes Note 48 [Inner PTRNG Health] The health tests implemented by the inner CCN-PTRNG shall take into account that the CCN-DRNG post-processing component acts as the consuming application of the intermediate random numbers. In particular, the DRNG shall be treated as an entropy buffer that m...
- Evidence notes: [[EV_p071_hptrng_02_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_48_Inner_PTRNG_Health|Note 48 [Inner PTRNG Health]]]
- `evidenced_by` -> [[EV_p071_hptrng_02_001]]
- `part_of` -> [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]]
- `part_of` -> [[CCN-HPTRNG-SOURCE]]
- `requires_input` -> [[I_HEALTH]]
- `requires_input` -> [[I_IMP]]
- `requires_input` -> [[I_IRN]]
- `requires_input` -> [[I_SM]]
- `requires_input` -> [[I_TDS]]
- `requires_input` -> [[I_TEST]]
- `requires_input` -> [[I_VAL]]
- `validated_by` -> [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]]

## Incoming edges
- [[3.4.1.2.1_PTRNG_Evaluation|3.4.1.2.1 PTRNG Evaluation]] -> `has_requirement`
- [[CCN-HPTRNG]] -> `has_requirement`
- [[CCN-HPTRNG-SOURCE]] -> `has_requirement`
- [[EV_p071_hptrng_02_001]] -> `references`
- [[Table_19_PTRNG_Evaluation_Notes|Table 19. PTRNG Evaluation – Notes]] -> `summarizes`
- [[I_HPTRNG]] -> `supports`
- [[CCN-HPTRNG-SOURCE_PTRNG|CCN-HPTRNG-SOURCE/PTRNG]] -> `validates`
