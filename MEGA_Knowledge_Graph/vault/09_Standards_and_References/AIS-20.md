---
id: standard-ais-20
title: AIS-20
type: standard
source_document: MEGA
source_file: mega.pdf
page_start: 97
page_end: 97
section_refs: []
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - standard
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# AIS-20

## Definition
5.1 OBJECTIVE 263. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-DRNG functionality class. 264. The requirements defined in this section are based on those of the DRG.3 functionality class from AIS-20, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-DRNG successfully evaluated under this methodology can be considered DRG.3 compliant. 265. This methodology explicitly accounts for the security guarantees already established for constructions such as Hash_DRBG and HMAC_DRBG. As a result, CCN-DRNG implementations based on these mechanisms may be subject to a more streamlined evaluation process.

## Role in Source Document
This standard is grounded in MEGA.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p097_ais_20_001]]

## Evidence
- Pages 97 to 97: 5.1 OBJECTIVE 263. This section defines the security requirements, evaluation inputs, terminology, and evaluation tasks applicable to the CCN-DRNG functionality class. 264. The requirements defined in this section are based on those of the DRG.3 functionality class from AIS-20, as specified in the mathematical and technical reference [FCRNG], and have been adapted following CCN’s selection criteria and evaluation procedures. The evaluation tasks have been designed so that any CCN-DRNG successfully evaluated under this methodology can be considered DRG.3 compliant. 265. This methodology expl...
- Evidence notes: [[EV_p097_ais_20_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p097_ais_20_001]]

## Incoming edges
- [[MEGA]] -> `aligned_with`
- [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]] -> `references`
- [[5.1_OBJECTIVE|5.1 OBJECTIVE]] -> `references`
- [[5.3_INPUTS|5.3 INPUTS]] -> `references`
- [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]] -> `references`
- [[6.1_OBJECTIVE|6.1 OBJECTIVE]] -> `references`
- [[EV_p097_ais_20_001]] -> `references`
