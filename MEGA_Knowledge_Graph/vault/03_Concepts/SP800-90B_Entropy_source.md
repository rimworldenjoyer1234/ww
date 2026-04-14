---
id: sp90b-concept-entropy-source
title: Entropy source
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 8
page_end: 8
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

# Entropy source

## Definition
The combination of a noise source, health tests, and an optional conditioning component that produce random bitstrings to be used by an RBG.

## Role in Source Document
This concept is grounded in SP 800-90B and traced to Glossary.

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: [[SP800-90B_Conditioning_Component|Conditioning Component]], [[SP800-90B_Health_Tests|Health Tests]], [[SP800-90B_Noise_source|Noise source]]
- Related concepts: [[SP800-90B_Entropy_Source_Output|Entropy Source Output]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p008_entropy_source_001]]

## Evidence
- Pages 8 to 8: The combination of a noise source, health tests, and an optional conditioning component that produce random bitstrings to be used by an RBG.
- Evidence notes: [[EV_sp80090b_p008_entropy_source_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `composed_of` -> [[SP800-90B_Conditioning_Component|Conditioning Component]]
- `composed_of` -> [[SP800-90B_Health_Tests|Health Tests]]
- `composed_of` -> [[SP800-90B_Noise_source|Noise source]]
- `evidenced_by` -> [[EV_sp80090b_p008_entropy_source_001]]
- `outputs` -> [[SP800-90B_Entropy_Source_Output|Entropy Source Output]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `defines`
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[Randomness_Source|Randomness Source]] -> `maps_to`
- [[EV_sp80090b_p008_entropy_source_001]] -> `references`
- [[SP800-90B_Figure_1_Entropy_Source_Model|Figure 1. Entropy Source Model]] -> `summarizes`
- [[SP800-90B_GetEntropy|GetEntropy]] -> `uses`
