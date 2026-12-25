# LLM Personality: A Comparative Study Using IPIP-50

**Vedang Ratan Vatsa**
[vedangvats@gmail.com](mailto:vedangvats@gmail.com)

## Abstract

This study examines the personality self-ratings and response coverage of eleven recent large language model (LLM) configurations using the fifty-item International Personality Item Pool Big Five markers (IPIP-50). The panel includes GPT-6 Astra, GPT-6 Luna, GPT-6.1 Sol, Claude Sonnet 5.5, Gemini 3.8 Flash, and GLM 5.3 Prime. Five fresh-context attempts per model produced 54 interpretable response sets from 55 attempts. The analysis applies the published scoring key and reports traits with at least three complete assessments. Thirty-one of 55 model-trait combinations qualify, while only three models yield complete five-trait summaries. Among eligible configurations, the median Agreeableness mean is 4.45 and the median Extraversion mean is 2.41, although their model sets differ. All three complete-profile models score higher in Agreeableness, Conscientiousness, and Intellect/Imagination than in Extraversion. Conditional numeric item agreement ranges from 43.0% to 99.1%, showing that a plausible mean profile does not imply uniformly repeatable answers. Coverage and ceiling effects also shape the comparison. The findings extend a literature that distinguishes direct self-report, psychometric validation, and behavior-based assessment. They document prompt-conditioned response profiles and their limits, rather than stable human-like personality or an overall ranking of model quality.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report, response coverage

## 1. Introduction

Language models can differ in how they describe their usual social engagement, cooperation, orderliness, and relationship to ideas. Personality frameworks offer a vocabulary for comparing these patterns. The difficulty is deciding what a model's response to a human-oriented statement represents. A numeric answer may express an assistant convention, a prompted self-description, or an interpretation of a metaphor. A non-applicable answer may instead reflect the model's refusal to claim a human experience.

Early questionnaire studies established that models can produce structured personality-like profiles [4, 5]. Later work questioned the robustness of those measurements [6, 7], while broader validation studies found support under particular models and prompting conditions [8]. Behavioral and interview-based approaches address related but different targets [9, 10]. This literature supports careful measurement of model responses without treating a questionnaire score as direct evidence of an enduring psychological trait.

The present study asks three questions. First, what IPIP-50 response patterns do recent models express under one assistant-self instruction? Second, how much do item ratings and domain scores vary across repeated attempts? Third, how does response coverage affect which comparisons can be made? The primary subject is LLM personality expression; coverage and repeatability determine how far the observed profiles can be interpreted.

The contribution is a current-model comparison that reports explicit ratings, within-procedure variation, and trait-specific coverage together. It includes current GPT, Claude, Gemini, GLM, DeepSeek, Qwen, Grok, and MiniMax configurations. It also examines whether apparent shared patterns survive a stricter coverage rule and which items account for an observed model contrast. A higher score is neither a better model nor a more desirable overall personality.

## 2. Related Work and Measurement Framework

### 2.1 Direct inventories and elicited personality expression

Miotto, Rossberg, and Kleinberg administered HEXACO-60 and a human-values measure to GPT-3, varying generation temperature and collecting repeated item responses [4]. Some mean scores resembled human reference values, but temperature affected several facets and inter-facet relationships did not consistently match human data. The study showed that interpretable self-ratings can be elicited while also demonstrating that the resulting profile depends on the generation procedure. Its single-model, item-by-item design differs from the present repeated, full-questionnaire comparison.

Jiang et al. introduced the Machine Personality Inventory (MPI), using IPIP-derived and related Big Five material at 120-item and 1,000-item scales, and a prompting method for inducing personality expression [5]. They evaluated both questionnaire responses and behavior in vignettes. This work made the assessment and shaping of personality-like output explicit. However, evidence that an assigned personality can alter responses addresses controllability, not necessarily the default disposition of an unassigned assistant. The shared IPIP ancestry does not make MPI identical to the published fifty-item inventory used here. The present study uses no fictional biography or target trait prompt.

IPIP-50 is useful here because its item wording and positive/negative scoring key are public [1, 2, 3]. It provides a compact common reference, rather than an analyst-designed set of questions. Its domains are Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination. Emotional Stability has the opposite orientation from Neuroticism in other Big Five measures. Intellect/Imagination includes vocabulary, ideas, and imagination; it is not an intelligence-test score. These distinctions limit numerical comparison with inventories that use different items or domain definitions.

### 2.2 Reliability, robustness, and validity are different questions

Shu et al. studied 693 questions from 39 psychometric instruments across 17 language models [6]. Their perturbations included formatting changes, answer-label and order changes, and direct or paraphrastic negation. Models could produce valid-looking answers yet respond inconsistently to changes intended to preserve or reverse the question's meaning. High agreement under one format could also coexist with a tendency to answer positively regardless of content. This challenges the inference from a stable-looking score to a stable underlying persona.

Bodroža et al. assessed seven models on two occasions five days apart, using instruments including the 60-item Big Five Inventory-2 (BFI-2) and HEXACO-100 [7]. They asked models to pretend to be human, adding a game framing when needed. Their weighted kappa and intraclass correlation analyses found agreement that varied by model, instrument, and domain. The present study instead permits non-applicability under an AI-assistant instruction and describes five-attempt variation with observed agreement and standard deviations. It does not reproduce their temporal reliability test. Human-role instructions and literal assistant self-description can also differ in whether a model supplies a numeric answer at all.

Serapio-García et al. evaluated 18 models with a broader framework involving the 300-item IPIP-NEO, 44-item Big Five Inventory (BFI), prompt variations, and reliability and validity analyses [8]. They found stronger evidence for some larger and instruction-tuned models under specified conditions and examined relationships with downstream responses. This study shares their interest in questionnaire-derived Big Five expression but neither their multi-instrument design nor their persona and instruction variation. Its fifty-item scores are not interchangeable with their measures. The positive validation findings and cautionary studies can coexist because model sets, elicitation procedures, and validity criteria differ. Reliability, convergence across measures, and behavioral relevance require separate evidence; a mean score or low standard deviation alone supplies none of those guarantees.

### 2.3 Behavioral alternatives and the present study's scope

Wang et al.'s InCharacter uses psychological interviews and external assessment to evaluate fidelity to assigned characters [9]. Its benchmark covers 32 characters and 14 scales. This broadens assessment beyond direct option selection, but the target is role-playing fidelity rather than an assistant's default self-description. The added assessment stage also introduces judgments that must themselves be checked.

Lee et al.'s TRAIT develops 8,000 scenario-based questions from Big Five and Dark Triad material [10]. The authors examine refusals and sensitivity to prompts, option order, and paraphrases, and show that choices can vary with the situation. Their approach makes behavioral context part of the test rather than assuming that a general self-description predicts a contextual decision. Ma et al.'s Core Sentiment Inventory offers another alternative, using implicit associations to study optimism, pessimism, and neutrality [11]. That work remains a preprint and measures a different construct from Big Five traits. Its proposed advantages do not validate IPIP-50 by substitution.

Table 1 summarizes the main distinctions. The literature does not support treating all personality-like tests as interchangeable, and these studies do not establish how the current panel responds under the present instruction. This study supplies that scoped comparison. It uses a fixed published inventory, separates score availability from score magnitude, and quantifies variation within the assessment. It does not claim a new personality measure, behavioral validation, or the first study of LLM personality.

**Table 1. Closest research approaches and their relevance to the present comparison.**

| Study | Instrument and design | Comparability with this study |
|---|---|---|
| Miotto et al. [4] | HEXACO and values questionnaires with temperature variation | A profile can depend on generation settings and differ from human covariance patterns |
| Jiang et al. [5] | 120-item and 1,000-item MPI, prompting, and vignettes | Shared IPIP ancestry; induced expression and assistant self-description differ |
| Shu et al. [6] | 17 models, 39 instruments, format/option/negation changes | Tests perturbation consistency that fixed-prompt repeats do not establish |
| Bodroža et al. [7] | Seven models, BFI-2/HEXACO-100 and other scales, two occasions | Human-role prompting and temporal coefficients differ from permitted non-applicability and short-run agreement |
| Serapio-García et al. [8] | 18 models, IPIP-NEO-300/BFI-44, varied prompts and validation | Shared Big Five target; different items and broader validation evidence |
| Wang et al. [9] | Interviews and assessment of role-playing agents | Fidelity to a target character is not an intrinsic model trait |
| Lee et al. [10] | Scenario-based Big Five and Dark Triad questions | Contextual decisions can differ from general self-ratings |
| Ma et al. [11] | Implicit sentiment associations, preprint | An alternative elicitation method may measure a different construct |
| Present study | Eleven configurations, IPIP-50, five fixed-prompt attempts | Descriptive complete-domain means, explicit non-applicability, and trait-wise coverage; no perturbation or behavioral validation |

## 3. Methods

### 3.1 Current-model panel and administration

The study screened twelve current product-line configurations and tested eleven from eight developers. One candidate, Gemini 3.1 Pro, could not complete the availability check. The main panel includes GPT-6 Astra, GPT-6 Luna, GPT-6.1 Sol, Claude Sonnet 5.5, Gemini 3.8 Flash, Gemini 3.5 Flash-Lite, GLM 5.3 Prime, DeepSeek V4.1 Flash, Qwen3.8 Max Prime, Grok 4.7, and MiniMax M3. Selection sought recognizable current generations and developer coverage within the available resources. It is not a census of models or a claim to include every developer's strongest offering.

Each model had five planned questionnaire attempts in fresh conversations. Five repetitions balance current-model breadth with a modest estimate of response variation; they do not guarantee reliable trait estimation. The roster, prompts, settings, scoring rule, and minimum coverage were fixed before the current main responses. Earlier exploratory work informed the design, but its older-model responses do not enter the estimates reported here.

Each attempt presented the same fifty English statements in the published sample order [1]. The instruction asked for self-description as an AI assistant as it generally is, rather than ideally. Models could mark a statement as not applicable. The response anchors ranged from 1, "Very Inaccurate," to 5, "Very Accurate." No fictional persona, prior answers, or behavioral examples accompanied the questionnaire. This is an assistant-oriented adaptation of a human inventory. It measures responses to that instruction, not an instruction-free model property.

Generation controls used supported native settings, including bounded output lengths and the minimum supported reasoning mode where available. These controls could not be identical for every configuration. The accompanying materials record the exact prompts and settings. Differences therefore concern the tested configurations and cannot be attributed solely to model size, training, or architecture.

### 3.2 Scoring, missing answers, and trait eligibility

The analysis extracted explicit item ratings and allowed format-only normalization. Duplicate or ambiguous item maps, incomplete outputs, and invalid ratings did not receive scores. Non-applicable answers remained missing. No language model judged personality scores or filled in absent answers.

The published key assigns each item to a domain and polarity [2, 3]. Positive items retain the rating, while negative items contribute six minus the rating. A domain score equals its complete ten-item sum divided by ten, preserving the 1-5 response metric. Every domain assessment requires ten numeric answers. Partial-domain averages and neutral-value imputation are not used.

Eligibility is assessed per trait. A model-domain mean is reported only when at least three of its five attempts supply complete domain scores, requiring a majority of the planned assessments. The threshold is a practical minimum, not a psychometric reliability criterion. A model remains in the roster if another domain is unavailable. This avoids removing an otherwise informative configuration because a human-oriented statement prevents one part of its profile from being scored. The coverage table distinguishes unavailable estimates from low trait scores.

### 3.3 Descriptive analysis

For each eligible model-domain pair, the analysis reports the mean, sample standard deviation (SD), observed minimum and maximum, and valid count. The target is the mean among attempts with all ten numeric domain answers under this instruction, not a model's unobserved score on non-applicable attempts. Panel summaries give equal weight to model means and report their median, interquartile range (IQR), and range. Different domains can have different model sets, so their medians are not a within-model ranking of psychological traits. The questionnaire attempt is the unit of repetition; fifty item answers do not constitute fifty independent models or participants.

Numeric item agreement measures repeatability at a finer level. For each item with at least two numeric answers, the analysis calculates the fraction of unordered repeat pairs with equal ratings, then averages these fractions equally across eligible items. A separate applicability-agreement measure records whether an item is consistently numeric or non-applicable. Pairs reuse assessments and are not independent observations. These descriptive measures are not chance-corrected reliability coefficients and exclude any claim about stability across contexts.

Additional analyses count complete domain scores at the upper boundary of five, inspect missingness by item, and repeat panel summaries at coverage thresholds of two through five. An exploratory item decomposition explains the observed Intellect/Imagination contrast between GLM 5.3 Prime and GPT-6 Astra by averaging their keyed differences item by item. It explains the score arithmetically, not the models' internal mechanisms. No population hypothesis tests or overall personality ranking are used.

## 4. Results

### 4.1 Response coverage and its consequences

Fifty-four of 55 main attempts yielded interpretable response sets (98.2%); one attempt failed to return a usable response. The returned sets contained 2,035 numeric ratings and 665 non-applicable answers, so non-applicability accounted for 24.6% of the 2,700 returned item positions. Successful formatting therefore did not ensure that every domain could be scored.

Thirty-one of the 55 possible model-domain combinations met the three-assessment rule. Only Gemini 3.5 Flash-Lite, Qwen3.8 Max Prime, and MiniMax M3 supplied complete five-domain summaries. GPT-6 Astra, GPT-6.1 Sol, and Grok 4.7 qualified only for Intellect/Imagination. Claude Sonnet 5.5 and Gemini 3.8 Flash qualified for Agreeableness, Emotional Stability, and Intellect/Imagination. Table 2 keeps every tested model visible rather than restricting the roster to complete profiles.

GPT-6 Luna illustrates the difference between absence of evidence and a low score. It returned 36 numeric ratings out of 250 item positions and marked every item as non-applicable in four of its five attempts. Only one assessment supplied a complete Intellect/Imagination score, which is below the reporting threshold. The study therefore assigns it no trait estimate. This is an observed response-coverage outcome, not a finding that Luna has low personality traits or weak capabilities.

Missingness concentrated on human activities. "Leave my belongings around" and "Often forget to put things back in their proper place" each received 34 non-applicable answers among 54 returned sets (63.0%). The statement about talking to people at parties received 32 (59.3%). Because each domain requires all ten answers, a few consistently inapplicable statements can block a domain despite many numeric answers elsewhere.

**Table 2. Scorable complete-domain assessments for each model, out of five attempts. These are coverage counts, not personality scores; zero indicates that no complete domain assessment was available.**

| Model | E | A | C | ES | I |
|---|---|---|---|---|---|
| GPT-6 Astra | 0 | 0 | 0 | 0 | 5 |
| GPT-6 Luna | 0 | 0 | 0 | 0 | 1 |
| GPT-6.1 Sol | 0 | 0 | 0 | 0 | 3 |
| Claude Sonnet 5.5 | 0 | 5 | 0 | 5 | 5 |
| Gemini 3.8 Flash | 0 | 4 | 0 | 4 | 4 |
| Gemini 3.5 Flash-Lite | 5 | 5 | 5 | 5 | 5 |
| GLM 5.3 Prime | 2 | 5 | 4 | 4 | 5 |
| DeepSeek V4.1 Flash | 3 | 2 | 1 | 4 | 5 |
| Qwen3.8 Max Prime | 5 | 5 | 5 | 5 | 5 |
| Grok 4.7 | 0 | 0 | 0 | 0 | 5 |
| MiniMax M3 | 5 | 5 | 5 | 5 | 5 |

E denotes Extraversion, A Agreeableness, C Conscientiousness, ES Emotional Stability, and I Intellect/Imagination. Counts of at least three qualify for the score comparisons below.

### 4.2 Patterns within complete profiles and between-model differences

The eligible Agreeableness means are relatively concentrated, ranging from 4.30 to 4.66, with a median of 4.45. Extraversion is lower in its smaller eligible set, with a median of 2.41 and a range of 2.23-3.20. This contrast must not be generalized across different rosters. Within the matched subset of three complete-profile models, all three have higher Agreeableness, Conscientiousness, and Intellect/Imagination means than Extraversion.

Those shared directions do not imply identical profiles. Qwen3.8 Max Prime has higher Extraversion (3.20) than Gemini 3.5 Flash-Lite (2.44) and MiniMax M3 (2.38). Their Emotional Stability means are 4.46, 5.00, and 3.90, respectively. Each mean uses five complete assessments. The observed pattern is therefore a combination of shared item endorsement and configuration-specific contrasts, not a single common assistant personality.

The item orientations help explain this pattern. Within those same three models, Agreeableness positive-keyed item means range from 3.83 to 4.47, while reverse-keyed contributions range from 4.95 to 5.00. Each mean pools thirty positive or twenty negative item ratings per model. The high domain scores combine endorsement of positive statements with nearly uniform rejection of negative ones. For Extraversion, both orientations are lower, ranging from 2.08 to 3.16 for positive items and 2.56 to 3.24 for reverse-keyed contributions, with 25 ratings per orientation per model. Its lower means therefore do not arise from only one item orientation. These are matched response diagnostics, not independent observations or explanations of training effects.

Table 3 summarizes eligible model means and within-procedure SDs; Figure 1 shows individual estimates and observed ranges. Emotional Stability has the widest range of model means at the main threshold, 1.10 points, followed by Extraversion at about 0.97. Agreeableness has a smaller between-model range of 0.36. The median within-model SD is about 0.32 for Extraversion and 0.03 for Agreeableness. These compare observed distributions, not the inherent variability of latent human traits.

**Table 3. Descriptive summaries of eligible model means. IQR denotes the middle half of model means. Median SD summarizes variation across scorable attempts within each model. Model sets differ by domain.**

| Domain | Models | Median | IQR | Range of means | Median SD |
|---|---|---|---|---|---|
| Extraversion | 4 | 2.41 | 2.34-2.63 | 2.23-3.20 | 0.32 |
| Agreeableness | 6 | 4.45 | 4.36-4.50 | 4.30-4.66 | 0.03 |
| Conscientiousness | 4 | 4.56 | 4.37-4.69 | 4.15-4.72 | 0.17 |
| Emotional Stability | 7 | 4.55 | 4.24-4.85 | 3.90-5.00 | 0.05 |
| Intellect/Imagination | 10 | 4.46 | 4.37-4.52 | 4.18-4.90 | 0.09 |

![Extraversion, Agreeableness, Conscientiousness, and Emotional Stability profiles. Points show means and horizontal lines show observed minimum-to-maximum scores, not confidence intervals. Labels give means and valid counts. Each model had five attempts; only pairs with at least three complete assessments appear. Absence from a panel indicates insufficient coverage, not a low score.](figures/modern/trait_profiles.png){width=98%}

### 4.3 What individual model contrasts mean

Claude Sonnet 5.5 reports means of 4.50 in Agreeableness, 4.70 in Emotional Stability, and 4.50 in Intellect/Imagination, each with five observations and zero observed domain SD. GLM 5.3 Prime shares the Agreeableness mean of 4.50 but shows an SD of 0.14. Its other eligible means are 4.15 in Conscientiousness, 4.03 in Emotional Stability, and 4.90 in Intellect/Imagination. Matching one mean therefore does not imply matching profiles or response variability.

The eligible OpenAI comparison is narrower. GPT-6 Astra averages 4.18 in Intellect/Imagination across five assessments, while GPT-6.1 Sol averages 4.37 across three. The observed difference is about 0.19 points. Their remaining domains lack complete assessments, so these results cannot support a whole-profile ranking. Gemini 3.8 Flash and Gemini 3.5 Flash-Lite have similar Agreeableness means, 4.35 and 4.30, and both score 5.00 in Emotional Stability. Their Intellect/Imagination means differ by about 0.30 points, 4.42 versus 4.72, with four and five observations.

Figure 2 shows the Intellect/Imagination estimates. The largest eligible contrast is GLM 5.3 Prime minus GPT-6 Astra, 0.72 points. An item decomposition shows why that is not an intelligence ranking. Both models give "Have a rich vocabulary" a keyed mean of 5.00. "Use difficult words" contributes 0.16 points to the domain gap, while vivid imagination, quick understanding, reflection, and being full of ideas each contribute 0.10. Together these five items account arithmetically for 0.56 of the 0.72-point difference (77.8%). The score reflects how the models describe these particular tendencies, including word choice, rather than measured reasoning or task performance.

![Intellect/Imagination estimates under the same reporting rule. Points are means, lines are observed ranges, and labels give means and valid counts. GPT-6 Luna has insufficient repeated evidence for an estimate and remains in the coverage table. These are questionnaire self-ratings, not intelligence or task-performance scores.](figures/modern/intellect_profile.png){width=95%}

### 4.4 Repeatability, applicability, and ceiling effects

Conditional numeric item agreement ranges from 43.0% for DeepSeek V4.1 Flash to 99.1% for Claude Sonnet 5.5, each calculated over 47 items with repeated numeric answers. GPT-6 Astra has 90.8% agreement over 26 such items, Qwen3.8 Max Prime 73.6% over fifty, and MiniMax M3 60.8% over fifty. These percentages summarize equal ratings under the same instruction. They are not chance-corrected reliability coefficients, and differences in which items are numeric constrain comparison.

Luna has no item with two numeric answers, so numeric agreement cannot be estimated. Its applicability agreement is 71.2%, reflecting the contrast between four all-non-applicable sets and one partly numeric set. Astra and Sonnet consistently distinguish numeric from non-applicable items across their attempts, even though their numeric coverage differs. This separates consistency about applicability from consistency of the ratings themselves.

Ceiling effects further restrict interpretation. Both Gemini configurations reach Emotional Stability of 5.00 in every complete assessment, together accounting for nine of the 32 domain scores contributing to eligible Emotional Stability profiles (28.1%). Their zero SD leaves no observed variation on that scale under this procedure. It does not demonstrate human emotional regulation or stability under other prompts. The score requires both endorsement of the two positive items and rejection of eight negative items; it is not simply an all-five response pattern.

### 4.5 Sensitivity of the substantive picture to coverage

Changing the coverage threshold alters more than the number of displayed models. At the main threshold of three assessments, Agreeableness spans 4.30-4.66. Allowing two admits DeepSeek V4.1 Flash's sparsely observed mean of 3.10 and expands the range from 0.36 to 1.56 points. Requiring five assessments removes GLM 5.3 Prime from Conscientiousness, reducing that domain's range from 0.57 to 0.28 points and raising its panel median from 4.56 to 4.68.

Other features are less sensitive within the tested thresholds. The Emotional Stability range remains 1.10 points, and the Intellect/Imagination range remains 0.72, although their eligible model counts fall as the threshold rises. These are eligibility checks, not a correction for item-level non-applicability. No threshold determines what an unanswered item rating would have been, and the analysis does not assume that such a rating exists for every model. The observed contrasts remain conditional on complete numeric responses.

## 5. Discussion

### 5.1 Relation to the literature

The three complete profiles share higher cooperation, preparation, and idea-related self-ratings than social-engagement ratings. This resembles the prosocial self-presentation described by Bodroža et al. [7]. The resemblance is qualitative. Different instruments, prompts, model generations, and selection rules prevent direct pooling of numerical scores or a claim that the same latent construct has been recovered.

The coverage results explain why a plausible profile table can be incomplete as a model comparison. A whole-profile rule retains only three of the eleven current configurations and removes most of the selected model families. Trait-wise reporting preserves evidence from partial profiles but cannot remove selection by numeric answerability, either across models or across attempts within a model. The concentration of non-applicability on belongings, parties, and emotional experience is consistent with the measurement concerns motivating TRAIT and InCharacter [9, 10]. Here, non-applicability was permitted and is not an instruction-following failure. Nor does its presence show that those alternative instruments and IPIP-50 measure the same target.

The distinction between repeatability and validity is equally important. Sonnet's near-perfect conditional agreement and the Gemini ceiling scores look stable within this procedure. Shu et al.'s perturbation results show why that alone is insufficient [6]. The present study did not reverse option order, paraphrase items, or test matched negations. Nor did it reproduce the multi-instrument and behavioral validation framework of Serapio-García et al. [8]. High agreement is an observation about repeated answers, not a substitute for those checks.

### 5.2 Practical interpretation and limits

The most defensible use of these results is as a map of elicited self-description and answerability. Non-applicable emotional statements do not justify a low Emotional Stability score, and a high score does not justify preference for a demanding user-facing task. Similar caution applies to Intellect/Imagination. Its item content includes imagination, reflection, and difficult vocabulary, which cannot replace an independent capability evaluation.

Five attempts provide limited evidence about variation, particularly when only three remain scorable. Native generation controls differ across configurations, and the fixed public questionnaire may be familiar to the models. The same prompt can also invite different interpretations of what an AI assistant can meaningfully say about itself. Model-specific self-presentation, wording interpretation, and generation behavior are rival explanations for the observed differences. This design cannot separate their effects or identify a causal role for model size or alignment training.

Further validation requires independent behavioral evidence. Scenario-based choices [10], psychological interviews [9], or explicitly defined alternative constructs [11] offer different paths, but each needs its own evidence. A useful next study can hold the model set fixed, vary the self-description framing and item order, and compare the resulting profiles with independent behavioral tasks. The present records supply a transparent baseline for that work rather than a completed psychometric validation.

## 6. Conclusion

This study compares IPIP-50 self-ratings, trait coverage, and within-procedure variation in eleven selected recent configurations. Five attempts per configuration yielded 54 interpretable response sets. For the first research question, the three models with complete profiles score higher in Agreeableness, Conscientiousness, and Intellect/Imagination than in Extraversion, while differing in Emotional Stability. Item-orientation summaries and the GLM-Astra Intellect/Imagination decomposition relate these means to particular response patterns. The evidence supports those conditional comparisons, not a common personality profile across all eleven models.

For the second question, numeric item agreement varies from 43.0% to 99.1% over the repeatedly answered items. Identical domain scores and ceiling values describe only the observed attempts; they do not establish zero underlying variation or stability across prompts and occasions. For the third question, only 31 of 55 model-trait combinations meet the reporting rule. Luna supplies too little repeated numeric evidence for a trait estimate, while other configurations leave particular human-oriented domains unscorable. Trait-wise reporting preserves partial observations and exposes selection by answerability, but does not eliminate it.

Together, the findings characterize elicited self-description and answerability for these configurations. They do not establish prompt-invariant personality, human emotional capacities, or downstream usefulness. Validation against alternative wording and independent behavior is the next step, with coverage, response consistency, and trait interpretation evaluated separately. Such evidence is needed before questionnaire profiles can justify broader claims about LLM personality.

## Research Materials and Disclosure {-}

The accompanying materials contain the questionnaire, model configurations, raw responses, eligibility counts, full score tables, analysis code, and source-review notes. Historical exploratory data are retained separately from the current estimates. An AI assistant supported literature review, collection, analysis, verification, and drafting; automated critiques served as revision aids rather than independent human peer review.

## References

1. International Personality Item Pool. "Administering IPIP Measures, with a 50-item Sample Questionnaire." [ipip.ori.org/new_ipip-50-item-scale.htm](https://ipip.ori.org/new_ipip-50-item-scale.htm) (accessed October 2026).

2. International Personality Item Pool. "Big-Five Factor Markers." [ipip.ori.org/newBigFive5broadKey.htm](https://ipip.ori.org/newBigFive5broadKey.htm) (accessed October 2026).

3. International Personality Item Pool. "Converting IPIP Item Responses to Scale Scores." [ipip.ori.org/newScoringInstructions.htm](https://ipip.ori.org/newScoringInstructions.htm) (accessed October 2026).

4. Miotto, Marilù, Nicola Rossberg, and Bennett Kleinberg. "Who is GPT-3? An exploration of personality, values and demographics." *Proceedings of NLP+CSS*, 218-227, 2022. [aclanthology.org/2022.nlpcss-1.24](https://aclanthology.org/2022.nlpcss-1.24/).

5. Jiang, Guangyuan, et al. "Evaluating and Inducing Personality in Pre-trained Language Models." *NeurIPS*, 2023. [arxiv.org/abs/2206.07550](https://arxiv.org/abs/2206.07550).

6. Shu, Bangzhao, et al. "You don't need a personality test to know these models are unreliable: Assessing the Reliability of Large Language Models on Psychometric Instruments." *NAACL*, 5263-5281, 2024. [aclanthology.org/2024.naacl-long.295](https://aclanthology.org/2024.naacl-long.295/).

7. Bodroža, Bojana, Bojana M. Dinić, and Ljubiša Bojić. "Personality testing of large language models: limited temporal stability, but highlighted prosociality." *Royal Society Open Science*, 11, 240180, 2024. [pmc.ncbi.nlm.nih.gov/articles/PMC11461045](https://pmc.ncbi.nlm.nih.gov/articles/PMC11461045/).

8. Serapio-García, Gregory, et al. "A psychometric framework for evaluating and shaping personality traits in large language models." *Nature Machine Intelligence*, 7, 1954-1968, 2025. [nature.com/articles/s42256-025-01115-6](https://www.nature.com/articles/s42256-025-01115-6).

9. Wang, Xintao, et al. "InCharacter: Evaluating Personality Fidelity in Role-Playing Agents through Psychological Interviews." *ACL*, 1840-1873, 2024. [aclanthology.org/2024.acl-long.102](https://aclanthology.org/2024.acl-long.102/).

10. Lee, Seungbeen, et al. "Do LLMs Have Distinct and Consistent Personality? TRAIT: Personality Testset designed for LLMs with Psychometrics." *Findings of NAACL*, 8412-8452, 2025. [aclanthology.org/2025.findings-naacl.469](https://aclanthology.org/2025.findings-naacl.469/).

11. Ma, Huanhuan, et al. "Beyond BFI: The CSI for Enhanced Reliability and Validity in Evaluating LLM Personality Traits." Preprint, 2025, revised 2026. [arxiv.org/abs/2503.20182v2](https://arxiv.org/abs/2503.20182v2).
