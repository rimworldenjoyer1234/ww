---
id: sp90a-concept-fresh-entropy
title: Fresh Entropy
type: concept
source_document: SP 800-90A Rev. 1
source_file: NIST.SP.800-90Ar1.pdf
page_start: 13
page_end: 13
section_refs:
  - 4 Terms and Definitions
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - 90A
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Fresh Entropy

## Definition
Fresh Entropy A bitstring output from an entropy source, an NRBG or a DRBG that has access to a Live Entropy Source that is being used to provide prediction resistance. Full Entropy For the purposes of this Recommendation, a source of full- entropy bitstrings serves as a practical approximation to a

## Role in Source Document
This concept is grounded in SP 800-90A Rev. 1 and traced to 4 Terms and Definitions.

## Relations
- Parent: None recorded.
- Children: None recorded.
- Related concepts: [[SP800-90B_Entropy_Source_Output|Entropy Source Output]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_90A_p013_fresh_entropy_001]]

## Evidence
- Pages 13 to 13: Fresh Entropy A bitstring output from an entropy source, an NRBG or a DRBG that has access to a Live Entropy Source that is being used to provide prediction resistance. Full Entropy For the purposes of this Recommendation, a source of full- entropy bitstrings serves as a practical approximation to a
- Evidence notes: [[EV_90A_p013_fresh_entropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_90A_p013_fresh_entropy_001]]
- `related_to` -> [[SP800-90B_Entropy_Source_Output|Entropy Source Output]]

## Incoming edges
- [[Prediction_Resistance|Prediction Resistance]] -> `depends_on`
- [[EV_90A_p013_fresh_entropy_001]] -> `references`
