---
id: mega
title: MEGA
type: methodology
source_document: MEGA
source_file: mega.pdf
page_start: 8
page_end: 10
section_refs:
  - 1.1 OBJECTIVE
  - 1.2 STRUCTURE OF THE DOCUMENT
  - 1.3 EVALUATION PROCESS
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases:
  - CCN-STIC 2110
  - Random Generators Evaluation Methodology
tags:
  - mega
  - methodology
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# MEGA

## Definition
1.1 OBJECTIVE 3. The objective of this document is to define the CCN-MEGA methodology, a common methodology for the evaluation of Random Number Generators (RNGs) integrated in technological products undergoing evaluation within the Spanish certification scheme. 4. In particular, this methodology supports the Cryptographic Mechanisms Evaluation Methodology [CCN-MEMeC], which, when random number generators are used, mandates that they belong to the functionality classes recommended by the CCN and have been successfully evaluated in accordance with the present methodology. 5. The present methodology establishes requirements and evaluation criteria aligned with both the German AIS 20/31 standards—developed by the Bundesamt für Sicherheit in der Informationstechnik (BSI)—and the random bit generation standards of the U.S. National Institute of Standards and Technology (NIST), the Special Publications [SP 800-90A], [SP 800-90B], and [SP 800-90C]. As such, the methodology adds value to ongoing efforts aimed at harmonizing global frameworks for the evaluation of random number generators.

1.2 STRUCTURE OF THE DOCUMENT 6. This methodology applies to different CCN-approved functionality classes for random number generators. A generator belongs to a given functionality class if it is successfully evaluated according to the specific set of tasks defined in this methodology for that class. 7. The supported functionality classes are: - CCN-PTRNG: Physical True Random Number Generator. RNGs that extract entropy from dedicated hardware components exploiting physical noise phenomena. - CCN-NPTRNG: Non-Physical True Random Number Generator. RNGs based on non-dedicated or system-level sources. - CCN-HPTRNG: Hybrid True Random Number Generator. RNGs that combine a CCN-PTRNG and a CCN-DRNG as the post-processing component. - CCN-DRNG: Deterministic Random Number Generator. RNGs that use deterministic cryptographic constructions seeded with sufficient entropy. - CCN-EDRNG: Deterministic RNG with enhanced assurance. Deterministic RNGs that comply with additional requirements. 8. The vendor shall declare the functionality class for the TOE. This declaration determines the applicable set of evaluation tasks within this methodology. 9. The definition of the requirements to be met by the TOE and the evaluation tasks to be performed by the tester have been made following this structure: - The requirements start with the words “The TOE shall [XRNG.YY]”, (where “XRNG” corresponds to the declared functionality class, and “YY” is a numerical tag) followed by the description of the requirement to be met by the TOE. - The evaluation tasks are defined in a table which specifies an evaluation task ID and a brief description of the tasks to be performed by the tester, which begins with the words “The tester shall” followed by a brief description and the required inputs by the tester to carry out the evaluation. The task ID is denoted using bold typography with the following format CCN-XRNG-NAME, where “NAME” is the name assigned to the task. The format of an evaluation task is as detailed below:

CCN-XRNG CCN-XRNG-NAME EVALUATION TASK

The tester shall… [Evaluation Task Definition]

10. The tests associated with each evaluation task are defined in a table divided into two columns. The first column contains the identifier (ID) of the test and a brief description of the activities to be performed by the tester. The second column specifies the inputs required to perform the test. The ID is written in bold typography following the format CCN-XRNG-NAME/TestName, where “CCN- XRNG-NAME” is the ID of the evaluation task associated with the test, and “TestName” is the specific name of the cryptographic test to be performed:

CCN-XRNG-NAME/TestName Inputs

[Evaluation Test Definition]

1.3 EVALUATION PROCESS 11. This section defines the procedure to be followed by the tester once the required evaluation inputs described have been received from the vendor. 12. In addition to the inputs required for each functionality class, the vendor shall provide the tester with the “CCN-MEGA Evidence Matrix” document ([CCN- MEGA-EV]), a document containing traceability tables for all the requirements the TOE shall meet in order to comply with each functionality class defined in this methodology. This document is not considered an input of the methodology itself. In it, the vendor shall declare the claimed functionality class for the TOE and, for each applicable requirement, provide an explicit reference to the relevant section of the evaluation input containing the supporting evidence. 13. The tester shall use this document as a reference index to navigate the evidence submitted by the vendor across the various inputs required by the methodology. 14. The sections of this methodology have been organized to group, for each functionality class, the evaluation tasks that apply to the TOE, along with the corresponding definitions and required evaluation inputs. This structure allows the tester to locate and execute the applicable tasks efficiently, according to the declared functionality class. 15. The tester shall perform the evaluation tasks defined in the section corresponding to the functionality class to which the TOE is claimed to belong. Each evaluation task is further divided into one or more specific evaluation tests. 16. Considering that each evaluation task is composed of one or several tests, the tester shall execute those categorized as mandatory (see the note below).and those categorized as Implementation-Dependent (Impl-Dep), only in case the TOE supports the associated functionality. 17. At the beginning of each section, a summary table is provided listing all the evaluation tests associated with each task, following the format detailed below. The first column indicates the evaluation task and the second column the test name, and the last column the test categorization. Note: In the absence of test categorization, all tests are to be considered as mandatory. 18. For improved traceability throughout the evaluation process, the tester shall make use of the summary tables included in "Annex A: Traceability of Evaluation Tasks”.

CCN-XRNG Evaluation Evaluation Test Test Categorization Task

Mandatory or Impl- CCN-XRNG-NAME CCN-XRNG-NAME/TestName Dep

## Role in Source Document
This methodology is grounded in MEGA and traced to 1.1 OBJECTIVE, 1.2 STRUCTURE OF THE DOCUMENT, 1.3 EVALUATION PROCESS.

## Relations
- Parent: None recorded.
- Children: [[1_INTRODUCTION|1 INTRODUCTION]], [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]], [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]], [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]], [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]], [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]], [[7_ANNEX_A_TRACEABILITY_OF_EVALUATION_TASKS|7 ANNEX A: TRACEABILITY OF EVALUATION TASKS]], [[8_REFERENCES|8 REFERENCES]]
- Related concepts: [[09_Standards_and_References/SP_800-90A|SP 800-90A]], [[AIS-20]], [[AIS-31]], [[CCN-MEGA-EV]], [[CCN-MEMeC]], [[CCN-STIC-221]], [[FCRNG]], [[JEPROC]], [[SP_800-90B|SP 800-90B]], [[SP_800-90C|SP 800-90C]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: [[09_Standards_and_References/SP_800-90A|SP 800-90A]], [[AIS-20]], [[AIS-31]], [[CCN-MEGA-EV]], [[CCN-MEMeC]], [[CCN-STIC-221]], [[FCRNG]], [[JEPROC]], [[SP_800-90B|SP 800-90B]], [[SP_800-90C|SP 800-90C]]
- Evidence: [[EV_p008_mega_001]]

## Evidence
- Pages 8 to 10: 1.1 OBJECTIVE 3. The objective of this document is to define the CCN-MEGA methodology, a common methodology for the evaluation of Random Number Generators (RNGs) integrated in technological products undergoing evaluation within the Spanish certification scheme. 4. In particular, this methodology supports the Cryptographic Mechanisms Evaluation Methodology [CCN-MEMeC], which, when random number generators are used, mandates that they belong to the functionality classes recommended by the CCN and have been successfully evaluated in accordance with the present methodology. 5. The present metho...
- Evidence notes: [[EV_p008_mega_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `aligned_with` -> [[AIS-20]]
- `aligned_with` -> [[AIS-31]]
- `aligned_with` -> [[09_Standards_and_References/SP_800-90A|SP 800-90A]]
- `aligned_with` -> [[SP_800-90B|SP 800-90B]]
- `aligned_with` -> [[SP_800-90C|SP 800-90C]]
- `described_in` -> [[MEGA_Source_Document|mega.pdf]]
- `evidenced_by` -> [[EV_p008_mega_001]]
- `has_class` -> [[CCN-DRNG]]
- `has_class` -> [[CCN-EDRNG]]
- `has_class` -> [[CCN-HPTRNG]]
- `has_class` -> [[CCN-NPTRNG]]
- `has_class` -> [[CCN-PTRNG]]
- `has_glossary_term` -> [[Time-Local_Stationary|(Time-Local) Stationary]]
- `has_glossary_term` -> [[A_bad]]
- `has_glossary_term` -> [[A_good]]
- `has_glossary_term` -> [[A_real]]
- `has_glossary_term` -> [[03_Concepts/Additional_Input|Additional Input]]
- `has_glossary_term` -> [[Analog_Noise_Source|Analog Noise Source]]
- `has_glossary_term` -> [[Backward_Secrecy|Backward Secrecy]]
- `has_glossary_term` -> [[Compression_Rate|Compression Rate]]
- `has_glossary_term` -> [[Computational_Effort|Computational Effort]]
- `has_glossary_term` -> [[Computational_Power|Computational Power]]
- `has_glossary_term` -> [[Computational_Security|Computational Security]]
- `has_glossary_term` -> [[Conceptual_Atomicity|Conceptual Atomicity]]
- `has_glossary_term` -> [[Continuous_Test|Continuous Test]]
- `has_glossary_term` -> [[DRNG_Formal_Model|DRNG Formal Model]]
- `has_glossary_term` -> [[Digitizer]]
- `has_glossary_term` -> [[Effective_Internal_State|Effective Internal State]]
- `has_glossary_term` -> [[Enhanced_Backward_Secrecy|Enhanced Backward Secrecy]]
- `has_glossary_term` -> [[Enhanced_Forward_Secrecy|Enhanced Forward Secrecy]]
- `has_glossary_term` -> [[Entropy_Counter|Entropy Counter]]
- `has_glossary_term` -> [[Entropy_Pool|Entropy Pool]]
- `has_glossary_term` -> [[Environmental_Conditions|Environmental Conditions]]
- `has_glossary_term` -> [[Forward_Secrecy|Forward Secrecy]]
- `has_glossary_term` -> [[03_Concepts/Fresh_Entropy|Fresh Entropy]]
- `has_glossary_term` -> [[Global_Deterministic_Noise_Component|Global Deterministic Noise Component]]
- `has_glossary_term` -> [[Granularity_Level|Granularity Level]]
- `has_glossary_term` -> [[Heuristic_Analysis|Heuristic Analysis]]
- `has_glossary_term` -> [[High-Entropy_Additional_Input|High-Entropy Additional Input]]
- `has_glossary_term` -> [[Ideal_RNG|Ideal RNG]]
- `has_glossary_term` -> [[Initial_Internal_State|Initial Internal State]]
- `has_glossary_term` -> [[Instantiate_a_DRNG|Instantiate a DRNG]]
- `has_glossary_term` -> [[Intermediate_Random_Number|Intermediate Random Number]]
- `has_glossary_term` -> [[Internal_Random_Number|Internal Random Number]]
- `has_glossary_term` -> [[04_Components/Internal_State|Internal State]]
- `has_glossary_term` -> [[Life_Cycle_of_a_DRNG_Instance|Life Cycle of a DRNG Instance]]
- `has_glossary_term` -> [[Min-Entropy_per_Internal_Random_Number_Bit|Min-Entropy per Internal Random Number Bit]]
- `has_glossary_term` -> [[Min-Entropy_per_Raw_Random_Number_Bit|Min-Entropy per Raw Random Number Bit]]
- `has_glossary_term` -> [[Mixing_Function|Mixing Function]]
- `has_glossary_term` -> [[Noise_Source|Noise Source]]
- `has_glossary_term` -> [[Online_Test|Online Test]]
- `has_glossary_term` -> [[Operational_Conditions|Operational Conditions]]
- `has_glossary_term` -> [[Operational_Environment|Operational Environment]]
- `has_glossary_term` -> [[Output_Function|Output Function]]
- `has_glossary_term` -> [[03_Concepts/Personalization_String|Personalization String]]
- `has_glossary_term` -> [[Pseudo-Random_Bits|Pseudo-Random Bits]]
- `has_glossary_term` -> [[Raw_Random_Numbers|Raw Random Numbers]]
- `has_glossary_term` -> [[Raw_Random_Signal|Raw Random Signal]]
- `has_glossary_term` -> [[Real_Data|Real Data]]
- `has_glossary_term` -> [[Request]]
- `has_glossary_term` -> [[Reseeding_Procedure|Reseeding Procedure]]
- `has_glossary_term` -> [[03_Concepts/Security_Strength|Security Strength]]
- `has_glossary_term` -> [[03_Concepts/Seed|Seed]]
- `has_glossary_term` -> [[Seed_Entropy|Seed Entropy]]
- `has_glossary_term` -> [[03_Concepts/Seed_Material|Seed Material]]
- `has_glossary_term` -> [[Seeding_Procedure|Seeding Procedure]]
- `has_glossary_term` -> [[03_Concepts/Seedlife|Seedlife]]
- `has_glossary_term` -> [[Self-Test_Known_Answer_Tests_Self-Test_KATs|Self-Test Known Answer Tests (Self-Test KATs)]]
- `has_glossary_term` -> [[Start-Up_Test|Start-Up Test]]
- `has_glossary_term` -> [[State_Transition_Function|State Transition Function]]
- `has_glossary_term` -> [[Statistical_Inconspicuousness|Statistical Inconspicuousness]]
- `has_glossary_term` -> [[Stochastic_Model|Stochastic Model]]
- `has_glossary_term` -> [[Total_Failure_Test|Total Failure Test]]
- `has_glossary_term` -> [[Truly_Random_Noise_Component|Truly Random Noise Component]]
- `has_glossary_term` -> [[With_Memory|With Memory]]
- `has_section` -> [[1_INTRODUCTION|1 INTRODUCTION]]
- `has_section` -> [[2_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|2 PHYSICAL TRUE RANDOM NUMBER GENERATORS]]
- `has_section` -> [[3_HYBRID_PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|3 HYBRID PHYSICAL TRUE RANDOM NUMBER GENERATORS]]
- `has_section` -> [[4_NON-PHYSICAL_TRUE_RANDOM_NUMBER_GENERATORS|4 NON-PHYSICAL TRUE RANDOM NUMBER GENERATORS]]
- `has_section` -> [[5_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|5 DETERMINISTIC RANDOM NUMBER GENERATORS]]
- `has_section` -> [[6_ENHANCED_DETERMINISTIC_RANDOM_NUMBER_GENERATORS|6 ENHANCED DETERMINISTIC RANDOM NUMBER GENERATORS]]
- `has_section` -> [[7_ANNEX_A_TRACEABILITY_OF_EVALUATION_TASKS|7 ANNEX A: TRACEABILITY OF EVALUATION TASKS]]
- `has_section` -> [[8_REFERENCES|8 REFERENCES]]
- `references` -> [[CCN-MEGA-EV]]
- `references` -> [[CCN-STIC-221]]
- `references` -> [[FCRNG]]
- `references` -> [[JEPROC]]
- `supports` -> [[CCN-MEMeC]]

## Incoming edges
- [[MEGA_Source_Document|mega.pdf]] -> `defines`
- [[EV_p008_mega_001]] -> `references`
