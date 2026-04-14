---
id: note-51
title: "Note 51 [Entropy Injection Justification]"
type: note
source_document: MEGA
source_file: mega.pdf
page_start: 74
page_end: 74
section_refs:
  - 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 3.4 CCN-HPTRNG EVALUATION TASKS
  - 3.4.1 EVALUATION TESTS DEFINITION
  - 3.4.1.3 POST-PROCESSING EVALUATION
  - 3.4.1.3.2 Entropy Injection
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Entropy Injection Justification
  - Note 51
tags:
  - mega
  - note
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Note 51 [Entropy Injection Justification]

## Normative note
Note 51 [Entropy Injection Justification]

The requirements defined in [HPTRNG.04] and the associated previous notes shall be justified in the context of the seeding and reseeding procedures and/or the additional input mechanism of the DRNG component used by the TOE. Accordingly, during the evaluation of the DRNG as a CCN-DRNG in accordance with the present methodology, the vendor shall provide the necessary evidence that the DRNG complies with these requirements, and the tester shall verify such compliance within the scope of the DRNG evaluation.

- The tester shall perform the following evaluation test:

## Role in Source Document
This note is grounded in MEGA and traced to 3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS, 3.4 CCN-HPTRNG EVALUATION TASKS, 3.4.1 EVALUATION TESTS DEFINITION, 3.4.1.3 POST-PROCESSING EVALUATION, 3.4.1.3.2 Entropy Injection.

## Relations
- Parent: [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]], [[CCN-HPTRNG]], [[CCN-HPTRNG-POSTPROCESSING]], [[Table_20_Entropy_Injection_Notes|Table 20. Entropy Injection – Notes]]
- Children: None recorded.
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p074_note_51_entropy_injection_justification_001]]

## Evidence
- Pages 74 to 74: Note 51 [Entropy Injection Justification] The requirements defined in [HPTRNG.04] and the associated previous notes shall be justified in the context of the seeding and reseeding procedures and/or the additional input mechanism of the DRNG component used by the TOE. Accordingly, during the evaluation of the DRNG as a CCN-DRNG in accordance with the present methodology, the vendor shall provide the necessary evidence that the DRNG complies with these requirements, and the tester shall verify such compliance within the scope of the DRNG evaluation. - The tester shall perform the following eva...
- Evidence notes: [[EV_p074_note_51_entropy_injection_justification_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p074_note_51_entropy_injection_justification_001]]
- `part_of` -> [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]]

## Incoming edges
- [[CCN-HPTRNG-POSTPROCESSING_EntropyInjection|CCN-HPTRNG-POSTPROCESSING/EntropyInjection]] -> `constrained_by`
- [[HPTRNG.04]] -> `constrained_by`
- [[3.4.1.3.2_Entropy_Injection|3.4.1.3.2 Entropy Injection]] -> `has_note`
- [[CCN-HPTRNG]] -> `has_note`
- [[CCN-HPTRNG-POSTPROCESSING]] -> `has_note`
- [[Table_20_Entropy_Injection_Notes|Table 20. Entropy Injection – Notes]] -> `has_note`
- [[EV_p074_note_51_entropy_injection_justification_001]] -> `references`
