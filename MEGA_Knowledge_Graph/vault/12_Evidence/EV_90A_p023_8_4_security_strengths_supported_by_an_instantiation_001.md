---
id: evidence-sp90a-section-8-4-security-strengths-supported-by-an-instantiation
title: EV_90A_p023_8_4_security_strengths_supported_by_an_instantiation_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 23
page_end: 24
section_refs:
  - 8.4 Security Strengths Supported by an Instantiation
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
  - 8.4 Security Strengths Supported by an Instantiation
---

# EV_90A_p023_8_4_security_strengths_supported_by_an_instantiation_001

## Evidence text
8.4 Security Strengths Supported by an Instantiation

The DRBG mechanisms specified in this Recommendation support four security strengths: 112, 128, 192 or 256 bits. The security strength for the instantiation is requested during DRBG instantiation, and the instantiate function obtains the appropriate amount of entropy for the requested security strength. Each DRBG mechanism has restrictions on the security strength it can support, based on its design (see Section 10). The actual security strength supported by a given instantiation depends on the DRBG implementation and on the amount of entropy provided to the instantiate function. Note that the security strength actually supported by a particular instantiation could be less than the maximum security strength possible for that DRBG implementation (see Table 1). For example, a DRBG that is designed to support a maximum security strength of 256 bits could, instead, be instantiated to support only a 128-bit security strength if the additional security provided by the 256-bit security strength is not required (e.g., by requesting only 128 bits of entropy during instantiation, rather than 256 bits of entropy). Table 1: Possible Instantiated Security Strengths

Maximum Designed 112 128 192 256 Security Strength Possible Instantiated 112 112, 128 112, 128, 192 112, 128, 192, Security Strengths 256

Following instantiation, a request can be made to the generate function for pseudorandom bits (see Section 9.3). The pseudorandom bits returned from a DRBG shall not be used for any application that requires a higher security strength than the DRBG is instantiated to support. The security strength provided in these returned bits is the minimum of the security strength supported by the DRBG and the length of the bit string returned, i.e.: Security_strength_of_output = min(output_length, DRBG_security_strength). A concatenation of bit strings resulting from multiple calls to a DRBG will not provide a security strength for the con

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.4 Security Strengths Supported by an Instantiation. It supports [[8.4_Security_Strengths_Supported_by_an_Instantiation|8.4 Security Strengths Supported by an Instantiation]].

## Relations
- Parent: [[8.4_Security_Strengths_Supported_by_an_Instantiation|8.4 Security Strengths Supported by an Instantiation]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[8.4_Security_Strengths_Supported_by_an_Instantiation|8.4 Security Strengths Supported by an Instantiation]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[8.4_Security_Strengths_Supported_by_an_Instantiation|8.4 Security Strengths Supported by an Instantiation]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[8.4_Security_Strengths_Supported_by_an_Instantiation|8.4 Security Strengths Supported by an Instantiation]]

## Incoming edges
- [[8.4_Security_Strengths_Supported_by_an_Instantiation|8.4 Security Strengths Supported by an Instantiation]] -> `evidenced_by`
- [[8.4_Security_Strengths_Supported_by_an_Instantiation|8.4 Security Strengths Supported by an Instantiation]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
