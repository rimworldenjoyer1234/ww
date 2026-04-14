---
id: sp90b-concept-confidence-interval
title: Confidence interval
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 49
page_end: 49
section_refs:
  - Glossary
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Confidence interval

## Definition
An interval estimate [low, high] of a population parameter. If the population is repeatedly sampled, and confidence intervals are computed for each sample with significance level α, approximately 100(1− α) % of the intervals are expected to contain the true population parameter.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to Glossary.

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p049_confidence_interval_001]]

## Evidence
- Pages 49 to 49: An interval estimate [low, high] of a population parameter. If the population is repeatedly sampled, and confidence intervals are computed for each sample with significance level α, approximately 100(1− α) % of the intervals are expected to contain the true population parameter.
- Evidence notes: [[EV_sp80090b_p049_confidence_interval_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_sp80090b_p049_confidence_interval_001]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[EV_sp80090b_p049_confidence_interval_001]] -> `references`
