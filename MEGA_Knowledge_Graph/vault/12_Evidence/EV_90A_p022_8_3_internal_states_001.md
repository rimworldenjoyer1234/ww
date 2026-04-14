---
id: evidence-sp90a-section-8-3-internal-states
title: EV_90A_p022_8_3_internal_states_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 22
page_end: 22
section_refs:
  - 8.3 Internal States
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 8.3 Internal States
---

# EV_90A_p022_8_3_internal_states_001

## Evidence text
8.3 Internal States

During instantiation, an initial internal state is derived from the seed. The internal state for an instantiation includes: 1. The working state: a. One or more values that are derived from the seed and become part of the internal state; these values shall remain secret, and b. A count of the number of requests produced since the instantiation was seeded or reseeded. 2. Administrative information (e.g., security strength and prediction resistance flag). The internal state shall be protected at least as well as the intended use of the pseudorandom output bits requested by the consuming application. A DRBG mechanism implementation may be designed to handle multiple instantiations. Each DRBG instantiation shall have its own internal state. The internal state for one DRBG instantiation shall not be used as the internal state for a different instantiation.

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.3 Internal States. It supports [[8.3_Internal_States|8.3 Internal States]].

## Relations
- Parent: [[8.3_Internal_States|8.3 Internal States]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[8.3_Internal_States|8.3 Internal States]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[8.3_Internal_States|8.3 Internal States]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[8.3_Internal_States|8.3 Internal States]]

## Incoming edges
- [[8.3_Internal_States|8.3 Internal States]] -> `evidenced_by`
- [[8.3_Internal_States|8.3 Internal States]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
