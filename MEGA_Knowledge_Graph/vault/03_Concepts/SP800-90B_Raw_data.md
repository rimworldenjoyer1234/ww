---
id: sp90b-concept-raw-data
title: Raw data
type: concept
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 13
page_end: 13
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

# Raw data

## Definition
Digitized output of the noise source. Physical nondeterministic random bit generator An entropy source that uses dedicated hardware or uses a physical experiment (noisy diode(s), oscillators, event sampling like radioactive decay, etc.) Run (of output sequences)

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
- Evidence: [[EV_sp80090b_p013_raw_data_001]]

## Evidence
- Pages 13 to 13: Digitized output of the noise source. Physical nondeterministic random bit generator An entropy source that uses dedicated hardware or uses a physical experiment (noisy diode(s), oscillators, event sampling like radioactive decay, etc.) Run (of output sequences)
- Evidence notes: [[EV_sp80090b_p013_raw_data_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]]
- `evidenced_by` -> [[EV_sp80090b_p013_raw_data_001]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_2.2.1_Noise_Source|2.2.1 Noise Source]] -> `defines`
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[SP800-90B_GetNoise|GetNoise]] -> `outputs`
- [[SP800-90B_Noise_source|Noise source]] -> `outputs`
- [[Raw_Random_Numbers|Raw Random Numbers]] -> `partially_equivalent_to`
- [[EV_sp80090b_p013_raw_data_001]] -> `references`
- [[SP800-90B_Conditioning_Component|Conditioning Component]] -> `uses`
