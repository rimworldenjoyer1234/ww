---
id: test-ccn-hptrng-postprocessing-entropyinjection
title: CCN-HPTRNG-POSTPROCESSING/EntropyInjection
type: evaluation_test
source_document: MEGA
source_file: mega.pdf
page_start: 74
page_end: 74
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.3 POST-PROCESSING EVALUATION
  - 3.4.1.3.2 Entropy Injection
requirement_ids: []
task_ids:
  - CCN-HPTRNG-POSTPROCESSING
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - evaluation_test
status: grounded
needs_review: false
explicit_relations_verified: true
owner_class: CCN-HPTRNG
extraction_confidence: high
---

# CCN-HPTRNG-POSTPROCESSING/EntropyInjection

## Procedural description
CCN-HPTRNG-POSTPROCESSING/EntropyInjection Inputs

Verify that the TOE inputs its intermediate random numbers I_VQ_DRNG into the DRNG post-processing component via seeding (at I_90A instantiation) and via reseeding and/or additional input for I_IMP_DRNG

## Role in Source Document
This evaluation test is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.3 POST-PROCESSING EVALUATION, 3.4.1.3.2 Entropy Injection. It is associated with CCN-HPTRNG.

## Relations
- Parent: [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: [[HPTRNG.04]]
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: None recorded.
- Tests: [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]], [[CCN-HPTRNG-POSTPROCESSING]]
- Standards: None recorded.
- Evidence: [[EV_p074_ccn_hptrng_postprocessing_entropyinjection_001]]

## Evidence
- Pages 74 to 74: CCN-HPTRNG-POSTPROCESSING/EntropyInjection Inputs Verify that the TOE inputs its intermediate random numbers I_VQ_DRNG into the DRNG post-processing component via seeding (at I_90A instantiation) and via reseeding and/or additional input for I_IMP_DRNG
- Evidence notes: [[EV_p074_ccn_hptrng_postprocessing_entropyinjection_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `constrained_by` -> [[Note_49_Compression_Rate|Note 49 [Compression Rate]]]
- `constrained_by` -> [[Note_50_Reseeding_Option|Note 50 [Reseeding Option]]]
- `constrained_by` -> [[Note_51_Entropy_Injection_Justification|Note 51 [Entropy Injection Justification]]]
- `evidenced_by` -> [[EV_p074_ccn_hptrng_postprocessing_entropyinjection_001]]
- `part_of` -> [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]]
- `requires_input` -> [[I_90A]]
- `requires_input` -> [[I_IMP_DRNG]]
- `requires_input` -> [[I_VQ_DRNG]]
- `validates` -> [[HPTRNG.04]]

## Incoming edges
- [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]] -> `has_test`
- [[CCN-HPTRNG-POSTPROCESSING]] -> `has_test`
- [[EV_p074_ccn_hptrng_postprocessing_entropyinjection_001]] -> `references`
- [[Table_20_Entropy_Injection_Notes|Table 20. Entropy Injection – Notes]] -> `summarizes`
- [[HPTRNG.04]] -> `validated_by`
