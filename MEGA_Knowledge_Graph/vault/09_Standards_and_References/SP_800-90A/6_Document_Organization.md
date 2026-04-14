---
id: sp90a-section-6-document-organization
title: 6 Document Organization
type: section
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 19
page_end: 110
section_refs:
  - 6 Document Organization
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 6 Document Organization

## Definition
6 Document Organization This Recommendation is organized as follows: ⎯ Section 7 provides a functional model for a DRBG that uses a DRBG mechanism and discusses the major components of the DRBG mechanism. ⎯ Section 8 provides concepts and general requirements for the implementation and use of a DRBG mechanism. ⎯ Section 9 specifies the functions of a DRBG mechanism that were introduced in Section 8. These functions use the DRBG algorithms specified in Section 10. ⎯ Section 10 specifies approved DRBG algorithms. Algorithms have been specified that are based on the hash functions specified in [FIPS 180], and the block cipher algorithms specified in [FIPS 197] and [SP 800-67] (AES and TDEA, respectively). ⎯ Section 11 addresses assurance issues for DRBG mechanisms, including documentation requirements, and implementation validation and health testing. This Recommendation also includes the following appendices: ⎯ Appendix A provides conversion routines. ⎯ Appendix B provides example pseudocode for each DRBG mechanism. Examples of the values computed for the DRBGs using each approved cryptographic algorithm and key size are available at http://csrc.nist.gov/groups/ST/toolkit/examples.html under the entries for SP 800-90A. ⎯ Appendix C provides a discussion on DRBG mechanism selection. ⎯ Appendix D provides references. ⎯ Appendix E provides a list of modifications to SP 800-90A since it was first published. 7 Functional Model of a DRBG Figure 1 provides a functional model of a DRBG (i.e., one type of RBG). A DRBG shall implement an approved DRBG mechanism from SP 800-90A and at least one approved randomness source (see Section 8.6.5), and may include additional optional sources, including sources for nonces, personalization strings, and additional input. The components of this model are discussed in the following subsections. DRBG constructions are also discussed in [SP 800- 90C].

Figure 1: DRBG Functional Model

7.1 Entropy Input

Entropy input is provided to a DRBG mechanism for the seed (see Section 8.6) using a randomness source. The entropy input and the seed shall be kept secret. The secrecy of this information provides the basis for the security of the DRBG. At a minimum, the randomness source shall provide input that supports the security strength requested by the DRBG mechanism. Appropriate randomness sources are discussed in Section 8.6.5. Ideally, the entropy input would have full entropy; however, the DRBG mechanisms have been specified so that input with full entropy is not required. This is accommodated by allowing the length of the entropy input to be longer than the required entropy (expressed in bits), as long as the total entropy meets the requirements of the DRBG mechanism. The entropy input can be defined to be of variable length (within specified limits), as well as fixed length. In all cases, the DRBG mechanism expects that when entropy input is requested, the returned bitstring will contain at least the requested amoun

## Role in Source Document
This section is grounded in SP 800-90A Rev. 1 and traced to 6 Document Organization.

## Relations
- Parent: [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: [[EV_90A_p019_6_document_organization_001]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p019_6_document_organization_001]]

## Evidence
- Pages 19 to 110: 6 Document Organization This Recommendation is organized as follows: ⎯ Section 7 provides a functional model for a DRBG that uses a DRBG mechanism and discusses the major components of the DRBG mechanism. ⎯ Section 8 provides concepts and general requirements for the implementation and use of a DRBG mechanism. ⎯ Section 9 specifies the functions of a DRBG mechanism that were introduced in Section 8. These functions use the DRBG algorithms specified in Section 10. ⎯ Section 10 specifies approved DRBG algorithms. Algorithms have been specified that are based on the hash functions specifie...
- Evidence notes: [[EV_90A_p019_6_document_organization_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- `evidenced_by` -> [[EV_90A_p019_6_document_organization_001]]
- `includes` -> [[EV_90A_p019_6_document_organization_001]]

## Incoming edges
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `has_section`
- [[EV_90A_p019_6_document_organization_001]] -> `references`
