---
id: note-60
title: "Note 60 [Entropy Content]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 89
page_end: 89
section_refs:
  - 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 4.4 CCN-NPTRNG EVALUATION TASKS
  - 4.4.1 EVALUATION TESTS DEFINITION
  - 4.4.1.2 ENTROPY ESTIMATION
  - 4.4.1.2.2 Internal Random Numbers Entropy
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Entropy Content
  - Note 60
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 60 [Entropy Content]

## Normative note
Note 60 [Entropy Content]

An explicit estimation for ℎ𝑖𝑖𝑖𝑖𝑖𝑖 shall be provided. In order to do so: - The entropy provided by each noise source shall be considered. For ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 this, the estimated values of ℎ𝑟𝑟𝑟𝑟𝑛𝑛 for each noise source shall be employed. - It shall be shown that the DRNG performs effective compression up to the claimed level. For this, the DRNG shall be modeled as a composition of random mappings, and the results described in Section 4.4.2 of [FCRNG] for random mappings shall be employed to support the entropy claim ℎ𝑖𝑖𝑖𝑖𝑖𝑖 .

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.2 ENTROPY ESTIMATION, 4.4.1.2.2 Internal Random Numbers Entropy.

## Relations
- Parent: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]], [[CCN-NPTRNG]], [[CCN-NPTRNG-ENTROPY]], [[Table_26_Entropy_Estimation_Notes|Table 26. Entropy Estimation – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p089_note_60_entropy_content_001]]

## Evidence
- Pages 89 to 89: Note 60 [Entropy Content] An explicit estimation for ℎ𝑖𝑖𝑖𝑖𝑖𝑖 shall be provided. In order to do so: - The entropy provided by each noise source shall be considered. For ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 this, the estimated values of ℎ𝑟𝑟𝑟𝑟𝑛𝑛 for each noise source shall be employed. - It shall be shown that the DRNG performs effective compression up to the claimed level. For this, the DRNG shall be modeled as a composition of random mappings, and the results described in Section 4.4.2 of [FCRNG] for random mappings shall be employed to support the entropy claim ℎ𝑖𝑖𝑖𝑖𝑖𝑖 . - The tester shall perform the followi...
- Evidence notes: [[EV_p089_note_60_entropy_content_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p089_note_60_entropy_content_001]]
- `part_of` -> [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]]

## Incoming edges
- [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]] -> `constrained_by`
- [[NPTRNG.05]] -> `constrained_by`
- [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]] -> `has_note`
- [[CCN-NPTRNG]] -> `has_note`
- [[CCN-NPTRNG-ENTROPY]] -> `has_note`
- [[Table_26_Entropy_Estimation_Notes|Table 26. Entropy Estimation – Notes]] -> `has_note`
- [[EV_p089_note_60_entropy_content_001]] -> `references`
