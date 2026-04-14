---
id: standard-ccn-stic-221
title: CCN-STIC-221
type: standard
source_document: MEGA
source_file: mega.pdf
page_start: 120
page_end: 120
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - standard
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# CCN-STIC-221

## Definition
314. This topic defines the evaluation tests required to fulfill the CCN-EDRNG- IMPLEMENTATION evaluation task. 315. An Enhanced Deterministic Random Number Generator (EDRNG) is, by design, an algorithmic construction that derives its security properties from the those of the cryptographic mechanisms it employs. As such, both its design and implementation must be understood and evaluated as cryptographic mechanisms. 316. For this reason, the design and implementation of TOEs belonging to the CCN- EDRNG functionality class (as in the case of the CCN-DRNG functionality class) shall be evaluated following the [CCN-MEMeC] methodology. Its use provides assurance that the TOE implementation corresponds to the declared design, that the cryptographic mechanisms employed and their parametrization are recommended according to [CCN-STIC-221] and that the associated CCN cryptographic requirements are enforced. This implies the secure management of the EDRNG´s internal state and the correct implementation of self-tests.

## Role in Source Document
This standard is grounded in MEGA.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p120_ccn_stic_221_001]]

## Evidence
- Pages 120 to 120: 314. This topic defines the evaluation tests required to fulfill the CCN-EDRNG- IMPLEMENTATION evaluation task. 315. An Enhanced Deterministic Random Number Generator (EDRNG) is, by design, an algorithmic construction that derives its security properties from the those of the cryptographic mechanisms it employs. As such, both its design and implementation must be understood and evaluated as cryptographic mechanisms. 316. For this reason, the design and implementation of TOEs belonging to the CCN- EDRNG functionality class (as in the case of the CCN-DRNG functionality class) shall be evaluat...
- Evidence notes: [[EV_p120_ccn_stic_221_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p120_ccn_stic_221_001]]

## Incoming edges
- [[6.4.1_EVALUATION_TESTS_DEFINITION|6.4.1 EVALUATION TESTS DEFINITION]] -> `references`
- [[6.4.1.1_EDRNG_IMPLEMENTATION|6.4.1.1 EDRNG IMPLEMENTATION]] -> `references`
- [[8_REFERENCES|8 REFERENCES]] -> `references`
- [[EV_p120_ccn_stic_221_001]] -> `references`
- [[MEGA]] -> `references`
