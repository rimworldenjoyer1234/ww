---
id: component-health-tests
title: Health Tests
type: component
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
  - component
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Health Tests

## Definition
unlimited computational power would be able to break any DRNG. Consequently, DRNGs generate pseudo-random numbers rather than truly random numbers. 29. The computational security refers to the security against an attacker with bounded computing power. Quantified by the security strength (of cryptographic mechanisms). Therefore, the security of the DRNG relies on the computational security, quantified by its security strength. Conceptual Atomicity 30. The requests of a DRNG satisfy the condition of conceptual atomicity if the DRNG finishes every request by the application of the state transition function before any of the requested bits are used (are output or, at least, can be used by the application). 31. In the context of CPU instructions, “atomic” refers to operations that are no interruptible by other operations. Continuous Test 32. In the context of the CCN-NPTRNG functionality class, these health tests shall be executed continuously on all digitized samples obtained from the noise source (i.e., raw random numbers) while the noise source is operating. 33. Continuous tests focus on the noise source behavior and aim to detect failures as the noise source produces output. Digitizer 34. The component of the noise source responsible for transforming the raw random signal into raw random numbers. In other words, it is the part of the noise source that performs the digitization process on the raw random signal to produce the raw random numbers. 35. Note 11 [Digitization Function] provides a formal mathematical description of the digitalization process through a digitalization function. DRNG Formal Model 36. The DRNG Formal Model mathematically describes the CCN-DRNG algorithmic structure by a 9-tuple. The 9-tuple is composed of the following parameters, (𝑆𝑆, 𝑆𝑆𝑟𝑟𝑟𝑟𝑟𝑟 , 𝑅𝑅, 𝐴𝐴, 𝐼𝐼, 𝜙𝜙, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟 , 𝜙𝜙0 , 𝜓𝜓). The meaning of these parameters is described in paragraph 129 of [FCRNG]. 37. The DRNG Formal Model also provides a mathematical description of the seeding procedure, which is defined as a 4-tuple, (𝑆𝑆𝑆𝑆, 𝑃𝑃𝑃𝑃, 𝑆𝑆, 𝜙𝜙𝑠𝑠𝑠𝑠𝑠𝑠𝑠𝑠 ) and follows the structure and interpretation presented in paragraph 143 and the subsequent paragraphs of [FCRNG]. 38. When applicable, the DRNG Formal Model likewise provides a mathematical description of the reseeding procedure, defined as a 4-tuple (𝑆𝑆𝑆𝑆, 𝑃𝑃𝑃𝑃, 𝑆𝑆, 𝜙𝜙𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟𝑟 ), which follows the structure and interpretation outlined in paragraph 147 and the subsequent paragraphs of [FCRNG].

## Role in Source Document
This component is grounded in MEGA.

## Relations
- Parent: None recorded.
- Children: [[Online_Test|Online Test]], [[Start-Up_Test|Start-Up Test]], [[Total_Failure_Test|Total Failure Test]]
- Related concepts: [[Conceptual_Atomicity|Conceptual Atomicity]], [[Continuous_Test|Continuous Test]], [[DRNG_Formal_Model|DRNG Formal Model]], [[SP800-90B_Health_Tests|Health Tests]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p012_health_tests_001]]

## Evidence
- Pages 12 to 12: unlimited computational power would be able to break any DRNG. Consequently, DRNGs generate pseudo-random numbers rather than truly random numbers. 29. The computational security refers to the security against an attacker with bounded computing power. Quantified by the security strength (of cryptographic mechanisms). Therefore, the security of the DRNG relies on the computational security, quantified by its security strength. Conceptual Atomicity 30. The requests of a DRNG satisfy the condition of conceptual atomicity if the DRNG finishes every request by the application of the state transi...
- Evidence notes: [[EV_p012_health_tests_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p012_health_tests_001]]
- `includes` -> [[Online_Test|Online Test]]
- `includes` -> [[Start-Up_Test|Start-Up Test]]
- `includes` -> [[Total_Failure_Test|Total Failure Test]]
- `maps_to` -> [[SP800-90B_Health_Tests|Health Tests]]
- `related_to` -> [[Conceptual_Atomicity|Conceptual Atomicity]]
- `related_to` -> [[Continuous_Test|Continuous Test]]
- `related_to` -> [[DRNG_Formal_Model|DRNG Formal Model]]

## Incoming edges
- [[Health_Tests_Block|Health Tests Block]] -> `alias_of`
- [[CCN-PTRNG]] -> `has_component`
- [[EV_p012_health_tests_001]] -> `references`
