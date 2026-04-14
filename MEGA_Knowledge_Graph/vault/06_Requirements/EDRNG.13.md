---
id: req-edrng-13
title: EDRNG.13
type: requirement
source_document: MEGA
source_file: mega.pdf
page_start: 128
page_end: 128
section_refs:
  - 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS
  - 6.4 CCN-EDRNG EVALUATION TASKS
  - 6.4.1 EVALUATION TESTS DEFINITION
  - 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES
  - 6.4.1.3.9 DRNG Functions
requirement_ids: []
task_ids: []
test_ids:
  - CCN-EDRNG-ALGORITHMIC/DRG.3.10
  - CCN-EDRNG-ALGORITHMIC/DRG.3.8
  - CCN-EDRNG-ALGORITHMIC/DRG.4.10
  - CCN-EDRNG-ALGORITHMIC/Security Strength
note_ids: []
aliases: []
tags:
  - mega
  - requirement
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-EDRNG
extraction_confidence: high
---

# EDRNG.13

## Normative text
- The TOE shall [EDRNG.13] implement a cryptographic and one-way state transition function, 𝜙𝜙, and a cryptographic output function, 𝜓𝜓. - The tester shall perform the following evaluation test:

CCN-DRNG-ALGORITHMIC/DRG.3.9 Inputs

Review I_VQ_DRNG and perform an implementation code review (using I_IMP_DRNG) to verify that: I_VQ_DRNG - The transition function, 𝜙𝜙, is one-way and I_IMP_DRNG cryptographic function, and - the output function, 𝜓𝜓, is cryptographic.

## Role in Source Document
This requirement is grounded in MEGA and traced to 6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS, 6.4 CCN-EDRNG EVALUATION TASKS, 6.4.1 EVALUATION TESTS DEFINITION, 6.4.1.3 ALGORITHMIC SECURITY PROPERTIES, 6.4.1.3.9 DRNG Functions. It is associated with CCN-EDRNG.

## Relations
- Parent: [[6.4.1.3.9_DRNG_Functions|6.4.1.3.9 DRNG Functions]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[6.4.1.3.9_DRNG_Functions|6.4.1.3.9 DRNG Functions]], [[CCN-EDRNG-ALGORITHMIC]], [[CCN-EDRNG]]
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]], [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]], [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]], [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]]
- Standards: None recorded.
- Evidence: [[EV_p128_edrng_13_001]]

## Evidence
- Pages 128 to 128: - The TOE shall [EDRNG.13] implement a cryptographic and one-way state transition function, 𝜙𝜙, and a cryptographic output function, 𝜓𝜓. - The tester shall perform the following evaluation test: CCN-DRNG-ALGORITHMIC/DRG.3.9 Inputs Review I_VQ_DRNG and perform an implementation code review (using I_IMP_DRNG) to verify that: I_VQ_DRNG - The transition function, 𝜙𝜙, is one-way and I_IMP_DRNG cryptographic function, and - the output function, 𝜓𝜓, is cryptographic.
- Evidence notes: [[EV_p128_edrng_13_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p128_edrng_13_001]]
- `part_of` -> [[6.4.1.3.9_DRNG_Functions|6.4.1.3.9 DRNG Functions]]
- `part_of` -> [[CCN-EDRNG-ALGORITHMIC]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]]
- `validated_by` -> [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]]

## Incoming edges
- [[6.4.1.3.9_DRNG_Functions|6.4.1.3.9 DRNG Functions]] -> `has_requirement`
- [[CCN-EDRNG]] -> `has_requirement`
- [[CCN-EDRNG-ALGORITHMIC]] -> `has_requirement`
- [[EV_p128_edrng_13_001]] -> `references`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.10|CCN-EDRNG-ALGORITHMIC/DRG.3.10]] -> `validates`
- [[CCN-EDRNG-ALGORITHMIC_DRG.3.8|CCN-EDRNG-ALGORITHMIC/DRG.3.8]] -> `validates`
- [[CCN-EDRNG-ALGORITHMIC_DRG.4.10|CCN-EDRNG-ALGORITHMIC/DRG.4.10]] -> `validates`
- [[CCN-EDRNG-ALGORITHMIC_Security_Strength|CCN-EDRNG-ALGORITHMIC/Security Strength]] -> `validates`
