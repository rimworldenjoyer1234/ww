---
id: concept-intermediate-random-numbers
title: Intermediate Random Numbers
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 16
page_end: 16
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Intermediate Random Numbers

## Definition
operation, and hypothetical adversarial capabilities to conservatively estimate entropy for the collected raw random numbers. 66. While these models provide practical guidance, their accuracy depends heavily on the validity of the assumptions made and the specific operational environment. High-Entropy Additional Input 67. In the context of the CCN-EDRNG functionality class, the wording “high-entropy additional input” is used if the additional input ensures enhanced forward secrecy. This requires that the additional input has at least 240 bits of min- entropy. 68. One-time high-entropy input cannot be compensated by many low-entropy additional inputs within several requests. Ideal RNG 69. A mathematical construct that generates independent and uniformly distributed random numbers. Initial Internal State 70. The first internal state computed from a specific seed material. It corresponds to the starting state for each instantiation of the DRNG. Instantiate a DRNG 71. Instantiating a DRNG refers to initializing the DRNG. The instantiation process begins by acquiring seed material which may be combined with a personalization string to generate a seed. This seed is then used to create the initial internal state of the DRNG. 72. Each DRNG instance finalizes with an unistantiation process. Intermediate Random Number 73. In the context of the CCN-HPTRNG functionality class, intermediate random numbers are the random numbers input to the DRNG post-processing component. They coincide with the internal random numbers of the CCN-PTRNG inner PTRNG component. 74. In the context of the CCN-NPTRNG functionality class, the intermediate random numbers are the output data of the entropy pool and the input data for cryptographic post-processing. Internal Random Number 75. Internal random numbers are the final stage of the random numbers of an RNG that are ready to be output. 76. In the context of the CCN-PTRNG functionality class, internal random numbers correspond to the output of the post-processing component, if such a

## Role in Source Document
This concept is grounded in MEGA.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[High-Entropy_Additional_Input|High-Entropy Additional Input]], [[Initial_Internal_State|Initial Internal State]], [[Intermediate_Random_Number|Intermediate Random Number]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p016_intermediate_random_numbers_001]]

## Evidence
- Pages 16 to 16: operation, and hypothetical adversarial capabilities to conservatively estimate entropy for the collected raw random numbers. 66. While these models provide practical guidance, their accuracy depends heavily on the validity of the assumptions made and the specific operational environment. High-Entropy Additional Input 67. In the context of the CCN-EDRNG functionality class, the wording “high-entropy additional input” is used if the additional input ensures enhanced forward secrecy. This requires that the additional input has at least 240 bits of min- entropy. 68. One-time high-entropy input...
- Evidence notes: [[EV_p016_intermediate_random_numbers_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p016_intermediate_random_numbers_001]]
- `related_to` -> [[High-Entropy_Additional_Input|High-Entropy Additional Input]]
- `related_to` -> [[Initial_Internal_State|Initial Internal State]]
- `related_to` -> [[Intermediate_Random_Number|Intermediate Random Number]]

## Incoming edges
- [[EV_p016_intermediate_random_numbers_001]] -> `references`
- [[CCN-HPTRNG]] -> `uses`
