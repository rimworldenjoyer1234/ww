---
id: class-ccn-drng
title: CCN-DRNG
type: functionality_class
source_document: MEGA
source_file: mega.pdf
page_start: 97
page_end: 98
section_refs:
  - 5.2 CCN-DRNG DEFINITION
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - Deterministic Random Number Generator
tags:
  - mega
  - functionality_class
  - ccn-drng
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# CCN-DRNG

## Definition
5.2 CCN-DRNG DEFINITION 266. Deterministic Random Number Generators (DRNGs) is a type of RNG that produces pseudo-random numbers using deterministic algorithms. 267. DRNGs are cryptographic components that generate pseudo-random bit sequences through fully deterministic algorithms. Their operation is entirely defined by an initial internal state—typically derived from seed material obtained during instantiation—and by a combination of cryptographically secure state transition and output functions. 268. A DRNG is claimed to belong to the CCN-DRNG functionality class if has been successfully evaluated under the present methodology.

Figure 4. CCN-DRNG Design Scheme 269. The general structure of the CCN-DRNG is shown in Figure 4 and its operation is based on the following procedures: DRNG Instantiation 270. First, the DRNG is instantiated. The instantiation process of a DRNG begins by acquiring seed material by means of the seeding procedure. The seed material may be combined with a personalization string, to generate a seed. This seed is then used to create the initial internal state of the DRNG. In the case of a CCN- DRNG, the seed material must originate from a valid entropy source, which shall be evaluated by the present methodology. Internal State Evolution 271. Once instantiated, the state transition function, denoted as 𝜙𝜙, updates the internal state during the life cycle of the DRNG instance. 272. For the CCN-DRNG functionality class, both the reseeding procedure and the insertion of the additional input are optional. In DRNGs that do not support either feature, identical seed material will lead to identical internal random numbers, due to the deterministic nature of the generation process. Output Generation 273. Upon receiving an external request from the consuming application, the output function, denoted as 𝜓𝜓, generates internal random numbers from the current internal state in response to the request. These internal random numbers represent the cryptographic output of the DRNG, which supports a concrete security strength.

## Role in Source Document
This functionality class is grounded in MEGA and traced to 5.2 CCN-DRNG DEFINITION.

## Relations
- Parent: None recorded.
- Children: [[Figure_4_CCN-DRNG_Design_Scheme|Figure 4. CCN-DRNG Design Scheme]], [[Output_Function|Output Function]], [[State_Transition_Function|State Transition Function]], [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]], [[DRNG_Formal_Model|DRNG Formal Model]], [[Note_70_Self-Tests|Note 70 [Self-Tests]]], [[Note_71_DRG.3.4|Note 71 [DRG.3.4]]], [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]], [[Note_73_Reseeding_Evidence|Note 73 [Reseeding Evidence]]], [[Note_74_Algorithmic_Structure_Formal_Model|Note 74 [Algorithmic Structure Formal Model]]], [[Note_75_Seeding_and_Reseeding_Formal_Model|Note 75 [Seeding and Reseeding Formal Model]]], [[Note_76_Parameters|Note 76 [Parameters]]], [[Note_77_Link_to_Implementation|Note 77 [Link to Implementation]]], [[Note_78_Request_Counter|Note 78 [Request Counter]]], [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]], [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]], [[Note_81_Algorithmic_Properties.1|Note 81 [Algorithmic Properties.1]]], [[Note_82_Attacker_Assumption.2|Note 82 [Attacker Assumption.2]]], [[Note_83_Security_Strength|Note 83 [Security Strength]]], [[Note_84_Algorithmic_Properties.2|Note 84 [Algorithmic Properties.2]]], [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]], [[Note_86_One-way_function|Note 86 [One-way function]]], [[Note_87_Justification|Note 87 [Justification]]], [[Reseeding_Procedure|Reseeding Procedure]], [[Seeding_Procedure|Seeding Procedure]], [[Backward_Secrecy|Backward Secrecy]], [[Forward_Secrecy|Forward Secrecy]], [[03_Concepts/Security_Strength|Security Strength]], [[Statistical_Inconspicuousness|Statistical Inconspicuousness]], [[DRNG.01]], [[DRNG.02]], [[DRNG.03]], [[DRNG.04]], [[DRNG.05]], [[DRNG.06]], [[DRNG.07]], [[DRNG.08]], [[DRNG.09]], [[DRNG.10]], [[DRNG.11]], [[DRNG.12]], [[DRNG.13]], [[DRNG.14]], [[DRNG.15]], [[Table_31_Evaluation_Tests_defined_for_CCN-DRNG_Requirements|Table 31. Evaluation Tests defined for CCN-DRNG Requirements]], [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG-ENTROPY]], [[CCN-DRNG-IMPLEMENTATION]]
- Related concepts: [[DRBG]]
- Required by: None recorded.
- Inputs: [[I_90A]], [[I_IMP_DRNG]], [[I_VQ_DRNG]]
- Tasks: [[CCN-DRNG-ALGORITHMIC]], [[CCN-DRNG-ENTROPY]], [[CCN-DRNG-IMPLEMENTATION]]
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_p097_ccn_drng_001]]

## Evidence
- Pages 97 to 98: 5.2 CCN-DRNG DEFINITION 266. Deterministic Random Number Generators (DRNGs) is a type of RNG that produces pseudo-random numbers using deterministic algorithms. 267. DRNGs are cryptographic components that generate pseudo-random bit sequences through fully deterministic algorithms. Their operation is entirely defined by an initial internal state—typically derived from seed material obtained during instantiation—and by a combination of cryptographically secure state transition and output functions. 268. A DRNG is claimed to belong to the CCN-DRNG functionality class if has been successfully...
- Evidence notes: [[EV_p097_ccn_drng_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `evidenced_by` -> [[EV_p097_ccn_drng_001]]
- `has_figure` -> [[Figure_4_CCN-DRNG_Design_Scheme|Figure 4. CCN-DRNG Design Scheme]]
- `has_function` -> [[Output_Function|Output Function]]
- `has_function` -> [[State_Transition_Function|State Transition Function]]
- `has_input` -> [[I_90A]]
- `has_input` -> [[I_IMP_DRNG]]
- `has_input` -> [[I_VQ_DRNG]]
- `has_model` -> [[DRNG_Formal_Model|DRNG Formal Model]]
- `has_note` -> [[Note_70_Self-Tests|Note 70 [Self-Tests]]]
- `has_note` -> [[Note_71_DRG.3.4|Note 71 [DRG.3.4]]]
- `has_note` -> [[Note_72_Seeding_Evidence|Note 72 [Seeding Evidence]]]
- `has_note` -> [[Note_73_Reseeding_Evidence|Note 73 [Reseeding Evidence]]]
- `has_note` -> [[Note_74_Algorithmic_Structure_Formal_Model|Note 74 [Algorithmic Structure Formal Model]]]
- `has_note` -> [[Note_75_Seeding_and_Reseeding_Formal_Model|Note 75 [Seeding and Reseeding Formal Model]]]
- `has_note` -> [[Note_76_Parameters|Note 76 [Parameters]]]
- `has_note` -> [[Note_77_Link_to_Implementation|Note 77 [Link to Implementation]]]
- `has_note` -> [[Note_78_Request_Counter|Note 78 [Request Counter]]]
- `has_note` -> [[Note_79_Zeroize_Non-Output_Bits|Note 79 [Zeroize Non-Output Bits]]]
- `has_note` -> [[Note_80_Attacker_Assumption.1|Note 80 [Attacker Assumption.1]]]
- `has_note` -> [[Note_81_Algorithmic_Properties.1|Note 81 [Algorithmic Properties.1]]]
- `has_note` -> [[Note_82_Attacker_Assumption.2|Note 82 [Attacker Assumption.2]]]
- `has_note` -> [[Note_83_Security_Strength|Note 83 [Security Strength]]]
- `has_note` -> [[Note_84_Algorithmic_Properties.2|Note 84 [Algorithmic Properties.2]]]
- `has_note` -> [[Note_85_Attacker_Assumption.3|Note 85 [Attacker Assumption.3]]]
- `has_note` -> [[Note_86_One-way_function|Note 86 [One-way function]]]
- `has_note` -> [[Note_87_Justification|Note 87 [Justification]]]
- `has_procedure` -> [[Reseeding_Procedure|Reseeding Procedure]]
- `has_procedure` -> [[Seeding_Procedure|Seeding Procedure]]
- `has_property` -> [[Backward_Secrecy|Backward Secrecy]]
- `has_property` -> [[Forward_Secrecy|Forward Secrecy]]
- `has_property` -> [[03_Concepts/Security_Strength|Security Strength]]
- `has_property` -> [[Statistical_Inconspicuousness|Statistical Inconspicuousness]]
- `has_requirement` -> [[DRNG.01]]
- `has_requirement` -> [[DRNG.02]]
- `has_requirement` -> [[DRNG.03]]
- `has_requirement` -> [[DRNG.04]]
- `has_requirement` -> [[DRNG.05]]
- `has_requirement` -> [[DRNG.06]]
- `has_requirement` -> [[DRNG.07]]
- `has_requirement` -> [[DRNG.08]]
- `has_requirement` -> [[DRNG.09]]
- `has_requirement` -> [[DRNG.10]]
- `has_requirement` -> [[DRNG.11]]
- `has_requirement` -> [[DRNG.12]]
- `has_requirement` -> [[DRNG.13]]
- `has_requirement` -> [[DRNG.14]]
- `has_requirement` -> [[DRNG.15]]
- `has_table` -> [[Table_31_Evaluation_Tests_defined_for_CCN-DRNG_Requirements|Table 31. Evaluation Tests defined for CCN-DRNG Requirements]]
- `has_task` -> [[CCN-DRNG-ALGORITHMIC]]
- `has_task` -> [[CCN-DRNG-ENTROPY]]
- `has_task` -> [[CCN-DRNG-IMPLEMENTATION]]
- `related_to` -> [[DRBG]]

## Incoming edges
- [[CCN-HPTRNG]] -> `composed_of`
- [[MEGA]] -> `has_class`
- [[EV_p097_ccn_drng_001]] -> `references`
- [[Figure_4_CCN-DRNG_Design_Scheme|Figure 4. CCN-DRNG Design Scheme]] -> `summarizes`
- [[Table_31_Evaluation_Tests_defined_for_CCN-DRNG_Requirements|Table 31. Evaluation Tests defined for CCN-DRNG Requirements]] -> `summarizes`
- [[CCN-NPTRNG]] -> `uses_postprocessing`
