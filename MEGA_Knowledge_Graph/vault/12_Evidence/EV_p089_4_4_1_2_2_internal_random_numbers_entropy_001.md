---
id: evidence-section-4-4-1-2-2-internal-random-numbers-entropy
title: EV_p089_4_4_1_2_2_internal_random_numbers_entropy_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 89
page_end: 89
section_refs:
  - 4.4.1.2.2 Internal Random Numbers Entropy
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
  - 4.4.1.2.2 Internal Random Numbers Entropy
---

# EV_p089_4_4_1_2_2_internal_random_numbers_entropy_001

## Evidence text
4.4.1.2.2 Internal Random Numbers Entropy - The TOE shall [NPTRNG.05]: - Generate internal numbers for which their min-entropy per bit, ℎ𝑖𝑖𝑖𝑖𝑖𝑖 , shall belong to the interval [0.98, 1-2-32]. - Comply with the following specific note listed in the table below:

Entropy Estimation CCN Class Notes CCN-NPTRNG Note 60

Table 26. Entropy Estimation – Notes

Note 60 [Entropy Content]

An explicit estimation for ℎ𝑖𝑖𝑖𝑖𝑖𝑖 shall be provided. In order to do so: - The entropy provided by each noise source shall be considered. For ℎ𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒𝑒 this, the estimated values of ℎ𝑟𝑟𝑟𝑟𝑛𝑛 for each noise source shall be employed. - It shall be shown that the DRNG performs effective compression up to the claimed level. For this, the DRNG shall be modeled as a composition of random mappings, and the results described in Section 4.4.2 of [FCRNG] for random mappings shall be employed to support the entropy claim ℎ𝑖𝑖𝑖𝑖𝑖𝑖 .

- The tester shall perform the following evaluation test:

CCN-NPTRNG-ENTROPY/InternalEntropy Inputs

Verify, using I_ENT_NP, that: - The TOE generates internal random numbers for which the min-entropy per bit is greater than or equal to 0.98. - The TOE complies with the specific note listed in Table 26. I_ENT_NP In order to do so, the tester shall review the evidence provided in I_ENT, verify the validity of the methods used to support the justification, and reproduce the results by applying those methods.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 4.4.1.2.2 Internal Random Numbers Entropy. It supports [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]].

## Relations
- Parent: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]]

## Incoming edges
- [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]] -> `evidenced_by`
- [[4.4.1.2.2_Internal_Random_Numbers_Entropy|4.4.1.2.2 Internal Random Numbers Entropy]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
