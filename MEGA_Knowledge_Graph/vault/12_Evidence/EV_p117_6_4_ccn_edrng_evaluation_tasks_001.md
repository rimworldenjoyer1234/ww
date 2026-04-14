---
id: evidence-section-6-4-ccn-edrng-evaluation-tasks
title: EV_p117_6_4_ccn_edrng_evaluation_tasks_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 117
page_end: 130
section_refs:
  - 6.4 CCN-EDRNG EVALUATION TASKS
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
  - 6.4 CCN-EDRNG EVALUATION TASKS
---

# EV_p117_6_4_ccn_edrng_evaluation_tasks_001

## Evidence text
6.4 CCN-EDRNG EVALUATION TASKS 310. This section defines the specific requirements for Enhanced Deterministic Random Number Generators, as established by CCN, which must be successfully evaluated for the TOE generator to be recognized as a CCN-EDRNG approved RNG. 311. The following list of evaluation tasks related to the CCN-EDRNG requirements have been defined:

CCN-EDRNG CCN-EDRNG-IMPLEMENTATION EVALUATION TASK

The tester shall. verify, using I_VQ_DRNG (or I_90A), that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology at level CL2 or CL3. This task ensures that the TOE is correctly implemented, corresponds to its declared design, and complies with the applicable CCN cryptographic requirements.

CCN-EDRNG CCN-EDRNG-ENTROPY EVALUATION TASK

The tester shall review I_VQ_DRNG (or I_90A), to verify that the TOE obtains its seed material from a PTRNG that belongs to either CCN-PTRNG class or CCN- HPTRNG class. CCN-EDRNG CCN-EDRNG-ENTROPY EVALUATION TASK The tester shall also verify that the seeding and, if implemented, the reseeding procedures are sufficient to ensure that the resulting internal state contains at least 240 bits of min-entropy.

CCN-EDRNG CCN-EDRNG-ALGORITHMIC EVALUATION TASK

The tester shall: - Review the formal model of the TOE provided in I_VQ_DRNG and (using I_IMP_DRNG) that it is aligned to the TOE implementation. In addition, verify that it is properly employed to justify the algorithmic security properties required for CCN-EDRNG. - If the TOE implements Hash_DRBG or HMAC_DRBG, review I_90A to verify that the implementation complies with the applicable requirements in [SP 800-90A]; if compliance is confirmed, the previous requirement is considered fulfilled. - In all cases, the tester shall verify that appropriate evidence supports the claimed security strength.

312. For the correct completion of the evaluation tasks, each one has been divided into a set of evaluation tests. The tester shall perform the associated manda

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 6.4 CCN-EDRNG EVALUATION TASKS. It supports [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]].

## Relations
- Parent: [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]]

## Incoming edges
- [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]] -> `evidenced_by`
- [[6.4_CCN-EDRNG_EVALUATION_TASKS|6.4 CCN-EDRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
