---
id: section-1-introduction
title: 1 INTRODUCTION
type: section
source_document: MEGA
source_file: mega.pdf
page_start: 8
page_end: 25
section_refs:
  - 1 INTRODUCTION
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# 1 INTRODUCTION

## Definition
1 INTRODUCTION 1. The generation of cryptographically secure random numbers is a foundational pillar of modern cryptography. Without reliable randomness, the security guarantees offered by cryptographic mechanisms—such as key generation, encryption or digital signatures—collapse. Many of these mechanisms are formally proven secure only under the assumption that the random inputs they rely on are truly unpredictable and random. 2. Therefore, the evaluation of random number generators (RNGs) is a critical step in certifying the overall security of technological products. Weaknesses in entropy generation can lead to catastrophic cryptographic failures, which are undetectable through standard functional testing.

1.1 OBJECTIVE 3. The objective of this document is to define the CCN-MEGA methodology, a common methodology for the evaluation of Random Number Generators (RNGs) integrated in technological products undergoing evaluation within the Spanish certification scheme. 4. In particular, this methodology supports the Cryptographic Mechanisms Evaluation Methodology [CCN-MEMeC], which, when random number generators are used, mandates that they belong to the functionality classes recommended by the CCN and have been successfully evaluated in accordance with the present methodology. 5. The present methodology establishes requirements and evaluation criteria aligned with both the German AIS 20/31 standards—developed by the Bundesamt für Sicherheit in der Informationstechnik (BSI)—and the random bit generation standards of the U.S. National Institute of Standards and Technology (NIST), the Special Publications [SP 800-90A], [SP 800-90B], and [SP 800-90C]. As such, the methodology adds value to ongoing efforts aimed at harmonizing global frameworks for the evaluation of random number generators.

1.2 STRUCTURE OF THE DOCUMENT 6. This methodology applies to different CCN-approved functionality classes for random number generators. A generator belongs to a given functionality class if it is successfully evaluated according to the specific set of tasks defined in this methodology for that class. 7. The supported functionality classes are: - CCN-PTRNG: Physical True Random Number Generator. RNGs that extract entropy from dedicated hardware components exploiting physical noise phenomena. - CCN-NPTRNG: Non-Physical True Random Number Generator. RNGs based on non-dedicated or system-level sources. - CCN-HPTRNG: Hybrid True Random Number Generator. RNGs that combine a CCN-PTRNG and a CCN-DRNG as the post-processing component. - CCN-DRNG: Deterministic Random Number Generator. RNGs that use deterministic cryptographic constructions seeded with sufficient entropy. - CCN-EDRNG: Deterministic RNG with enhanced assurance. Deterministic RNGs that comply with additional requirements. 8. The vendor shall declare the functionality class for the TOE. This declaration determines the applicable set of evaluation tasks within this methodology. 9. The definition of the requireme

## Role in Source Document
This section is grounded in MEGA and traced to 1 INTRODUCTION.

## Relations
- Parent: [[MEGA]]
- Children: [[1.1_OBJECTIVE|1.1 OBJECTIVE]], [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]], [[1.3_EVALUATION_PROCESS|1.3 EVALUATION PROCESS]], [[1.4_GLOSSARY|1.4 GLOSSARY]], [[EV_p008_1_introduction_001]]
- Related concepts: [[09_Standards_and_References/SP_800-90A|SP 800-90A]], [[CCN-MEMeC]], [[SP_800-90B|SP 800-90B]], [[SP_800-90C|SP 800-90C]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: [[09_Standards_and_References/SP_800-90A|SP 800-90A]], [[CCN-MEMeC]], [[SP_800-90B|SP 800-90B]], [[SP_800-90C|SP 800-90C]]
- Evidence: [[EV_p008_1_introduction_001]]

## Evidence
- Pages 8 to 25: 1 INTRODUCTION 1. The generation of cryptographically secure random numbers is a foundational pillar of modern cryptography. Without reliable randomness, the security guarantees offered by cryptographic mechanisms—such as key generation, encryption or digital signatures—collapse. Many of these mechanisms are formally proven secure only under the assumption that the random inputs they rely on are truly unpredictable and random. 2. Therefore, the evaluation of random number generators (RNGs) is a critical step in certifying the overall security of technological products. Weaknesses in entropy...
- Evidence notes: [[EV_p008_1_introduction_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[MEGA_Source_Document|mega.pdf]]
- `evidenced_by` -> [[EV_p008_1_introduction_001]]
- `has_section` -> [[1.1_OBJECTIVE|1.1 OBJECTIVE]]
- `has_section` -> [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]]
- `has_section` -> [[1.3_EVALUATION_PROCESS|1.3 EVALUATION PROCESS]]
- `has_section` -> [[1.4_GLOSSARY|1.4 GLOSSARY]]
- `includes` -> [[EV_p008_1_introduction_001]]
- `references` -> [[CCN-MEMeC]]
- `references` -> [[09_Standards_and_References/SP_800-90A|SP 800-90A]]
- `references` -> [[SP_800-90B|SP 800-90B]]
- `references` -> [[SP_800-90C|SP 800-90C]]

## Incoming edges
- [[MEGA]] -> `has_section`
- [[1.1_OBJECTIVE|1.1 OBJECTIVE]] -> `part_of`
- [[1.2_STRUCTURE_OF_THE_DOCUMENT|1.2 STRUCTURE OF THE DOCUMENT]] -> `part_of`
- [[1.3_EVALUATION_PROCESS|1.3 EVALUATION PROCESS]] -> `part_of`
- [[1.4_GLOSSARY|1.4 GLOSSARY]] -> `part_of`
- [[EV_p008_1_introduction_001]] -> `references`
