---
id: evidence-component-health-tests
title: EV_p012_health_tests_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 12
page_end: 12
section_refs: []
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
  - Health Tests
---

# EV_p012_health_tests_001

## Evidence text
unlimited computational power would be able to break any DRNG. Consequently, DRNGs generate pseudo-random numbers rather than truly random numbers. 29. The computational security refers to the security against an attacker with bounded computing power. Quantified by the security strength (of cryptographic mechanisms). Therefore, the security of the DRNG relies on the computational security, quantified by its security strength. Conceptual Atomicity 30. The requests of a DRNG satisfy the condition of conceptual atomicity if the DRNG finishes every request by the application of the state transition function before any of the requested bits are used (are output or, at least, can be used by the application). 31. In the context of CPU instructions, “atomic” refers to operations that are no interruptible by other operations. Continuous Test 32. In the context of the CCN-NPTRNG functionality class, these health tests shall be executed continuously on all digitized samples obtained from the noise source (i.e., raw random numbers) while the noise source is operating. 33. Continuous tests focus on the noise source behavior and aim to detect failures as the noise source produces output. Digitizer 34. The component of the noise source responsible for transforming the raw random signal into raw random numbers. In other words, it is the part of the noise source that performs the digitization process on the raw random signal to produce the raw random numbers. 35. Note 11 [Digitization Function] provides a formal mathematical description of the digitalization process through a digitalization function. DRNG Formal Model 36. The DRNG Formal Model mathematically describes the CCN-DRNG algorithmic structure by a 9-tuple. The 9-tuple is composed of the following parameters, (𝑆𝑆, 𝑆𝑆𝑟𝑟𝑟𝑟𝑟𝑟 , 𝑅𝑅, 𝐴𝐴, 𝐼𝐼, 𝜙𝜙, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟 , 𝜙𝜙0 , 𝜓𝜓). The meaning of these parameters is described in paragraph 129 of [FCRNG]. 37. The DRNG Formal Model also provides a mathematical description of the seeding procedur

## Role in Source Document
This evidence chunk is grounded in MEGA. It supports [[Health_Tests|Health Tests]].

## Relations
- Parent: [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Health_Tests|Health Tests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Health_Tests|Health Tests]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Health_Tests|Health Tests]]

## Incoming edges
- [[Health_Tests|Health Tests]] -> `evidenced_by`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
