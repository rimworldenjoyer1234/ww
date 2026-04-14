---
id: evidence-sp90b-section-6-3-7-multi-most-common-in-window-prediction-estimate
title: EV_sp80090b_p057_6_3_7_multi_most_common_in_window_prediction_estimate_001
type: evidence_chunk
source_document: SP 800-90B
source_file: NIST.SP.800-90B.pdf
page_start: 57
page_end: 62
section_refs:
  - 6.3.7 Multi Most Common in Window Prediction Estimate
requirement_ids: []
task_ids: []
test_ids: []
note_ids: []
aliases: []
tags:
  - sp80090b
  - evidence_chunk
status: grounded
needs_review: false
explicit_relations_verified: true
extraction_confidence: high
referenced_entities:
  - 6.3.7 Multi Most Common in Window Prediction Estimate
---

# EV_sp80090b_p057_6_3_7_multi_most_common_in_window_prediction_estimate_001

## Evidence text
6.3.7 Multi Most Common in Window Prediction Estimate

The Multi Most Common in Window (MultiMCW) predictor contains several subpredictors, each of which aims to guess the next output, based on the last w outputs. Each subpredictor predicts the value that occurs most often in that window of w previous outputs. The MultiMCW predictor keeps a scoreboard that records the number of times that each subpredictor was correct, and uses the subpredictor with the most correct predictions to predict the next value. In the event of a tie, the most common sample value that has appeared most recently is predicted. This predictor was designed for cases where the most common value changes over time, but still remains relatively stationary over reasonable lengths of the sequence.

Given the input S = (s1, …, sL), where si ϵ A = {x1, …, xk},

1. Let window sizes be w1=63, w2=255, w3=1023, w4=4095, and N = L − w1. Let correct be an array of N Boolean values, each initialized to 0. 2. Let scoreboard be a list of four counters, each initialized to 0. Let frequent be a list of four values, each initialized to Null. Let winner = 1. 3. For i = w1 + 1 to L: a. For j =1 to 4, i. If i > wj, let frequentj be the most frequent value in (si-wj, si-wj+1, …, si-1). If there is a tie, then the most frequent value that has appeared most recently is assigned to frequentj. ii. Else, let frequentj = Null. b. Let prediction = frequentwinner. c. If (prediction = si), let correcti- w1 = 1. d. Update the scoreboard. For j =1 to 4, i. If (frequentj = si) 1. Let scoreboardj = scoreboardj +1 2. If scoreboardj ≥ scoreboardwinner, let winner =j 4. Let C be the number of ones in correct. 𝐶𝐶 5. Calculate the predictor’s global performance as 𝑃𝑃𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 = 𝑁𝑁 . The upper bound of the 99 % ′ confidence interval on 𝑃𝑃𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 , denoted 𝑃𝑃𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 is calculated as: 1 − 0.01 𝑁𝑁 , if 𝑃𝑃𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 = 0, ′ 𝑃𝑃𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 =� 𝑃𝑃 �1−𝑃𝑃 � min(1, 𝑃𝑃𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 + 2.576� 𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑙𝑙 𝑁𝑁−1 𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔𝑔 ), otherwise

## Role in Source Document
This evidence chunk is grounded in SP 800-90B and traced to 6.3.7 Multi Most Common in Window Prediction Estimate. It supports [[SP800-90B_6.3.7_Multi_Most_Common_in_Window_Prediction_Estimate|6.3.7 Multi Most Common in Window Prediction Estimate]].

## Relations
- Parent: [[SP800-90B_6.3.7_Multi_Most_Common_in_Window_Prediction_Estimate|6.3.7 Multi Most Common in Window Prediction Estimate]], [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]]
- Children: None recorded.
- Related concepts: [[SP800-90B_6.3.7_Multi_Most_Common_in_Window_Prediction_Estimate|6.3.7 Multi Most Common in Window Prediction Estimate]]
- Required by: None recorded.
- Inputs: None recorded.
- Tasks: None recorded.
- Tests: None recorded.
- Standards: None recorded.
- Evidence: None recorded.

## Evidence
- Supported entities: [[SP800-90B_6.3.7_Multi_Most_Common_in_Window_Prediction_Estimate|6.3.7 Multi Most Common in Window Prediction Estimate]]

## Notes
- Status: `grounded`
- Needs review: `false`
- Explicit relations verified: `true`

## Outgoing edges
- `references` -> [[SP800-90B_6.3.7_Multi_Most_Common_in_Window_Prediction_Estimate|6.3.7 Multi Most Common in Window Prediction Estimate]]

## Incoming edges
- [[SP800-90B_6.3.7_Multi_Most_Common_in_Window_Prediction_Estimate|6.3.7 Multi Most Common in Window Prediction Estimate]] -> `evidenced_by`
- [[SP800-90B_6.3.7_Multi_Most_Common_in_Window_Prediction_Estimate|6.3.7 Multi Most Common in Window Prediction Estimate]] -> `includes`
- [[SP800-90B_SP800-90B_Source_Document|SP 800-90B Source Document]] -> `includes`
