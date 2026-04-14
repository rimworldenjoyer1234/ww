---
id: evidence-concept-internal-random-numbers
title: EV_p011_internal_random_numbers_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 11
page_end: 11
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
  - Internal Random Numbers
---

# EV_p011_internal_random_numbers_001

## Evidence text
1.4 GLOSSARY Additional Input 19. Any data that is input into a DRNG by the state transition function (i.e., not by the seeding procedure or reseeding procedures). This data can be provided by an internal or external entropy source (PTRNG, HPTRNG or NPTRNG); they can or may not contain entropy; they may be provided by a reliable source or be under the control of an attacker. Analog Noise Source 20. In the context of the CCN-PTRNG functionality class, the component that harnesses the physical phenomenon which generates its inherent unpredictability. 21. This component shall not perform any digitization; its output is the raw random signal. Backward Secrecy 22. In the context of the DRNG functionality classes, backward secrecy ensures that knowledge about previous output values cannot be derived with practical computational effort from the knowledge of current or subsequent output values. Together with the forward secrecy property, this ensures that a DRNG remains unpredictable. 23. "Deriving knowledge” means gaining significant advantage over blind guessing. Compression Rate 24. Ratio between the average input bit length of the cryptographic post-processing algorithm and the bit length of the resulting internal random numbers per (short) time interval; ideally holds for each internal random number. This term is specific to the CCN-HPTRNG functionality class. 25. To increase the entropy per bit, the compression rate must be > 1. Computational Effort 26. Computational effort refers to the practical workload or cost (in terms of time and resources) needed to carry out an attack or derive information, often measured relative to what is feasible with current or foreseeable technology. Computational Power 27. Computational power refers to the practical ability of an entity (e.g., an attacker or a system) to perform a large number of operations or calculations within a feasible amount of time, given real-world resource constraints. Computational Security 28. Since the gener

## Role in Source Document
This evidence chunk is grounded in MEGA. It supports [[Internal_Random_Numbers|Internal Random Numbers]].

## Relations
- Parent: [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Internal_Random_Numbers|Internal Random Numbers]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Internal_Random_Numbers|Internal Random Numbers]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Internal_Random_Numbers|Internal Random Numbers]]

## Incoming edges
- [[Internal_Random_Numbers|Internal Random Numbers]] -> `evidenced_by`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
