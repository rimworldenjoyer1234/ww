---
id: evidence-section-5-4-ccn-drng-evaluation-tasks
title: EV_p099_5_4_ccn_drng_evaluation_tasks_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 99
page_end: 115
section_refs:
  - 5.4 CCN-DRNG EVALUATION TASKS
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
  - 5.4 CCN-DRNG EVALUATION TASKS
---

# EV_p099_5_4_ccn_drng_evaluation_tasks_001

## Evidence text
5.4 CCN-DRNG EVALUATION TASKS 284. This section defines the specific requirements for Deterministic Random Number Generators, as established by CCN, which must be successfully evaluated for the TOE generator to be recognized as a CCN-DRNG approved RNG. 285. The following list of evaluation tasks related to the CCN-DRNG requirements have been defined:

CCN-DRNG CCN-DRNG-IMPLEMENTATION EVALUATION TASK

The tester shall. verify, using I_VQ_DRNG (or I_90A), that the TOE has been successfully evaluated against the [CCN-MEMeC] methodology at level CL2 or CL3. This task ensures that the TOE is correctly implemented, corresponds to its declared design, and complies with the applicable CCN cryptographic requirements.

CCN-DRNG CCN-DRNG-ENTROPY EVALUATION TASK

The tester shall review I_VQ_DRNG (or I_90A), to verify that the TOE obtains its seed material from a valid entropy source. The tester shall also verify that the seeding and, if implemented, the reseeding procedures are sufficient to ensure that the resulting internal state contains at least 240 bits of min-entropy.

CCN-DRNG CCN-DRNG-ALGORITHMIC EVALUATION TASK

The tester shall: - If the TOE implements Hash_DRBG or HMAC_DRBG, review I_90A to verify that the implementation complies with the applicable requirements in [SP 800-90A]; if compliance is confirmed, the previous requirement is considered fulfilled. - Otherwise, review the formal model of the TOE provided in I_VQ_DRNG and (using I_IMP_DRNG) that it is aligned to the TOE implementation. In addition, verify that it is properly employed to justify the algorithmic security properties required for CCN-DRNG. In all cases, the tester shall verify that appropriate evidence supports the claimed security strength.

286. For the correct completion of the evaluation tasks, each one has been divided into a set of evaluation tests. The tester shall perform the associated mandatory tests, and also the implementation-dependent tests, if applicable, according to the TOE design

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 5.4 CCN-DRNG EVALUATION TASKS. It supports [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]].

## Relations
- Parent: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]]

## Incoming edges
- [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]] -> `evidenced_by`
- [[5.4_CCN-DRNG_EVALUATION_TASKS|5.4 CCN-DRNG EVALUATION TASKS]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
