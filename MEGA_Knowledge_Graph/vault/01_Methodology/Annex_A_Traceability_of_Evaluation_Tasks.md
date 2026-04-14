---
id: annex-a
title: "Annex A: Traceability of Evaluation Tasks"
type: annex
source_document: MEGA
source_file: mega.pdf
page_start: 131
page_end: 140
section_refs:
  - "7 ANNEX A: TRACEABILITY OF EVALUATION TASKS"
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - mega
  - annex
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Annex A: Traceability of Evaluation Tasks

## Definition
7 ANNEX A: TRACEABILITY OF EVALUATION TASKS 330. This annex summarizes the evaluation tasks related to each CCN functionality class. The objective is to provide the tester with the complete list of evaluation tasks to be performed in order to evaluate each type RNG.

7.1 CCN-PTRNG EVALUATION TASKS 331. The following table summarizes the evaluation tasks to be performed for TOEs belonging to the CCN-PTRNG functionality class:

Summary of CCN-PTRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-PTRNG-DESIGN/BlockDesign Notes Note 1 [Functional Design Description] Note 2 [Analog Noise Source] CCN-PTRNG- Note 3 [Digitizer] DESIGN Note 4 [Post-Processing Block] Note 5 [Health Tests Block] Note 6 [Interfaces Identification] CCN-PTRNG-DESIGN/HWDesign CCN-PTRNG-MODEL/AnalogModel Notes Note 7 [Physical Phenomenon] Note 8 [Deterministic Noise] Note 9 [Analog Stochastic Model Definition] Note 10 [Assumptions] CCN-PTRNG-MODEL/DigitalModel Notes CCN-PTRNG- Note 11 [Digitization Function] MODEL Note 12 [Digital Stochastic Model Definition] Note 13 [Auxiliary Processes] Note 14 [Avoiding Post-Processing] Note 15 [PTG.2.1] CCN-PTRNG-MODEL/ModelEntropy Notes Note 16 [Entropy Bound Formulation] Note 17 [Entropy Bound Computation] Summary of CCN-PTRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-PTRNG-MODEL/ParameterSets Notes Note 18 [Good Parameters] CCN-PTRNG-MODELVAL/Assumptions Notes Note 19 [Validation Conditions] Note 20 [Pre-silicon Design Validation] Note 21 [Analog Model Assumptions] Note 22 [PTG.2.1 Validation] CCN-PTRNG-MODELVAL/ParameterEstimation CCN-PTRNG- Notes MODELVAL Note 19 [Validation Conditions] Note 23 [Noise Component Separation] Note 24 [Estimation Methods] Note 25 [Real Parameters] CCN-PTRNG-MODELVAL/EntropyValidation Notes Note 19 [Validation Conditions] Note 26 [Prediction Estimate] CCN-PTRNG-CONDITIONING/InternalEntropy Notes Note 27 [PTG.2.2] CCN-PTRNG- Note 28 [Post-Processing Types] CONDITIONING Note 29 [Algorithmic Post-Processing] Note 30 [Cryptographic Post-Processing] CCN-PTRNG-CONDITIONING/Conformity CCN-PTRNG-HEALTH/OnlineTest Notes Note 31 [Tailored to the Stochastic Model] CCN-PTRNG- Note 32 [Performance Justification] HEALTH Note 33 [Testing Real Parameters] Note 34 [Sufficiently Soon] CCN-PTRNG-HEALTH/TotalFailure Notes Summary of CCN-PTRNG Evaluation Tasks Evaluation Task Evaluation Test Code Note 35 [Immediate Detection] Note 36 [Failure Modes] Note 37 [Implementation] CCN-PTRNG-HEALTH/StartUp Notes Note 38 [Warm-Up] Note 39 [Detection Objective] Note 40 [Known Answer Test] CCN-PTRNG-HEALTH/Alarms Notes Note 41 [Health Testing Alarms] CCN-PTRNG-BLACKBOX/AIS31 Notes Note 42 [Validation Conditions] Note 43 [AIS-31 Test Suite] CCN-PTRNG- Note 44 [Evaluation Rules] BLACKBOX CCN-PTRNG-BLACKBOX/90B Notes Note 42 [Validation Conditions] Note 45 [Block Assessment] Note 46 [Restart Assessment]

Table 56. Summary of CCN-PTRNG Evaluation Tasks 7.2 CCN-HPTRNG EVALUATION TASKS 332. The following table summarizes the evaluation tasks to be performed for TOEs belonging to the CCN-HPTRNG functionality class:

Summary of CCN-HPTRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-HPTRNG-DESIGN/CompositeDesign CCN-HPTRNG- Notes DESIGN Note 47 [Integration Evidence] CCN-PTRNG-SOURCE/PTRNG CCN-HPTRNG- Notes SOURCE Note 48 [Inner PTRNG Health] CCN-PTRNG-POSTPROCESSING/DRNG CCN-PTRNG-POSTPROCESSING /EntropyInjection CCN-HPTRNG- Notes POSTPROCESSING Note 49 [Compression Rate] Note 50 [Reseeding Option] Note 51 [Entropy Injection Justification]

Table 57. Summary of CCN-HPTRNG Evaluation Tasks 7.3 CCN-NPTRNG EVALUATION TASKS 333. The following table summarizes the evaluation tasks to be performed for TOEs belonging to the CCN-DRNG functionality class:

Summary of CCN-NPTRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-NPTRNG-DESIGN/Sources Notes Note 52 [Noise Source Conditions] CCN-NPTRNG-DESIGN/EntropyPool Notes CCN-NPTRNG- Note 53 [Entropy Counter] DESIGN Note 54 [Mixing Entropy] Note 55 [NTG.1.4] CCN-NPTRNG-DESIGN/DRNG Notes Note 56 [Fresh Entropy] CCN-DRNG-ENTROPY/HeuristicAnalysis Notes Note 57 [Unpredictability Justification] CCN-NPTRNG- Note 58 [Heuristic Estimate] ENTROPY Note 59 [Rigor Requirement] CCN-DRNG-ENTROPY/InternalEntropy Notes Note 60 [Entropy Content] CCN-DRNG-HEALTH/ContinuousTest Notes CCN-NPTRNG- Note 61 [Continuous Tests Specifications] HEALTH Note 62 [Failure Modes] Note 63 [Performance Justification - NP] Summary of CCN-NPTRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-DRNG-HEALTH/StartUp Notes Note 61 [Continuous Tests Specifications] Note 62 [Failure Modes] Note 63 [Performance Justification - NP] Note 64 [Detection Objective] Note 65 [Start-Up Test Specifications] Note 66 [Known Answer Test] CCN-DRNG-HEALTH/Alarms Notes Note 67 [Health Testing Alarms] CCN-DRNG-BLACKBOX/90B CCN-NPTRNG- Notes BLACKBOX Note 68 [Block Assessment] Note 69 [Restart Assessment]

Table 58. Summary of CCN-NPTRNG Evaluation Tasks 7.4 CCN-DRNG EVALUATION TASKS 334. The following table summarizes the evaluation tasks to be performed for TOEs belonging to the CCN-DRNG functionality class:

Summary of CCN-DRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-DRNG-IMPLEMENTATION/MEMeC CCN-DRNG- Notes IMPLEMENTATION Note 70 [Self-Tests] CCN-DRNG-ENTROPY/Source CCN-DRNG-ENTROPY/Seeding Notes Note 71 [DRG.3.4] CCN-DRNG- Note 72 [Seeding Evidence] ENTROPY CCN-DRNG-ENTROPY/Reseeding Notes Note 71 [DRG.3.4] Note 73 [Reseeding Evidence] CCN-DRNG-ALGORITHMIC/90A CCN-DRNG-ALGORITHMIC/FormalModel Notes Note 74 [Algorithmic Structure Formal Model] Note 75 [Seeding and Reseeding Formal Model] Note 76 [Parameters] Note 77 [Link to Implementation] CCN-DRNG-ALGORITHMIC/DRG.3.2 CCN-DRNG- Notes ALGORITHMIC Note 78 [Request Counter] Note 79 [Zeroize Non-Output Bits] CCN-DRNG-ALGORITHMIC/DRG.3.3 Notes Note 80 [Attacker Assumption.1] CCN-DRNG-ALGORITHMIC/DRG.3.5 Notes Note 81 [Algorithmic Properties.1] Note 82 [Attacker Assumption.2] Summary of CCN-DRNG Evaluation Tasks Evaluation Task Evaluation Test Code Note 83 [Security Strength] CCN-DRNG-ALGORITHMIC/DRG.3.6 Notes Note 81 [Algorithmic Properties.1] Note 82 [Attacker Assumption.2] Note 83 [Security Strength] CCN-DRNG-ALGORITHMIC/DRG.3.7 Notes Note 81 [Algorithmic Properties.1] Note 83 [Security Strength] Note 84 [Algorithmic Properties.2] Note 85 [Attacker Assumption.3] Note 86 [One-way function] CCN-DRNG-ALGORITHMIC/DRG.3.8 Notes Note 81 [Algorithmic Properties.1] CCN-DRNG-ALGORITHMIC/DRG.3.9 CCN-DRNG-ALGORITHMIC/DRG.3.10 Notes Note 87 [Justification] CCN-DRNG-ALGORITHMIC/SecurityStrength

Table 59. Summary of CCN-DRNG Evaluation Tasks 7.5 CCN-EDRNG EVALUATION TASKS 335. The following table summarizes the evaluation tasks to be performed for TOEs belonging to the CCN-EDRNG functionality class:

Summary of CCN-EDRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-EDRNG-IMPLEMENTATION/MEMeC CCN-EDRNG- Notes IMPLEMENTATION Note 70 [Self-Tests] CCN-EDRNG-ENTROPY/Source CCN-EDRNG-ENTROPY/Seeding Notes CCN-EDRNG- Note 72 [Seeding Evidence] ENTROPY CCN-EDRNG-ENTROPY/Reseeding Notes Note 73 [Reseeding Evidence] CCN-EDRNG-ALGORITHMIC/90A CCN-EDRNG-ALGORITHMIC/FormalModel Notes Note 74 [Algorithmic Structure Formal Model] Note 75 [Seeding and Reseeding Formal Model] Note 76 [Parameters] Note 77 [Link to Implementation] CCN-EDRNG-ALGORITHMIC/DRG.3.2 Notes CCN-EDRNG- Note 78 [Request Counter] ALGORITHMIC Note 79 [Zeroize Non-Output Bits] CCN-EDRNG-ALGORITHMIC/DRG.3.3 Notes Note 80 [Attacker Assumption.1] CCN-EDRNG-ALGORITHMIC/DRG.3.5 Notes Note 81 [Algorithmic Properties.1] Note 82 [Attacker Assumption.2] Note 83 [Security Strength] Summary of CCN-EDRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-EDRNG-ALGORITHMIC/DRG.3.6 Notes Note 81 [Algorithmic Properties.1] Note 82 [Attacker Assumption.2] Note 83 [Security Strength] CCN-EDRNG-ALGORITHMIC/DRG.3.7 Notes Note 81 [Algorithmic Properties.1] Note 83 [Security Strength] Note 84 [Algorithmic Properties.2] Note 85 [Attacker Assumption.3] Note 86 [One-way function] CCN-EDRNG-ALGORITHMIC/DRG.3.8 Notes Note 81 [Algorithmic Properties.1] CCN-EDRNG-ALGORITHMIC/DRG.3.9 CCN-EDRNG-ALGORITHMIC/DRG.4.10 Notes Note 88 [DRG.4.10] CCN-EDRNG-ALGORITHMIC/DRG.3.10 Notes Note 87 [Justification] CCN-EDRNG-ALGORITHMIC/SecurityStrength

Table 60. Summary of CCN-EDRNG Evaluation Tasks

## Role in Source Document
This annex is grounded in MEGA and traced to 7 ANNEX A: TRACEABILITY OF EVALUATION TASKS.

## Relations
- Parent: None recorded.
- Children: [[Table_56_Summary_of_CCN-PTRNG_Evaluation_Tasks|Table 56. Summary of CCN-PTRNG Evaluation Tasks]], [[Table_57_Summary_of_CCN-HPTRNG_Evaluation_Tasks|Table 57. Summary of CCN-HPTRNG Evaluation Tasks]], [[Table_58_Summary_of_CCN-NPTRNG_Evaluation_Tasks|Table 58. Summary of CCN-NPTRNG Evaluation Tasks]], [[Table_59_Summary_of_CCN-DRNG_Evaluation_Tasks|Table 59. Summary of CCN-DRNG Evaluation Tasks]], [[Table_60_Summary_of_CCN-EDRNG_Evaluation_Tasks|Table 60. Summary of CCN-EDRNG Evaluation Tasks]]
- Related concepts: [[7_ANNEX_A_TRACEABILITY_OF_EVALUATION_TASKS|7 ANNEX A: TRACEABILITY OF EVALUATION TASKS]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p131_annex_a_traceability_of_evaluation_tasks_001]]

## Evidence
- Pages 131 to 140: 7 ANNEX A: TRACEABILITY OF EVALUATION TASKS 330. This annex summarizes the evaluation tasks related to each CCN functionality class. The objective is to provide the tester with the complete list of evaluation tasks to be performed in order to evaluate each type RNG. 7.1 CCN-PTRNG EVALUATION TASKS 331. The following table summarizes the evaluation tasks to be performed for TOEs belonging to the CCN-PTRNG functionality class: Summary of CCN-PTRNG Evaluation Tasks Evaluation Task Evaluation Test Code CCN-PTRNG-DESIGN/BlockDesign Notes Note 1 [Functional Design Description] Note 2 [Analog Noise...
- Evidence notes: [[EV_p131_annex_a_traceability_of_evaluation_tasks_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p131_annex_a_traceability_of_evaluation_tasks_001]]
- `has_table` -> [[Table_56_Summary_of_CCN-PTRNG_Evaluation_Tasks|Table 56. Summary of CCN-PTRNG Evaluation Tasks]]
- `has_table` -> [[Table_57_Summary_of_CCN-HPTRNG_Evaluation_Tasks|Table 57. Summary of CCN-HPTRNG Evaluation Tasks]]
- `has_table` -> [[Table_58_Summary_of_CCN-NPTRNG_Evaluation_Tasks|Table 58. Summary of CCN-NPTRNG Evaluation Tasks]]
- `has_table` -> [[Table_59_Summary_of_CCN-DRNG_Evaluation_Tasks|Table 59. Summary of CCN-DRNG Evaluation Tasks]]
- `has_table` -> [[Table_60_Summary_of_CCN-EDRNG_Evaluation_Tasks|Table 60. Summary of CCN-EDRNG Evaluation Tasks]]
- `same_as` -> [[7_ANNEX_A_TRACEABILITY_OF_EVALUATION_TASKS|7 ANNEX A: TRACEABILITY OF EVALUATION TASKS]]
- `traces` -> [[CCN-DRNG-ALGORITHMIC]]
- `traces` -> [[CCN-DRNG-ENTROPY]]
- `traces` -> [[CCN-DRNG-IMPLEMENTATION]]
- `traces` -> [[CCN-EDRNG-ALGORITHMIC]]
- `traces` -> [[CCN-EDRNG-ENTROPY]]
- `traces` -> [[CCN-EDRNG-IMPLEMENTATION]]
- `traces` -> [[CCN-HPTRNG-DESIGN]]
- `traces` -> [[CCN-HPTRNG-POSTPROCESSING]]
- `traces` -> [[CCN-HPTRNG-SOURCE]]
- `traces` -> [[CCN-NPTRNG-BLACKBOX]]
- `traces` -> [[CCN-NPTRNG-DESIGN]]
- `traces` -> [[CCN-NPTRNG-ENTROPY]]
- `traces` -> [[CCN-NPTRNG-HEALTH]]
- `traces` -> [[CCN-PTRNG-BLACKBOX]]
- `traces` -> [[CCN-PTRNG-CONDITIONING]]
- `traces` -> [[CCN-PTRNG-DESIGN]]
- `traces` -> [[CCN-PTRNG-HEALTH]]
- `traces` -> [[CCN-PTRNG-MODEL]]
- `traces` -> [[CCN-PTRNG-MODELVAL]]

## Incoming edges
- [[EV_p131_annex_a_traceability_of_evaluation_tasks_001]] -> `references`
