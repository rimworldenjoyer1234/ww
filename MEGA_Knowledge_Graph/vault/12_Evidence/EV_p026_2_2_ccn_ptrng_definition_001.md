---
id: evidence-section-2-2-ccn-ptrng-definition
title: EV_p026_2_2_ccn_ptrng_definition_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 26
page_end: 28
section_refs:
  - 2.2 CCN-PTRNG DEFINITION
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
  - 2.2 CCN-PTRNG DEFINITION
---

# EV_p026_2_2_ccn_ptrng_definition_001

## Evidence text
2.2 CCN-PTRNG DEFINITION 141. A Physical True Random Number Generator (PTRNG) is a type of True Random Number Generator that relies on dedicated hardware that has been designed to extract entropy from a physical random phenomenon. 142. A CCN-PTRNG is a PTRNG that has been successfully evaluated under the present methodology.

Figure 1. CCN-PTRNG Design Scheme 143. As indicated in Figure 1, four functional blocks—analog noise source, digitizer, post-processing, and Health Tests—are contained within the CCN-PTRNG boundary. Moreover, the analog noise source block and the digitizer together form a larger block identified as the noise source.

Noise Source 144. The Noise Source exploits an inherently unpredictable physical phenomenon to extract their stochastic behavior, generating a digitalized signal that exhibits randomness. 145. Examples of physical phenomena include thermal noise, shot noise, jitter, metastability, and radioactive decay. These may originate from dedicated hardware designs (e.g., using diodes, logic gates, or ring oscillators) or from physical experiments (e.g., measuring radioactive decay times). The dedicated hardware designs can use general-purpose components if the designer is able to understand, describe, and quantify the characteristics of the design that are relevant for the generation of random numbers. 146. The physical noise source consists of the combination of two well-defined blocks: the Analog Noise Source block and the digitizer. a) Analog Noise Source: This component produces raw random signals—analog waveforms that arise from a physical source of randomness (e.g., thermal noise, shot noise). These signals are continuous and not directly used for mathematical modeling. Instead, the analog stochastic model defines a set of physical random variables 𝑋𝑋𝑡𝑡 , to abstract and represent key properties of these signals. The variables 𝑋𝑋𝑡𝑡 do not correspond to the full signal but capture specific, physically grounded aspects of it that are ess

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2.2 CCN-PTRNG DEFINITION. It supports [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]].

## Relations
- Parent: [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]]

## Incoming edges
- [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]] -> `evidenced_by`
- [[2.2_CCN-PTRNG_DEFINITION|2.2 CCN-PTRNG DEFINITION]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
