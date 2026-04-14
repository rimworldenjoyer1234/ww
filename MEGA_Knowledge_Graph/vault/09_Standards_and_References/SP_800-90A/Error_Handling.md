---
id: sp90a-procedure-error-handling
title: Error Handling
type: procedure
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 72
page_end: 72
section_refs:
  - 11.4 Error Handling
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

# Error Handling

## Definition
11.4 Error Handling

The expected errors are indicated for each DRBG mechanism function (see Sections 9.1 through 9.4) and for the derivation functions in Section 10.3. The error handling routines should indicate the type of error.

11.4.1 Errors Encountered During Normal Operation

Many errors that occur during normal operation may be caused by a consuming application’s improper DRBG request or possibly the current unavailability of entropy; these errors are indicated by “ERROR_FLAG” in the pseudocode. In these cases, the consuming application user is responsible for correcting the request within the limits of the user’s organizational security policy. For example, if a failure indicating an invalid requested security strength is returned, a security strength higher than the DRBG or the DRBG instantiation can support has been requested. The user may reduce the requested security strength if the organization’s security policy allows the information to be protected using a lower security strength, or the user shall use an appropriately instantiated DRBG. Catastrophic errors (i.e., errors indicated by the CATASTROPHIC_ERROR_FLAG in the pseudocode) detected during normal operation shall be treated in the same manner as an error detected during health testing (see Section 11.4.2).

11.4.2 Errors Encountered During Health Testing

Errors detected during health testing shall be perceived as catastrophic DRBG failures. When a DRBG fails a health test or a catastrophic error is detected during normal operation, the DRBG shall enter an error state and output an error indicator. The DRBG shall not perform any instantiate, generate or reseed operations while in the error state, and pseudorandom bits shall not be output when an error state exists. When in an error state, user intervention (e.g., power cycling of the DRBG) shall be required to exit the error state, and the DRBG shall be re- instantiated before the DRBG can be used to produce pseudorandom bits. Examples of such errors include: - A test deliberately inserts an error, and the error is not detected, or - A result is returned from the instantiate, reseed or generate function that was not expected. Appendix A: (Normative) Conversion and Auxiliary Routines

A.1 Bitstring to an Integer

Bitstring_to_integer (b1, b2,…, bn): Input: 1. b1, b2,…, bn The bitstring to be converted. Output: 1. x The requested integer representation of the bitstring. Process: 1. Let (b1, b2,…, bn) be the bits of a bitstring from leftmost to rightmost (i.e., most significant to least significant). n 2. x = ∑ 2( n−i)bi . i=1

3. Return (x). In this Recommendation, the binary length of an integer x is defined as the smallest integer n satisfying x < 2n. €

A.2 Integer to a Bitstring

Integer_to_bitstring (x): Input: 1. x The non-negative integer to be converted. Output: 1. b1, b2, ..., bn The bitstring representation of the integer x. Process: 1. Let (b1, b2, ..., bn) represent the bitstring, where b1 = 0 or 1, and b1 is the mo

## Role in Source Document
This procedure is grounded in SP 800-90A Rev. 1 and traced to 11.4 Error Handling.

## Relations
- Parent: None recorded.
- Children: [[Catastrophic_Error|Catastrophic Error]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p072_error_handling_001]]

## Evidence
- Pages 72 to 72: 11.4 Error Handling The expected errors are indicated for each DRBG mechanism function (see Sections 9.1 through 9.4) and for the derivation functions in Section 10.3. The error handling routines should indicate the type of error. 11.4.1 Errors Encountered During Normal Operation Many errors that occur during normal operation may be caused by a consuming application’s improper DRBG request or possibly the current unavailability of entropy; these errors are indicated by “ERROR_FLAG” in the pseudocode. In these cases, the consuming application user is responsible for correcting the request wi...
- Evidence notes: [[EV_90A_p072_error_handling_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.4_Error_Handling|11.4 Error Handling]]
- `evidenced_by` -> [[EV_90A_p072_error_handling_001]]
- `includes` -> [[Catastrophic_Error|Catastrophic Error]]

## Incoming edges
- [[11.4_Error_Handling|11.4 Error Handling]] -> `defines`
- [[EV_90A_p072_error_handling_001]] -> `references`
