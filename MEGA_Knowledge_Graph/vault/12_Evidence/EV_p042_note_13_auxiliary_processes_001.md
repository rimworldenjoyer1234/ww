---
id: evidence-note-13
title: EV_p042_note_13_auxiliary_processes_001
type: evidence_chunk
source_document: MEGA
source_file: mega.pdf
page_start: 42
page_end: 43
section_refs:
  - 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS
  - 2.4 CCN-PTRNG EVALUATION TASKS
  - 2.4.1 EVALUATION TESTS DEFINITION
  - 2.4.1.2 STOCHASTIC MODEL ANALYSIS
  - 2.4.1.2.2 Digital Stochastic Model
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
  - "Note 13 [Auxiliary Processes]"
---

# EV_p042_note_13_auxiliary_processes_001

## Evidence text
Note 13 [Auxiliary Processes]

The Digital Stochastic Model – and, in particular, the digitization function – may internally rely on intermediate stochastic processes, beyond the primary physical process {𝑋𝑋𝑡𝑡 }𝑡𝑡∈𝑇𝑇 , to formally structure the transformation leading to the raw random numbers {𝑅𝑅𝑖𝑖 }𝑖𝑖∈𝑁𝑁 stochastic process. These auxiliary stochastic processes, (e.g., {𝑍𝑍𝑡𝑡 }𝑡𝑡∈𝑇𝑇 , {𝑊𝑊𝑡𝑡 }𝑡𝑡∈𝑇𝑇 ) may not correspond to directly measurable quantities, but may serve to define a logical chain of transformations with clearer formalism and enabling the proper application of probability theory. Note 13 [Auxiliary Processes] In that case, the digitization process could thus be represented as a composition of functions such that: 𝑓𝑓dig = 𝑓𝑓𝑛𝑛 ∘ 𝑓𝑓𝑛𝑛−1 ∘ ⋯ ∘ 𝑓𝑓1 leading to a sequence of stochastic processes: {X𝑡𝑡 } →f1 {W𝑡𝑡 } →f2 {Z𝑡𝑡 } →⋯ → {R 𝑗𝑗 } If employed within the model, any auxiliary stochastic process shall be clearly identified, and its relevant properties shall be clearly stated.

## Role in Source Document
This evidence chunk is grounded in MEGA and traced to 2 PHYSICAL TRUE RANDOM NUMBER GENERATORS, 2.4 CCN-PTRNG EVALUATION TASKS, 2.4.1 EVALUATION TESTS DEFINITION, 2.4.1.2 STOCHASTIC MODEL ANALYSIS, 2.4.1.2.2 Digital Stochastic Model. It supports [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]].

## Relations
- Parent: [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]], [[MEGA_Source_Document|mega.pdf]]
- Children: None recorded.
- Related concepts: [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]]

## Incoming edges
- [[Note_13_Auxiliary_Processes|Note 13 [Auxiliary Processes]]] -> `evidenced_by`
- [[2.4.1.2.2_Digital_Stochastic_Model|2.4.1.2.2 Digital Stochastic Model]] -> `includes`
- [[MEGA_Source_Document|mega.pdf]] -> `includes`
