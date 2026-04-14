---
id: sp90b-concept-min-entropy
title: Min-entropy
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

# Min-entropy

## Definition
The min-entropy (in bits) of a random variable X is the largest value m having the property that each observation of X provides at least m bits of information (i.e., the min-entropy of X is the greatest lower bound for the information content of potential observations of X). The min-entropy of a random variable is a lower bound on its entropy. The precise formulation for minentropy is (log2 max pi) for a discrete distribution having probabilities p1, ...,pk. Min-entropy is often used as a worst-case measure of the unpredictability of a random variable. Narrowest internal width The maximum amount of information from the input that can affect the output. For example, if f(x) = SHA-1(x) || 01, and x consists of a string of 1000 binary bits, then the narrowest internal width of f(x) is 160 bits (the SHA-1 output length), and the output width of f(x) is 162 bits (the 160 bits from the SHA-1 operation, concatenated by 01).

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
- Evidence: [[EV_sp80090b_p010_min_entropy_001]]

## Evidence
- Pages 10 to 10: The min-entropy (in bits) of a random variable X is the largest value m having the property that each observation of X provides at least m bits of information (i.e., the min-entropy of X is the greatest lower bound for the information content of potential observations of X). The min-entropy of a random variable is a lower bound on its entropy. The precise formulation for minentropy is (log2 max pi) for a discrete distribution having probabilities p1, ...,pk. Min-entropy is often used as a worst-case measure of the unpredictability of a random variable. Narrowest internal width The maximum a...
- Evidence notes: [[EV_sp80090b_p010_min_entropy_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_2.1_Min-Entropy|2.1 Min-Entropy]]
- `evidenced_by` -> [[EV_sp80090b_p010_min_entropy_001]]
- `part_of` -> [[SP800-90B_Glossary|Glossary]]

## Incoming edges
- [[SP800-90B_Glossary|Glossary]] -> `has_glossary_term`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_glossary_term`
- [[EV_sp80090b_p010_min_entropy_001]] -> `references`
- [[SP800-90B_Output_Entropy|Output_Entropy]] -> `uses`
