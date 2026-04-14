---
id: req-nptrng-05
title: NPTRNG.05
type: requirement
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
test_ids:
  - CCN-NPTRNG-ENTROPY/InternalEntropy
note_ids:
  - Note 60
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-NPTRNG
extraction_confidence: high
---

# NPTRNG.05

## Normative text
- The TOE shall [NPTRNG.05]: - Generate internal numbers for which their min-entropy per bit, ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , shall belong to the interval [0.98, 1-2-32]. - Comply with the following specific note listed in the table below:

Entropy Estimation CCN Class Notes CCN-NPTRNG Note 60

Table 26. Entropy Estimation – Notes

Note 60 [Entropy Content]

An explicit estimation for ℎ𝑖𝑖𝑖𝑖𝑖𝑖 shall be provided. In order to do so: - The entropy provided by each noise source shall be considered. For ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 this, the estimated values of ℎ𝑟𝑟𝑟𝑟𝑛𝑛 for each noise source shall be employed. - It shall be shown that the DRNG performs effective compression up to the claimed level. For this, the DRNG shall be modeled as a composition of random mappings, and the results described in Section 4.4.2 of [FCRNG] for random mappings shall be employed to support the entropy claim ℎ𝑖𝑖𝑖𝑖𝑖𝑖 .

- The tester shall perform the following evaluation test:

## Role in Source Document
This requirement is grounded in MEGA and traced to 4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS, 4.4 CCN-NPTRNG EVALUATION TASKS, 4.4.1 EVALUATION TESTS DEFINITION, 4.4.1.2 ENTROPY ESTIMATION, 4.4.1.2.2 Internal Random Numbers Entropy. It is associated with CCN-NPTRNG.

## Relations
- Parent: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]], [[CCN-NPTRNG-ENTROPY]], [[CCN-NPTRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]], [[CCN-NPTRNG-ENTROPY]], [[CCN-NPTRNG]], [[I_ENT_NP]]
- Inputs: [[I_ENT]], [[I_ENT_NP]]
- Tasks: None recorded.
- Tests: [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]]
- Standards: None recorded.
- Evidence: [[EV_p089_nptrng_05_001]]

## Evidence
- Pages 89 to 89: - The TOE shall [NPTRNG.05]: - Generate internal numbers for which their min-entropy per bit, ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , shall belong to the interval [0.98, 1-2-32]. - Comply with the following specific note listed in the table below: Entropy Estimation CCN Class Notes CCN-NPTRNG Note 60 Table 26. Entropy Estimation – Notes Note 60 [Entropy Content] An explicit estimation for ℎ𝑖𝑖𝑖𝑖𝑖𝑖 shall be provided. In order to do so: - The entropy provided by each noise source shall be considered. For ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 this, the estimated values of ℎ𝑟𝑟𝑟𝑟𝑛𝑛 for each noise source shall be employed. - It shall be shown tha...
- Evidence notes: [[EV_p089_nptrng_05_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_60_Entropy_Content|Note 60 [Entropy Content]]]
- `evidenced_by` -> [[EV_p089_nptrng_05_001]]
- `part_of` -> [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]]
- `part_of` -> [[CCN-NPTRNG-ENTROPY]]
- `requires_input` -> [[I_ENT]]
- `requires_input` -> [[I_ENT_NP]]
- `validated_by` -> [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]]

## Incoming edges
- [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]] -> `has_requirement`
- [[CCN-NPTRNG]] -> `has_requirement`
- [[CCN-NPTRNG-ENTROPY]] -> `has_requirement`
- [[EV_p089_nptrng_05_001]] -> `references`
- [[Table_26_Entropy_Estimation_Notes|Table 26. Entropy Estimation – Notes]] -> `summarizes`
- [[I_ENT_NP]] -> `supports`
- [[CCN-NPTRNG-ENTROPY_InternalEntropy|CCN-NPTRNG-ENTROPY/InternalEntropy]] -> `validates`
