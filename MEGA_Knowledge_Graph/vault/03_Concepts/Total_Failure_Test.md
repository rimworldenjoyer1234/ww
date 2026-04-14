---
id: concept-total-failure-test
title: Total Failure Test
type: concept
source_document: MEGA
source_file: mega.pdf
page_start: 24
page_end: 24
section_refs:
  - 1 INTRODUCTION
  - 1.4 GLOSSARY
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - concept
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Total Failure Test

## Definition
132. A mechanism designed to detect complete and typically permanent failures of the noise source during the operation of the PTRNG, ensuring that internal random numbers with effectively zero entropy are not produced. 133. This test must be capable of identifying specific failure modes of the noise source, based on a prior failure mode analysis. It shall detect any such condition as early as possible and prevent any affected output from being used. Typical implementations rely on either physical measurements (e.g., absence of expected jitter or voltage variations) or statistical tests that identify patterns indicative of a non-functioning entropy source. 134. Due to the abrupt entropy loss that characterizes total failures, they can usually be detected with high reliability and low false positive rates. The test must be tailored to the concrete behavior of the digitized output under such failure conditions, such as constant or highly repetitive sequences.

## Role in Source Document
This concept is grounded in MEGA and traced to 1 INTRODUCTION, 1.4 GLOSSARY.

## Relations
- Parent: [[1.4_GLOSSARY|1.4 GLOSSARY]], [[MEGA]], [[Health_Tests|Health Tests]]
- Children: None recorded.
- Related concepts: [[Failure_Mode_Analysis|Failure Mode Analysis]], [[SP800-90B_Repetition_Count_Test|Repetition Count Test]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p024_total_failure_test_001]]

## Evidence
- Pages 24 to 24: 132. A mechanism designed to detect complete and typically permanent failures of the noise source during the operation of the PTRNG, ensuring that internal random numbers with effectively zero entropy are not produced. 133. This test must be capable of identifying specific failure modes of the noise source, based on a prior failure mode analysis. It shall detect any such condition as early as possible and prevent any affected output from being used. Typical implementations rely on either physical measurements (e.g., absence of expected jitter or voltage variations) or statistical tests that...
- Evidence notes: [[EV_p024_total_failure_test_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `depends_on` -> [[Failure_Mode_Analysis|Failure Mode Analysis]]
- `evidenced_by` -> [[EV_p024_total_failure_test_001]]
- `part_of` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `related_to` -> [[SP800-90B_Repetition_Count_Test|Repetition Count Test]]

## Incoming edges
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `has_glossary_term`
- [[MEGA]] -> `has_glossary_term`
- [[Health_Tests|Health Tests]] -> `includes`
- [[EV_p024_total_failure_test_001]] -> `references`
- [[Start-Up_Test|Start-Up Test]] -> `related_to`
