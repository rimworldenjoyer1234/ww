---
id: evidence-sp90a-boundary-distributed-drbg-mechanism-sub-boundary
title: EV_90A_p001_distributed_drbg_mechanism_sub_boundary_001
type: evidence_chunk
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 1
page_end: 1
section_refs:
  - 8.5 DRBG Mechanism Boundaries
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
  - Distributed DRBG Mechanism Sub-Boundary
---

# EV_90A_p001_distributed_drbg_mechanism_sub_boundary_001

## Evidence text
8.5 DRBG Mechanism Boundaries

As a convenience, this Recommendation uses the notion of a “DRBG mechanism boundary” to explain the operations of a DRBG mechanism and its interaction with and relation to other processes; a DRBG mechanism boundary contains all DRBG mechanism functions and internal states required for a DRBG. Data enters a DRBG mechanism boundary via the DRBG’s public interfaces, which are made available to consuming applications. The DRBG mechanism boundary should not be confused with a cryptographic module boundary, as specified in [FIPS 140]; the relationship between a cryptographic module boundary and a DRBG boundary is mentioned below, but is more fully discussed in [SP 800-90C]. Within a DRBG mechanism boundary, 1. The DRBG internal state and the operation of the DRBG mechanism functions shall only be affected according to the DRBG mechanism specification. 2. The DRBG internal state shall exist solely within the DRBG mechanism boundary. The internal state shall not be accessible by non-DRBG functions or other instantiations of that DRBG or other DRBGs. 3. Information about secret parts of the DRBG internal state and intermediate values in computations involving these secret parts shall not affect any information that leaves the DRBG mechanism boundary, except as specified for the DRBG pseudorandom bit outputs. Each DRBG mechanism includes one or more cryptographic primitives (i.e., a hash function or block cipher algorithm). Other applications may use the same cryptographic primitive, but the DRBG’s internal state and the DRBG mechanism functions shall not be affected by these other applications. For example, a DRBG mechanism may use the same hash-function code as a digital-signature application. A DRBG mechanism’s functions may be contained within a single device, or may be distributed across multiple devices (see Figures 3 and 4). Figure 3 depicts a DRBG for which all functions are contained within the same device. As further discussed in [SP 8

## Role in Source Document
This evidence chunk is grounded in SP 800-90A Rev. 1 and traced to 8.5 DRBG Mechanism Boundaries. It supports [[Distributed_DRBG_Mechanism_Sub-Boundary|Distributed DRBG Mechanism Sub-Boundary]].

## Relations
- Parent: [[8.5_DRBG_Mechanism_Boundaries|8.5 DRBG Mechanism Boundaries]], [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]]
- Children: None recorded.
- Related concepts: [[Distributed_DRBG_Mechanism_Sub-Boundary|Distributed DRBG Mechanism Sub-Boundary]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Distributed_DRBG_Mechanism_Sub-Boundary|Distributed DRBG Mechanism Sub-Boundary]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Distributed_DRBG_Mechanism_Sub-Boundary|Distributed DRBG Mechanism Sub-Boundary]]

## Incoming edges
- [[Distributed_DRBG_Mechanism_Sub-Boundary|Distributed DRBG Mechanism Sub-Boundary]] -> `evidenced_by`
- [[8.5_DRBG_Mechanism_Boundaries|8.5 DRBG Mechanism Boundaries]] -> `includes`
- [[09_Standards_and_References/SP_800-90A/SP_800-90A|SP 800-90A]] -> `includes`
