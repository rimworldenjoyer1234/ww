---
id: sp90a-concept-catastrophic-error
title: Catastrophic Error
type: concept
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 74
page_end: 74
section_refs:
  - 11.4.2 Errors Encountered During Health Testing
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Catastrophic Error

## Definition
11.4.2 Errors Encountered During Health Testing

Errors detected during health testing shall be perceived as catastrophic DRBG failures. When a DRBG fails a health test or a catastrophic error is detected during normal operation, the DRBG shall enter an error state and output an error indicator. The DRBG shall not perform any instantiate, generate or reseed operations while in the error state, and pseudorandom bits shall not be output when an error state exists. When in an error state, user intervention (e.g., power cycling of the DRBG) shall be required to exit the error state, and the DRBG shall be re- instantiated before the DRBG can be used to produce pseudorandom bits. Examples of such errors include: - A test deliberately inserts an error, and the error is not detected, or - A result is returned from the instantiate, reseed or generate function that was not expected. Appendix A: (Normative) Conversion and Auxiliary Routines

A.1 Bitstring to an Integer

Bitstring_to_integer (b1, b2,…, bn): Input: 1. b1, b2,…, bn The bitstring to be converted. Output: 1. x The requested integer representation of the bitstring. Process: 1. Let (b1, b2,…, bn) be the bits of a bitstring from leftmost to rightmost (i.e., most significant to least significant). n 2. x = ∑ 2( n−i)bi . i=1

3. Return (x). In this Recommendation, the binary length of an integer x is defined as the smallest integer n satisfying x < 2n. €

A.2 Integer to a Bitstring

Integer_to_bitstring (x): Input: 1. x The non-negative integer to be converted. Output: 1. b1, b2, ..., bn The bitstring representation of the integer x. Process: 1. Let (b1, b2, ..., bn) represent the bitstring, where b1 = 0 or 1, and b1 is the most significant bit, while bn is the least significant bit. 2. For any integer n that satisfies x < 2n, the bits bi shall satisfy: n x = ∑ 2( n−i)bi . i=1

3. Return (b1, b2, ..., bn). In this Recommendation, the binary length of the integer x is defined as the smallest integer n € that satisfies x < 2n. A.3 Integer to a Byte String

Integer_to_byte_string (x): Input: 1. A non-negative integer x, and the intended length n of the byte string satisfying 28n > x. Output: 1. A byte string B of length n bytes. Process: 1. Let B1, B2,…, Bn be the bytes of B from leftmost to rightmost. 2. The bytes of B shall satisfy: n

𝑥= 2s(n-i) 𝐵i . i=1

3. Return (B).

A.4 Byte String to an Integer

Byte_string_to_integer (B): Input: 1. A byte string B of length n bytes. Output: 1. A non-negative integer x. Process: 1. Let B1, B2, …, Bn be the bytes of B from leftmost to rightmost. 2. x is defined as follows: n

𝑥= 2s(n-i) 𝐵i . i=1

3. Return (x).

A.5 Converting Random Bits into a Random Number

In some cryptographic applications, sequences of random numbers are required (a0, a1, a2,…), where: i) Each integer ai satisfies 0 ≤ ai ≤ r-1, for some positive integer r (the range of the random numbers); ii) The equation ai = s holds, with probability almost exactly 1/r, for any i ≥ 0 and for any s (0 ≤

## Role in Source Document
This concept is grounded in SP 800-90A Rev. 1 and traced to 11.4.2 Errors Encountered During Health Testing.

## Relations
- Parent: [[Error_Handling|Error Handling]]
- Children: None recorded.
- Related concepts: [[Error_State|Error State]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p074_catastrophic_error_001]]

## Evidence
- Pages 74 to 74: 11.4.2 Errors Encountered During Health Testing Errors detected during health testing shall be perceived as catastrophic DRBG failures. When a DRBG fails a health test or a catastrophic error is detected during normal operation, the DRBG shall enter an error state and output an error indicator. The DRBG shall not perform any instantiate, generate or reseed operations while in the error state, and pseudorandom bits shall not be output when an error state exists. When in an error state, user intervention (e.g., power cycling of the DRBG) shall be required to exit the error state, and the DRBG...
- Evidence notes: [[EV_90A_p074_catastrophic_error_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[11.4.2_Errors_Encountered_During_Health_Testing|11.4.2 Errors Encountered During Health Testing]]
- `evidenced_by` -> [[EV_90A_p074_catastrophic_error_001]]
- `leads_to` -> [[Error_State|Error State]]

## Incoming edges
- [[11.4.2_Errors_Encountered_During_Health_Testing|11.4.2 Errors Encountered During Health Testing]] -> `defines`
- [[Error_Handling|Error Handling]] -> `includes`
- [[EV_90A_p074_catastrophic_error_001]] -> `references`
