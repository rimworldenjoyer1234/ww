---
id: sp90b-section-glossary
title: Glossary
type: section
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 69
page_end: 74
section_refs:
  - Glossary
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - section
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
---

# Glossary

## Definition
Glossary

Alphabet A finite set of two or more symbols. Alphabet size The number of distinct symbols that the noise source produces.

Algorithm A clearly specified mathematical process for computation; a set of rules that, if followed, will give a prescribed result. Approved FIPS-approved or NIST-Recommended. A fixed-length data structure that stores a collection of elements,

Array where each element is identified by its integer index. An evaluation of the amount of entropy provided by a (digitized) Assessment (of entropy) noise source and/or the entropy source that employs it.

A value that is chosen from an alphabet space is said to be biased Biased if one value is more likely to be chosen than another value. (Contrast with unbiased.)

Binary data (from a Digitized output from a noise source that consists of a single bit; noise source) that is, each sampled output value is represented as either 0 or 1.

An ordered sequence of 0’s and 1’s. The leftmost bit is the most Bitstring significant bit.

Collision An instance of duplicate sample values occurring in a dataset.

A method of processing the raw data to reduce bias and/or ensure Conditioning (of noise that the entropy rate of the conditioned output is no less than some source output) specified amount.

An interval estimate [low, high] of a population parameter. If the population is repeatedly sampled, and confidence intervals are Confidence interval computed for each sample with significance level α, approximately 100(1− α) % of the intervals are expected to contain the true population parameter.

A type of health test performed within an entropy source on the output of its noise source in order to gain some level of assurance Continuous test that the noise source is working correctly, prior to producing each output from the entropy source.

Consuming application An application that uses the output from an approved random bit (for an RBG) generator.

Dataset A sequence of sample values. (See Sample.) An RBG that includes a DRBG mechanism and (at least initially) has access to a source of entropy input. The DRBG produces a Deterministic Random sequence of bits from a secret initial value called a seed, along Bit Generator (DRBG) with other possible inputs. A DRBG is often called a Pseudorandom Number (or Bit) Generator.

The party that develops the entire entropy source or the noise Developer source.

A dynamic-length data structure that stores a collection of Dictionary elements or values, where a unique label identifies each element. The label can be any data type.

Digitization The process of generating bits from the noise source.

The portion of an RBG that includes the functions necessary to instantiate and uninstantiate the RBG, generate pseudorandom DRBG mechanism bits, (optionally) reseed the RBG and test the health of the DRBG mechanism. Approved DRBG mechanisms are specified in SP 800-90A.

A measure of the disorder, randomness or variability in a closed Entropy system. Min-entropy

## Role in Source Document
This section is grounded in SP 800-90B and traced to Glossary.

## Relations
- Parent: [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: [[EV_sp80090b_p001_consuming_application_for_an_rbg_001]], [[EV_sp80090b_p001_deterministic_random_bit_generator_drbg_001]], [[EV_sp80090b_p001_non_deterministic_random_bit_generator_nrbg_001]], [[EV_sp80090b_p008_entropy_001]], [[EV_sp80090b_p008_entropy_source_001]], [[EV_sp80090b_p008_list_001]], [[EV_sp80090b_p009_algorithm_001]], [[EV_sp80090b_p009_approved_001]], [[EV_sp80090b_p009_bitstring_001]], [[EV_sp80090b_p009_developer_001]], [[EV_sp80090b_p009_drbg_mechanism_001]], [[EV_sp80090b_p009_pseudorandom_001]], [[EV_sp80090b_p009_sequence_001]], [[EV_sp80090b_p009_should_001]], [[EV_sp80090b_p009_submitter_001]], [[EV_sp80090b_p010_alphabet_001]], [[EV_sp80090b_p010_dataset_001]], [[EV_sp80090b_p010_estimate_001]], [[EV_sp80090b_p010_independent_001]], [[EV_sp80090b_p010_min_entropy_001]], [[EV_sp80090b_p010_noise_source_001]], [[EV_sp80090b_p010_symbol_001]], [[EV_sp80090b_p011_type_i_error_001]], [[EV_sp80090b_p012_probability_distribution_001]], [[EV_sp80090b_p013_digitization_001]], [[EV_sp80090b_p013_health_testing_001]], [[EV_sp80090b_p013_raw_data_001]], [[EV_sp80090b_p014_continuous_test_001]], [[EV_sp80090b_p014_entropy_rate_001]], [[EV_sp80090b_p014_on_demand_test_001]], [[EV_sp80090b_p017_biased_001]], [[EV_sp80090b_p019_shall_001]], [[EV_sp80090b_p020_alphabet_size_001]], [[EV_sp80090b_p026_security_boundary_001]], [[EV_sp80090b_p027_output_space_001]], [[EV_sp80090b_p027_stochastic_model_001]], [[EV_sp80090b_p027_unbiased_001]], [[EV_sp80090b_p030_false_positive_001]], [[EV_sp80090b_p037_independent_and_identically_distributed_iid_001]], [[EV_sp80090b_p041_collision_001]], [[EV_sp80090b_p048_estimator_001]], [[EV_sp80090b_p049_confidence_interval_001]], [[EV_sp80090b_p053_dictionary_001]], [[EV_sp80090b_p057_predictor_001]], [[EV_sp80090b_p069_glossary_001]], [[EV_sp80090b_p071_for_a_predictor_the_length_of_the_longest_run_of_correct_predictions_001]], [[EV_sp80090b_p072_p_value_001]], [[EV_sp80090b_p072_probability_model_001]], [[EV_sp80090b_p073_a_sequence_of_identical_values_001]], [[EV_sp80090b_p073_start_up_testing_001]], [[EV_sp80090b_p074_testing_laboratory_001]], [[EV_sp80090b_p076_random_bit_generator_rbg_001]]
- Related concepts: None recorded.
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: [[EV_sp80090b_p069_glossary_001]]

## Evidence
- Pages 69 to 74: Glossary Alphabet A finite set of two or more symbols. Alphabet size The number of distinct symbols that the noise source produces. Algorithm A clearly specified mathematical process for computation; a set of rules that, if followed, will give a prescribed result. Approved FIPS-approved or NIST-Recommended. A fixed-length data structure that stores a collection of elements, Array where each element is identified by its integer index. An evaluation of the amount of entropy provided by a (digitized) Assessment (of entropy) noise source and/or the entropy source that employs it. A value that i...
- Evidence notes: [[EV_sp80090b_p069_glossary_001]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `described_in` -> [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- `evidenced_by` -> [[EV_sp80090b_p069_glossary_001]]
- `has_glossary_term` -> [[SP800-90B_A_sequence_of_identical_values.|A sequence of identical values.]]
- `has_glossary_term` -> [[SP800-90B_Algorithm|Algorithm]]
- `has_glossary_term` -> [[SP800-90B_Alphabet|Alphabet]]
- `has_glossary_term` -> [[SP800-90B_Alphabet_size|Alphabet size]]
- `has_glossary_term` -> [[SP800-90B_Approved|Approved]]
- `has_glossary_term` -> [[SP800-90B_Biased|Biased]]
- `has_glossary_term` -> [[SP800-90B_Bitstring|Bitstring]]
- `has_glossary_term` -> [[SP800-90B_Collision|Collision]]
- `has_glossary_term` -> [[SP800-90B_Confidence_interval|Confidence interval]]
- `has_glossary_term` -> [[SP800-90B_Consuming_application_for_an_RBG|Consuming application (for an RBG)]]
- `has_glossary_term` -> [[SP800-90B_Continuous_test|Continuous test]]
- `has_glossary_term` -> [[SP800-90B_DRBG_mechanism|DRBG mechanism]]
- `has_glossary_term` -> [[SP800-90B_Dataset|Dataset]]
- `has_glossary_term` -> [[SP800-90B_Deterministic_Random_Bit_Generator_DRBG|Deterministic Random Bit Generator (DRBG)]]
- `has_glossary_term` -> [[SP800-90B_Developer|Developer]]
- `has_glossary_term` -> [[SP800-90B_Dictionary|Dictionary]]
- `has_glossary_term` -> [[SP800-90B_Digitization|Digitization]]
- `has_glossary_term` -> [[SP800-90B_Entropy|Entropy]]
- `has_glossary_term` -> [[SP800-90B_Entropy_rate|Entropy rate]]
- `has_glossary_term` -> [[SP800-90B_Entropy_source|Entropy source]]
- `has_glossary_term` -> [[SP800-90B_Estimate|Estimate]]
- `has_glossary_term` -> [[SP800-90B_Estimator|Estimator]]
- `has_glossary_term` -> [[SP800-90B_False_positive|False positive]]
- `has_glossary_term` -> [[SP800-90B_For_a_predictor_the_length_of_the_longest_run_of_correct_predictions|For a predictor, the length of the longest run of correct predictions]]
- `has_glossary_term` -> [[SP800-90B_Health_testing|Health testing]]
- `has_glossary_term` -> [[SP800-90B_Independent|Independent]]
- `has_glossary_term` -> [[SP800-90B_Independent_and_Identically_Distributed_IID|Independent and Identically Distributed (IID)]]
- `has_glossary_term` -> [[SP800-90B_List|List]]
- `has_glossary_term` -> [[SP800-90B_Min-entropy|Min-entropy]]
- `has_glossary_term` -> [[SP800-90B_Noise_source|Noise source]]
- `has_glossary_term` -> [[SP800-90B_Non-deterministic_Random_Bit_Generator_NRBG|Non-deterministic Random Bit Generator (NRBG)]]
- `has_glossary_term` -> [[SP800-90B_On-demand_test|On-demand test]]
- `has_glossary_term` -> [[SP800-90B_Output_space|Output space]]
- `has_glossary_term` -> [[SP800-90B_P-value|P-value]]
- `has_glossary_term` -> [[SP800-90B_Predictor|Predictor]]
- `has_glossary_term` -> [[SP800-90B_Probability_distribution|Probability distribution]]
- `has_glossary_term` -> [[SP800-90B_Probability_model|Probability model]]
- `has_glossary_term` -> [[SP800-90B_Pseudorandom|Pseudorandom]]
- `has_glossary_term` -> [[SP800-90B_Random_Bit_Generator_RBG|Random Bit Generator (RBG)]]
- `has_glossary_term` -> [[SP800-90B_Raw_data|Raw data]]
- `has_glossary_term` -> [[SP800-90B_Security_boundary|Security boundary]]
- `has_glossary_term` -> [[SP800-90B_Sequence|Sequence]]
- `has_glossary_term` -> [[SP800-90B_Shall|Shall]]
- `has_glossary_term` -> [[SP800-90B_Should|Should]]
- `has_glossary_term` -> [[SP800-90B_Start-up_testing|Start-up testing]]
- `has_glossary_term` -> [[SP800-90B_Stochastic_model|Stochastic model]]
- `has_glossary_term` -> [[SP800-90B_Submitter|Submitter]]
- `has_glossary_term` -> [[SP800-90B_Symbol|Symbol]]
- `has_glossary_term` -> [[SP800-90B_Testing_laboratory|Testing laboratory]]
- `has_glossary_term` -> [[SP800-90B_Type_I_error|Type I error]]
- `has_glossary_term` -> [[SP800-90B_Unbiased|Unbiased]]
- `includes` -> [[EV_sp80090b_p001_consuming_application_for_an_rbg_001]]
- `includes` -> [[EV_sp80090b_p001_deterministic_random_bit_generator_drbg_001]]
- `includes` -> [[EV_sp80090b_p001_non_deterministic_random_bit_generator_nrbg_001]]
- `includes` -> [[EV_sp80090b_p008_entropy_001]]
- `includes` -> [[EV_sp80090b_p008_entropy_source_001]]
- `includes` -> [[EV_sp80090b_p008_list_001]]
- `includes` -> [[EV_sp80090b_p009_algorithm_001]]
- `includes` -> [[EV_sp80090b_p009_approved_001]]
- `includes` -> [[EV_sp80090b_p009_bitstring_001]]
- `includes` -> [[EV_sp80090b_p009_developer_001]]
- `includes` -> [[EV_sp80090b_p009_drbg_mechanism_001]]
- `includes` -> [[EV_sp80090b_p009_pseudorandom_001]]
- `includes` -> [[EV_sp80090b_p009_sequence_001]]
- `includes` -> [[EV_sp80090b_p009_should_001]]
- `includes` -> [[EV_sp80090b_p009_submitter_001]]
- `includes` -> [[EV_sp80090b_p010_alphabet_001]]
- `includes` -> [[EV_sp80090b_p010_dataset_001]]
- `includes` -> [[EV_sp80090b_p010_estimate_001]]
- `includes` -> [[EV_sp80090b_p010_independent_001]]
- `includes` -> [[EV_sp80090b_p010_min_entropy_001]]
- `includes` -> [[EV_sp80090b_p010_noise_source_001]]
- `includes` -> [[EV_sp80090b_p010_symbol_001]]
- `includes` -> [[EV_sp80090b_p011_type_i_error_001]]
- `includes` -> [[EV_sp80090b_p012_probability_distribution_001]]
- `includes` -> [[EV_sp80090b_p013_digitization_001]]
- `includes` -> [[EV_sp80090b_p013_health_testing_001]]
- `includes` -> [[EV_sp80090b_p013_raw_data_001]]
- `includes` -> [[EV_sp80090b_p014_continuous_test_001]]
- `includes` -> [[EV_sp80090b_p014_entropy_rate_001]]
- `includes` -> [[EV_sp80090b_p014_on_demand_test_001]]
- `includes` -> [[EV_sp80090b_p017_biased_001]]
- `includes` -> [[EV_sp80090b_p019_shall_001]]
- `includes` -> [[EV_sp80090b_p020_alphabet_size_001]]
- `includes` -> [[EV_sp80090b_p026_security_boundary_001]]
- `includes` -> [[EV_sp80090b_p027_output_space_001]]
- `includes` -> [[EV_sp80090b_p027_stochastic_model_001]]
- `includes` -> [[EV_sp80090b_p027_unbiased_001]]
- `includes` -> [[EV_sp80090b_p030_false_positive_001]]
- `includes` -> [[EV_sp80090b_p037_independent_and_identically_distributed_iid_001]]
- `includes` -> [[EV_sp80090b_p041_collision_001]]
- `includes` -> [[EV_sp80090b_p048_estimator_001]]
- `includes` -> [[EV_sp80090b_p049_confidence_interval_001]]
- `includes` -> [[EV_sp80090b_p053_dictionary_001]]
- `includes` -> [[EV_sp80090b_p057_predictor_001]]
- `includes` -> [[EV_sp80090b_p069_glossary_001]]
- `includes` -> [[EV_sp80090b_p071_for_a_predictor_the_length_of_the_longest_run_of_correct_predictions_001]]
- `includes` -> [[EV_sp80090b_p072_p_value_001]]
- `includes` -> [[EV_sp80090b_p072_probability_model_001]]
- `includes` -> [[EV_sp80090b_p073_a_sequence_of_identical_values_001]]
- `includes` -> [[EV_sp80090b_p073_start_up_testing_001]]
- `includes` -> [[EV_sp80090b_p074_testing_laboratory_001]]
- `includes` -> [[EV_sp80090b_p076_random_bit_generator_rbg_001]]

## Incoming edges
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `has_section`
- [[SP800-90B_A_sequence_of_identical_values.|A sequence of identical values.]] -> `part_of`
- [[SP800-90B_Algorithm|Algorithm]] -> `part_of`
- [[SP800-90B_Alphabet|Alphabet]] -> `part_of`
- [[SP800-90B_Alphabet_size|Alphabet size]] -> `part_of`
- [[SP800-90B_Approved|Approved]] -> `part_of`
- [[SP800-90B_Biased|Biased]] -> `part_of`
- [[SP800-90B_Bitstring|Bitstring]] -> `part_of`
- [[SP800-90B_Collision|Collision]] -> `part_of`
- [[SP800-90B_Confidence_interval|Confidence interval]] -> `part_of`
- [[SP800-90B_Consuming_application_for_an_RBG|Consuming application (for an RBG)]] -> `part_of`
- [[SP800-90B_Continuous_test|Continuous test]] -> `part_of`
- [[SP800-90B_DRBG_mechanism|DRBG mechanism]] -> `part_of`
- [[SP800-90B_Dataset|Dataset]] -> `part_of`
- [[SP800-90B_Deterministic_Random_Bit_Generator_DRBG|Deterministic Random Bit Generator (DRBG)]] -> `part_of`
- [[SP800-90B_Developer|Developer]] -> `part_of`
- [[SP800-90B_Dictionary|Dictionary]] -> `part_of`
- [[SP800-90B_Digitization|Digitization]] -> `part_of`
- [[SP800-90B_Entropy|Entropy]] -> `part_of`
- [[SP800-90B_Entropy_rate|Entropy rate]] -> `part_of`
- [[SP800-90B_Entropy_source|Entropy source]] -> `part_of`
- [[SP800-90B_Estimate|Estimate]] -> `part_of`
- [[SP800-90B_Estimator|Estimator]] -> `part_of`
- [[SP800-90B_False_positive|False positive]] -> `part_of`
- [[SP800-90B_For_a_predictor_the_length_of_the_longest_run_of_correct_predictions|For a predictor, the length of the longest run of correct predictions]] -> `part_of`
- [[SP800-90B_Health_testing|Health testing]] -> `part_of`
- [[SP800-90B_Independent|Independent]] -> `part_of`
- [[SP800-90B_Independent_and_Identically_Distributed_IID|Independent and Identically Distributed (IID)]] -> `part_of`
- [[SP800-90B_List|List]] -> `part_of`
- [[SP800-90B_Min-entropy|Min-entropy]] -> `part_of`
- [[SP800-90B_Noise_source|Noise source]] -> `part_of`
- [[SP800-90B_Non-deterministic_Random_Bit_Generator_NRBG|Non-deterministic Random Bit Generator (NRBG)]] -> `part_of`
- [[SP800-90B_On-demand_test|On-demand test]] -> `part_of`
- [[SP800-90B_Output_space|Output space]] -> `part_of`
- [[SP800-90B_P-value|P-value]] -> `part_of`
- [[SP800-90B_Predictor|Predictor]] -> `part_of`
- [[SP800-90B_Probability_distribution|Probability distribution]] -> `part_of`
- [[SP800-90B_Probability_model|Probability model]] -> `part_of`
- [[SP800-90B_Pseudorandom|Pseudorandom]] -> `part_of`
- [[SP800-90B_Random_Bit_Generator_RBG|Random Bit Generator (RBG)]] -> `part_of`
- [[SP800-90B_Raw_data|Raw data]] -> `part_of`
- [[SP800-90B_Security_boundary|Security boundary]] -> `part_of`
- [[SP800-90B_Sequence|Sequence]] -> `part_of`
- [[SP800-90B_Shall|Shall]] -> `part_of`
- [[SP800-90B_Should|Should]] -> `part_of`
- [[SP800-90B_Start-up_testing|Start-up testing]] -> `part_of`
- [[SP800-90B_Stochastic_model|Stochastic model]] -> `part_of`
- [[SP800-90B_Submitter|Submitter]] -> `part_of`
- [[SP800-90B_Symbol|Symbol]] -> `part_of`
- [[SP800-90B_Testing_laboratory|Testing laboratory]] -> `part_of`
- [[SP800-90B_Type_I_error|Type I error]] -> `part_of`
- [[SP800-90B_Unbiased|Unbiased]] -> `part_of`
- [[EV_sp80090b_p069_glossary_001]] -> `references`
