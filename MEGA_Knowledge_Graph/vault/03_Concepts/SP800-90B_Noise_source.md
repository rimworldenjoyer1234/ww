---
id: sp90b-concept-noise-source
title: Noise source
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 10
page_end: 10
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

# Noise source

## Definition
The component of an entropy source that contains the nondeterministic, entropy-producing activity (e.g., thermal noise or hard drive seek times).

## Role in Source Document
This concept is grounded in SP 800-90B and traced to Glossary.

## Relations
- Parent: [[SP800-90B_Glossary|Glossary]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_Raw_data|Raw data]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p010_noise_source_001]]

## Evidence
- Pages 10 to 10: The component of an entropy source that contains the nondeterministic, entropy-producing activity (e.g., thermal noise or hard drive seek times).
- Evidence notes: [[EV_sp80090b_p010_noise_source_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]]
- `evidenced_by` -> [[EV_sp80090b_p010_noise_source_001]]
- `outputs` -> [[SP800-90B_Raw_data|Raw data]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_Entropy_source|Entropy source]] -> `composed_of`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `defines`
- [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]] -> `has_component`
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[EV_sp80090b_p010_noise_source_001]] -> `references`
- [[SP800-90B_Figure_1_Entropy_Source_Model|Figure 1. Entropy Source Model]] -> `summarizes`
- [[SP800-90B_GetNoise|GetNoise]] -> `uses`
