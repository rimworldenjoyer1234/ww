---
id: sp90a-procedure-minimal-documentation-requirements
title: Minimal Documentation Requirements
type: procedure
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 71
page_end: 71
section_refs:
  - 11.1 Minimal Documentation Requirements
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - procedure
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Minimal Documentation Requirements

## Definition
11.1 Minimal Documentation Requirements

A set of documentation shall be developed that will provide assurance to users and validators that the DRBG mechanisms in this Recommendation have been implemented properly. Much of this documentation could be placed in a user manual. This documentation shall consist of the following as a minimum: - Document the method for obtaining entropy input. - Document how the implementation has been designed to permit implementation validation and health testing. - Document the type of DRBG mechanism (e.g., CTR_DRBG), and the cryptographic primitives used (e.g., AES-128 or SHA-256). - Document the security strengths supported by the implementation. - Document features supported by the implementation (e.g., prediction resistance, personalization string, additional input, etc.). - If DRBG mechanism functions are distributed, specify the mechanisms that are used to protect the confidentiality and integrity of the internal state or parts of the internal state that are transferred between the distributed DRBG mechanism sub-boundaries (i.e., provide documentation about the secure channel). - In the case of the CTR_DRBG, indicate whether a derivation function is provided. If a derivation function is not used, document that the implementation can only be used when full entropy input is available. - Document any support functions other than health testing. - If periodic testing is performed for the generate function, document the intervals and provide a justification for the selected intervals (see Section 11.3.3). - Document whether the DRBG functions can be tested on demand. - Document how the integrity of the health tests will be determined subsequent to implementation validation testing.

## Role in Source Document
This procedure is grounded in SP 800-90A Rev. 1 and traced to 11.1 Minimal Documentation Requirements.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p071_minimal_documentation_requirements_001]]

## Evidence
- Pages 71 to 71: 11.1 Minimal Documentation Requirements A set of documentation shall be developed that will provide assurance to users and validators that the DRBG mechanisms in this Recommendation have been implemented properly. Much of this documentation could be placed in a user manual. This documentation shall consist of the following as a minimum: - Document the method for obtaining entropy input. - Document how the implementation has been designed to permit implementation validation and health testing. - Document the type of DRBG mechanism (e.g., CTR_DRBG), and the cryptographic primitives used (e.g....
- Evidence notes: [[EV_90A_p071_minimal_documentation_requirements_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.1_Minimal_Documentation_Requirements|11.1 Minimal Documentation Requirements]]
- `evidenced_by` -> [[EV_90A_p071_minimal_documentation_requirements_001]]

## Incoming edges
- [[11.1_Minimal_Documentation_Requirements|11.1 Minimal Documentation Requirements]] -> `defines`
- [[EV_90A_p071_minimal_documentation_requirements_001]] -> `references`
