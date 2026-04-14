---
id: sp90b-section-1-introduction
title: 1 Introduction
type: section
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 9
page_end: 11
section_refs:
  - 1 Introduction
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 1 Introduction

## Definition
1 Introduction

1.1 Scope

Cryptography and security applications make extensive use of random numbers and random bits. However, the generation of random bits is problematic in many practical applications of cryptography. The NIST Special Publication (SP) 800-90 series of Recommendations provides guidance on the construction and validation of Random Bit Generators (RBGs) in the form of Deterministic Random Bit Generators (DRBGs) (also known as pseudorandom number generators) or Non-deterministic Random Bit Generators (NRBGs) that can be used for cryptographic applications. This Recommendation specifies how to design and test entropy sources that can be used by these RBGs. SP 800-90A addresses the construction of approved

DRBG mechanisms, while SP 800-90C addresses the construction of RBGs from the mechanisms in SP 800-90A and the entropy sources in SP 800-90B. These Recommendations provide a basis for validation by NIST's Cryptographic Algorithm Validation Program (CAVP) and Cryptographic Module Validation Program (CMVP).

An entropy source that conforms to this Recommendation can be used by RBGs to produce a sequence of random bits. The outputs of entropy sources should contain a sufficient amount of randomness to provide security. This Recommendation describes the properties that an entropy source must have to make it suitable for use by cryptographic random bit generators, as well as the tests used to validate the quality of the entropy source.

The development of entropy sources that construct unpredictable outputs is difficult, and providing guidance for their design and validation testing is even more so. The testing approach defined in this Recommendation assumes that the developer understands the behavior of the source of randomness within the entropy source and has made a good-faith effort to produce an entropy source suitable for cryptographic applications (e.g., produces bitstrings that can provide entropy at a rate that meets (or exceeds) a specified value). It is expected that, over time, improvements to the guidance and testing will be made, based on experience in using and validating against this Recommendation.

This Recommendation is intended for use by entropy source developers (the entity that designs and builds the entropy source or a portion thereof), submitters 1 (the entity that submits the entropy source for validation testing), NVLAP-accredited laboratories that validate entropy sources and any entity with an interest in having an entropy source validated.

This Recommendation was developed in concert with American National Standard (ANS) X9.82, a multi-part standard on random number generation.

1 The submitter may or may not be a developer; if the submitter is not the developer then the submitter may need to acquire required

information from the developer before submission or during validation testing. 1.2 Organization

Section 2 gives a general discussion on min-entropy, the entropy source model and the conceptual in

## Role in Source Document
This section is grounded in SP 800-90B and traced to 1 Introduction.

## Relations
- Parent: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: [[SP800-90B_1.1_Scope|1.1 Scope]], [[SP800-90B_1.2_Organization|1.2 Organization]], [[SP800-90B_1.3_Symbols|1.3 Symbols]], [[EV_sp80090b_p009_1_introduction_001]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p009_1_introduction_001]]

## Evidence
- Pages 9 to 11: 1 Introduction 1.1 Scope Cryptography and security applications make extensive use of random numbers and random bits. However, the generation of random bits is problematic in many practical applications of cryptography. The NIST Special Publication (SP) 800-90 series of Recommendations provides guidance on the construction and validation of Random Bit Generators (RBGs) in the form of Deterministic Random Bit Generators (DRBGs) (also known as pseudorandom number generators) or Non-deterministic Random Bit Generators (NRBGs) that can be used for cryptographic applications. This Recommendation...
- Evidence notes: [[EV_sp80090b_p009_1_introduction_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- `evidenced_by` -> [[EV_sp80090b_p009_1_introduction_001]]
- `has_section` -> [[SP800-90B_1.1_Scope|1.1 Scope]]
- `has_section` -> [[SP800-90B_1.2_Organization|1.2 Organization]]
- `has_section` -> [[SP800-90B_1.3_Symbols|1.3 Symbols]]
- `includes` -> [[EV_sp80090b_p009_1_introduction_001]]

## Incoming edges
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_section`
- [[SP800-90B_1.1_Scope|1.1 Scope]] -> `part_of`
- [[SP800-90B_1.2_Organization|1.2 Organization]] -> `part_of`
- [[SP800-90B_1.3_Symbols|1.3 Symbols]] -> `part_of`
- [[EV_sp80090b_p009_1_introduction_001]] -> `references`
