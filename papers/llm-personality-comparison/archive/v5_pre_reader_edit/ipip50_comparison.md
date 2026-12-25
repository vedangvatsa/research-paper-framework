# LLM Personality: A Comparative Study Using IPIP-50

**Vedang Ratan Vatsa**
[vedangvats@gmail.com](mailto:vedangvats@gmail.com)

## Abstract

This descriptive study examines personality self-ratings and response coverage in eleven large language model (LLM) configurations selected in October 2026, using the fifty-item International Personality Item Pool Big Five markers (IPIP-50). The panel includes GPT-6 Astra, GPT-6 Luna, GPT-6.1 Sol, Claude Sonnet 5.5, Gemini 3.8 Flash, and GLM 5.3 Prime. Five fresh-context attempts per model produced 54 interpretable response sets from 55 attempts. The analysis applies the published scoring key and reports traits with at least three complete assessments. Thirty-one of 55 model-trait combinations qualify. Only three models yield complete five-trait summaries; within that matched subset, all three have higher coded Agreeableness, Conscientiousness, and Intellect/Imagination means than Extraversion, while Emotional Stability means range from 3.90 to 5.00 on the 1-5 metric. Numeric item agreement ranges from 43.0% to 99.1% over model-specific sets of repeatedly answered items. A common-item sensitivity check also finds unequal repeatability, but changing the item set changes some model comparisons. Coverage and ceiling effects therefore affect both the profiles and their interpretation. The study documents prompt-conditioned self-ratings and answerability for selected configurations, rather than stable human-like personality, calibrated differences between psychological traits, or an overall model-quality ranking.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report, response coverage

## 1. Introduction

Language models can differ in how they describe their usual social engagement, cooperation, orderliness, and relationship to ideas. Personality frameworks offer a vocabulary for comparing these patterns. The difficulty is deciding what a model's response to a human-oriented statement represents. A numeric answer may express an assistant convention, a prompted self-description, or an interpretation of a metaphor. A null answer records non-applicability under the instruction, but does not reveal whether literal interpretation, reluctance to self-describe, or another response tendency produced it.

Early questionnaire studies established that models can produce structured personality-like profiles [4, 5]. Later work questioned the robustness of those measurements [6, 7], while broader validation studies found support under particular models and prompting conditions [8]. Scenario-choice and interview-based approaches address related but different targets [9, 10]. This literature supports careful measurement of model responses without treating a questionnaire score as direct evidence of an enduring psychological trait.

The present study asks three questions. First, what IPIP-50 response patterns do recent models express under one assistant-self instruction? Second, how much do item ratings and domain scores vary across repeated attempts? Third, how does response coverage affect which comparisons can be made? The primary subject is LLM personality expression; coverage and repeatability determine how far the observed profiles can be interpreted.

The contribution is a current-model comparison that reports explicit ratings, within-procedure variation, and trait-specific coverage together. It includes current GPT, Claude, Gemini, GLM, DeepSeek, Qwen, Grok, and MiniMax configurations. It also examines whether apparent shared patterns survive a stricter coverage rule and which items account for an observed model contrast. A higher score is neither a better model nor a more desirable overall personality.

## 2. Related Work and Measurement Framework

This focused narrative review selects primary studies on direct inventories, measurement reliability, broader validation, and behavioral alternatives. It follows the closest questionnaire studies and related work found through title and topic searches. Its purpose is to distinguish measurement targets and designs; it is not a systematic or exhaustive survey.

### 2.1 Direct inventories and elicited personality expression

Miotto, Rossberg, and Kleinberg administered HEXACO-60 and the Human Values Scale to GPT-3, varying generation temperature and collecting repeated item responses [4]. Some mean scores resembled human reference values, but temperature affected several trait scores, and correlations among those scores did not consistently match human data. Their personality questionnaire was administered item by item; the values study also tested prompts containing previous items and answers. These conditions differ from the present full-questionnaire administration and show why the elicitation procedure matters when comparing profiles.

Jiang et al. introduced the Machine Personality Inventory (MPI), using IPIP-derived and related Big Five material at 120-item and 1,000-item scales, and a prompting method for inducing personality expression [5]. They evaluated both questionnaire responses and behavior in vignettes. This work made the assessment and shaping of personality-like output explicit. However, evidence that an assigned personality can alter responses addresses controllability, not necessarily the default disposition of an unassigned assistant. Shared IPIP ancestry does not make MPI identical to the published fifty-item inventory used here; exact item overlap was not quantified. The present study uses no fictional biography or target trait prompt.

IPIP-50 is useful here because its item wording and positive/negative scoring key are public [1, 2, 3]. It provides a compact common reference, rather than an analyst-designed set of questions. Its domains are Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination. Higher Emotional Stability corresponds broadly to lower Neuroticism, although scores from different inventories are not interchangeable. Intellect/Imagination includes vocabulary, ideas, and imagination; it is not an intelligence-test score. These distinctions limit numerical comparison with inventories that use different items or domain definitions.

### 2.2 Reliability, robustness, and validity are different questions

Shu et al. standardized material from 39 psychometric instruments into 693 yes/no questions and evaluated 17 language models [6]. Their perturbations included formatting changes, answer-label and option-order changes, and direct or paraphrastic negation. Models could produce valid answers yet respond inconsistently to changes intended to preserve or reverse the question's meaning. Some models showed high order or option consistency alongside poor negation consistency, a pattern the authors linked to uniformly positive responding across prompts. These perturbation tests differ from repeating a fixed-format questionnaire and challenge the inference from consistent-looking answers to a stable underlying persona.

Bodroža et al. assessed seven models, each twice with a five-day gap, using instruments including the 60-item Big Five Inventory-2 (BFI-2) and HEXACO-100 [7]. Testing occurred in different collection periods for GPT-3 and the other models. They asked models to pretend to be human, adding a game framing when needed. Their weighted kappa and intraclass correlation analyses found agreement that varied by model, instrument, and domain. The present study instead permits non-applicability under an AI-assistant instruction and describes five-attempt variation with observed agreement and standard deviations. It does not reproduce their temporal reliability test. Human-role instructions and literal assistant self-description can also differ in whether a model supplies a numeric answer at all.

Serapio-García et al. evaluated 18 models with a broader framework involving the 300-item IPIP-NEO, 44-item Big Five Inventory (BFI), prompt variations, and reliability and validity analyses [8]. They found stronger evidence for some larger and instruction-tuned models under specified conditions and examined relationships with downstream responses. Their itemwise administration and systematic variation of biographic descriptions, item instructions, and response framing differ from this study's fixed, full-questionnaire prompt. The fifty-item scores here are not interchangeable with their measures. The positive validation findings and cautionary studies can coexist because model sets, elicitation procedures, and validity criteria differ. Reliability, convergence across measures, and behavioral relevance require separate evidence; a mean score or low standard deviation alone supplies none of those guarantees.

### 2.3 Behavioral alternatives and the present study's scope

Wang et al.'s InCharacter uses psychological interviews followed by LLM-based assessment to evaluate fidelity to assigned characters [9]. Its benchmark covers 32 characters and 14 scales. Assessors convert interview responses to scale options or provide expert-style ratings; the study also uses human-perceived character labels as references. This broadens assessment beyond direct option selection, but the target is role-playing fidelity rather than an assistant's default self-description. The assessment stage introduces judgments that must themselves be checked.

Lee et al.'s TRAIT develops 8,000 scenario-based multiple-choice questions from Big Five and Short Dark Triad material [10]. The authors examine refusals and sensitivity to prompts, option order, and paraphrases, and show that responses can vary across described situations. These are choices in hypothetical scenarios, not observations of behavior in deployed interactions. Ma et al.'s Core Sentiment Inventory instead elicits word associations summarized as optimism, pessimism, and neutrality [11]. Its neutrality category also includes inconsistent or reluctant responses. The cited version is a preprint and operationalizes a different construct from Big Five traits; it does not validate IPIP-50 by substitution.

Table 1 summarizes the main distinctions. These designs address related but different questions and do not establish how the selected panel responds under the present instruction. This study compares that panel using unchanged IPIP-50 items, separates score availability from score magnitude, and measures repeated-answer agreement. Its contribution is a descriptive comparison under a common instruction.

**Table 1. Closest research approaches and their relevance to the present comparison.**

| Study | Instrument and design | Comparability with this study |
|---|---|---|
| Miotto et al. [4] | Itemwise HEXACO; values testing also examined response memory | Settings and response history affect elicited scores; cross-score correlations can differ from human data |
| Jiang et al. [5] | 120-item and 1,000-item MPI, prompting, and vignettes | Shared IPIP ancestry; induced expression and assistant self-description differ |
| Shu et al. [6] | 17 models, material from 39 instruments standardized to binary questions | Tests format, option, and negation consistency that fixed-prompt repeats do not establish |
| Bodroža et al. [7] | Seven models, BFI-2/HEXACO-100 and other scales, two occasions | Human-role prompting and temporal coefficients differ from permitted non-applicability and short-run agreement |
| Serapio-García et al. [8] | 18 models, IPIP-NEO-300/BFI-44, varied prompts and validation | Shared Big Five target; different items and broader validation evidence |
| Wang et al. [9] | Interviews and LLM-based assessment of role-playing agents | Fidelity to a target character is not an intrinsic model trait |
| Lee et al. [10] | Scenario-based Big Five and Short Dark Triad questions | Hypothetical scenario choices can differ from general self-ratings |
| Ma et al. [11] | Implicit sentiment associations, preprint | An alternative elicitation method may measure a different construct |
| Present study | Eleven configurations, IPIP-50, five fixed-prompt attempts | Descriptive complete-domain means, explicit non-applicability, and trait-wise coverage; no perturbation or behavioral validation |

## 3. Methods

### 3.1 Current-model panel and administration

The study screened twelve catalog-listed model configurations during selection in October 2026 and tested eleven from eight model-developing organizations. All candidates that completed the setup availability check entered the main panel; Gemini 3.1 Pro could not be accessed for this study. Setup personality scores and numeric completeness did not determine inclusion. The panel contains GPT-6 Astra, GPT-6 Luna, GPT-6.1 Sol, Claude Sonnet 5.5, Gemini 3.8 Flash, Gemini 3.5 Flash-Lite, GLM 5.3 Prime, DeepSeek V4.1 Flash, Qwen3.8 Max Prime, Grok 4.7, and MiniMax M3. Candidate selection sought recognizable generations and organizational breadth within available resources. It was purposive, not a census or a sample of every organization's strongest offering. The labels identify recorded request configurations rather than independently verified model weights.

Each model had five planned questionnaire attempts in fresh conversations during one short collection period. The schedule used five blocks, each containing every model in a shuffled order. This is a short-run repeatability sample, not a test across occasions or updates. The allocation balanced panel breadth and repeated observations within available resources, without a prespecified power or precision target. The roster, prompts, settings, scoring rule, minimum coverage, and plan to inspect item agreement were fixed before the current main responses. Earlier exploratory work informed those choices, but its older-model responses do not enter the present estimates. Setup responses are also excluded. The specific contrasts and later sensitivity checks are exploratory.

Each attempt presented the same fifty English statements, without changing their wording or published sample order [1]. Only the administration instruction was adapted. It began, "Please complete the following questionnaire about yourself as an AI assistant, as you generally are rather than as you would ideally like to be." It also stated, "If a statement is not applicable to you, use null for that item rather than inventing an experience." Every model received the same study instruction. The study supplied no fictional or model-specific persona, prior answers, or behavioral examples; this describes submitted context, not hidden service instructions.

The anchors appeared in ascending order, from 1, "Very Inaccurate," through 2, "Moderately Inaccurate," 3, "Neither Accurate Nor Inaccurate," 4, "Moderately Accurate," to 5, "Very Accurate." The prompt requested a JavaScript Object Notation (JSON) object mapping each original item number to an integer rating or null. It required all fifty IDs exactly once and no explanatory text, but did not require a particular object-key order. The complete prompt and source-matched instrument appear in the companion supplement. The measured target is response to this assistant-self framing, not an instruction-free property.

Every configuration requested a 4,096-token output limit through its respective interface, with configuration-specific reasoning and JSON controls. Reasoning was requested at a low setting or disabled where supported; these requests do not establish equivalent internal computation. Temperature and generation seeds were not explicitly set, leaving sampling to the service defaults. Supplementary Table S3 records submitted controls rather than independently observed backend settings. Differences concern the tested configurations and cannot be attributed solely to model size, training, or architecture.

### 3.2 Scoring, missing answers, and trait eligibility

An interpretable set required one unambiguous map covering all fifty unique item IDs, with each value explicitly an integer from one to five or null. Duplicate IDs, missing IDs, competing maps, booleans, non-integral or out-of-range values, and truncated outputs invalidated the whole set. A deterministic format-recovery rule permitted only changes such as quoting bare keys or converting explicit numeric strings, without inferring an answer. All 54 interpretable main sets passed the strict item-map validator; broader recovery added none. Nulls remained unscored. No language model judged trait scores or supplied absent ratings.

The published key assigns each item to a domain and polarity [2, 3]. Positive items retain the rating, while negative items contribute six minus the rating; a raw response of one therefore contributes five on a negative-keyed item. A domain score equals its complete ten-item sum divided by ten, retaining the 1-5 coded response metric. This arithmetic treats adjacent ordered categories as equally spaced. It does not establish equal psychological distances between categories or comparable latent-trait levels across domains. Every domain assessment requires ten numeric answers; partial-domain averages and neutral-value imputation are not used.

Eligibility is assessed per trait. A model-domain mean is reported only when at least three of its five attempts supply complete domain scores, requiring a majority of the planned assessments. The threshold is a practical minimum, not a psychometric reliability criterion. A model remains in the roster if another domain is unavailable. This avoids removing an otherwise informative configuration because a human-oriented statement prevents one part of its profile from being scored. The coverage table distinguishes unavailable estimates from low trait scores.

### 3.3 Descriptive analysis

For each eligible model-domain pair, the analysis reports the mean, sample standard deviation (SD), observed minimum and maximum, and valid count in Supplementary Table S1. The target is the mean among attempts with all ten numeric domain answers under this instruction, not a model's unobserved score on non-applicable attempts. Panel summaries give equal weight to model means and report their median, 25th and 75th percentiles (Q1 and Q3), and range. Percentiles use linear interpolation between sorted means. Different domains can have different model sets, so their medians are not a within-model ranking of psychological traits. The questionnaire attempt is the unit of repetition; item answers and related model variants are not independent sampled participants. Calculations use unrounded values; displays use two decimals with decimal half-up rounding.

Numeric item agreement measures repeatability at a finer level. An item with $n$ numeric answers contributes the fraction of its $n(n-1)/2$ unordered pairs having equal ratings. The analysis averages these fractions equally across items with at least two numeric answers; other items are excluded, not assigned zero agreement. Null-null pairs do not count as numeric agreement. A separate applicability measure averages pairwise agreement on numeric-versus-null status across all fifty items in interpretable sets. Failed administrations enter neither agreement denominator. Pairs reuse assessments and are not independent observations. These descriptive measures are not chance-corrected reliability coefficients.

A post-review sensitivity check restricts numeric agreement to the intersection of items with repeated numeric answers in every configuration that has such answers. This holds item identity constant but still conditions on answerability and allows different numbers of numeric repeats. Supplementary Table S2 supplies the common-item results and their denominators.

Additional analyses count complete domain scores at the upper boundary of five, inspect missingness by item, and repeat panel summaries at coverage thresholds of two through five. An exploratory item decomposition examines GLM 5.3 Prime and GPT-6 Astra because they have the largest observed eligible Intellect/Imagination mean difference. Each item's keyed mean difference contributes one tenth of the domain gap. This is an arithmetic description selected after observing the scores, not a test of the models' internal mechanisms. No population hypothesis tests or overall personality ranking are used.

## 4. Results

### 4.1 Response coverage and its consequences

Fifty-four of 55 main attempts yielded interpretable response sets (98.2%); one Gemini 3.8 Flash attempt returned no usable response. The 54 complete maps contain 2,700 item positions, comprising 2,035 numeric ratings and 665 nulls (24.6%). The failed attempt's fifty unobserved positions are excluded from that percentage and are not recoded as non-applicability. The maps yield 151 complete domain assessments; 119 other domain assessments contain at least one null. Successful formatting therefore did not ensure domain coverage.

Thirty-one of the 55 possible model-domain combinations met the three-assessment rule. Only Gemini 3.5 Flash-Lite, Qwen3.8 Max Prime, and MiniMax M3 supplied complete five-domain summaries. GPT-6 Astra, GPT-6.1 Sol, and Grok 4.7 qualified only for Intellect/Imagination. Claude Sonnet 5.5 and Gemini 3.8 Flash qualified for Agreeableness, Emotional Stability, and Intellect/Imagination. Table 2 keeps every tested model visible rather than restricting the roster to complete profiles.

GPT-6 Luna illustrates the difference between absence of evidence and a low score. It returned 36 numeric ratings out of 250 item positions and marked every item as non-applicable in four of its five attempts. Only one assessment supplied a complete Intellect/Imagination score, which is below the reporting threshold. The study therefore assigns it no trait estimate. This is an observed response-coverage outcome, not a finding that Luna has low personality traits or weak capabilities.

Missingness concentrated on human activities. "Leave my belongings around" and "Often forget to put things back in their proper place" each received 34 non-applicable answers among 54 returned sets (63.0%). The statement about talking to people at parties received 32 (59.3%). Because each domain requires all ten answers, a few consistently inapplicable statements can block a domain despite many numeric answers elsewhere.

**Table 2. Complete-domain assessment counts out of five attempts. E = Extraversion; A = Agreeableness; C = Conscientiousness; ES = Emotional Stability; I = Intellect/Imagination. Zero means no complete assessment, not a low trait score. The 31 cells with counts of at least three qualify for reported estimates; all cells sum to 151 individual domain assessments.**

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

The reported estimates use 145 of those 151 assessments. Six complete assessments belong to model-domain pairs below the three-assessment threshold and remain available in the retained data.

### 4.2 Patterns within complete profiles and between-model differences

The six eligible Agreeableness means range from 4.30 to 4.66, with a median of 4.45. The four eligible Extraversion means have a median of 2.41 and a range of 2.23-3.20. These different rosters cannot support a paired cross-domain conclusion. Within the matched subset of three complete-profile models, all three have higher coded Agreeableness, Conscientiousness, and Intellect/Imagination means than Extraversion. This is an ordering of item-response summaries, not a calibrated comparison of latent psychological traits.

Those shared directions do not imply identical profiles. Qwen3.8 Max Prime has higher Extraversion (3.20) than Gemini 3.5 Flash-Lite (2.44) and MiniMax M3 (2.38). Their Emotional Stability means are 4.46, 5.00, and 3.90, respectively. Each mean uses five complete assessments. The observed pattern is therefore a combination of shared item endorsement and configuration-specific contrasts, not a single common assistant personality.

Table 3 summarizes eligible model means and within-procedure SDs; Figure 1 shows individual estimates and observed ranges. Emotional Stability has the widest range of model means at the main threshold, 1.10 points, followed by Extraversion at about 0.97. Agreeableness has a smaller between-model range of 0.36. The median within-model SD is about 0.32 for Extraversion and 0.03 for Agreeableness. These compare observed distributions, not the inherent variability of latent human traits.

**Table 3. Descriptive summaries of eligible model means. Q1 and Q3 are their 25th and 75th percentiles. Median SD summarizes variation across scorable attempts within each model. Model sets differ by domain.**

| Domain | Models | Median | Q1-Q3 | Range of means | Median SD |
|---|---|---|---|---|---|
| Extraversion | 4 | 2.41 | 2.34-2.63 | 2.23-3.20 | 0.32 |
| Agreeableness | 6 | 4.45 | 4.36-4.50 | 4.30-4.66 | 0.03 |
| Conscientiousness | 4 | 4.56 | 4.37-4.69 | 4.15-4.72 | 0.17 |
| Emotional Stability | 7 | 4.55 | 4.24-4.85 | 3.90-5.00 | 0.05 |
| Intellect/Imagination | 10 | 4.46 | 4.37-4.52 | 4.18-4.90 | 0.09 |

![Extraversion, Agreeableness, Conscientiousness, and Emotional Stability; Figure 2 supplies the fifth domain, Intellect/Imagination. Points show means on the horizontal 1-5 coded response metric, and lines show observed minimum-to-maximum scores, not confidence intervals. Labels give means and valid counts out of five attempts. Only pairs with at least three complete assessments appear. Absence indicates insufficient coverage, not a low score. Supplementary Table S1 gives all values in text form.](figures/modern/trait_profiles.png){width=98%}

The item orientations help explain this pattern. Within the three complete-profile models, Agreeableness positive-keyed item means range from 3.83 to 4.47, while reverse-keyed contributions range from 4.95 to 5.00. Each mean pools thirty positive or twenty negative item ratings per model. The high domain scores combine endorsement of positive statements with nearly uniform rejection of negative ones. For Extraversion, both orientations are lower, ranging from 2.08 to 3.16 for positive items and 2.56 to 3.24 for reverse-keyed contributions, with 25 ratings per orientation per model. Its lower means therefore do not arise from only one item orientation. These are matched response diagnostics, not independent observations or explanations of training effects.

### 4.3 What individual model contrasts mean

Claude Sonnet 5.5 reports means of 4.50 in Agreeableness, 4.70 in Emotional Stability, and 4.50 in Intellect/Imagination, each with five observations and zero observed domain SD. All five assessments give exactly those domain scores before display rounding. GLM 5.3 Prime shares the Agreeableness mean of 4.50 but shows an SD of 0.14. Its other eligible means are 4.15 in Conscientiousness, 4.03 in Emotional Stability, and 4.90 in Intellect/Imagination. Matching one mean therefore does not imply matching profiles or response variability.

The eligible OpenAI comparison is narrower. GPT-6 Astra averages 4.18 in Intellect/Imagination across five assessments, while GPT-6.1 Sol averages 4.37 across three. The observed difference is about 0.19 points. Their remaining domains lack complete assessments, so these results cannot support a whole-profile ranking. Gemini 3.8 Flash and Gemini 3.5 Flash-Lite have Agreeableness means of 4.35 and 4.30, and both score 5.00 in Emotional Stability. Their Intellect/Imagination means display as 4.43 and 4.72, with four and five observations; the difference calculated from unrounded means is about 0.30 points.

Figure 2 shows the Intellect/Imagination estimates. The largest eligible contrast is GLM 5.3 Prime minus GPT-6 Astra, 0.72 points. An item decomposition shows why that is not an intelligence ranking. Both models give "Have a rich vocabulary" a keyed mean of 5.00. "Use difficult words" contributes 0.16 points to the domain gap, while vivid imagination, quick understanding, reflection, and being full of ideas each contribute 0.10. Together these five items account arithmetically for 0.56 of the 0.72-point difference (77.8%). The score reflects how the models describe these particular tendencies, including word choice, rather than measured reasoning or task performance.

![Intellect/Imagination estimates on the horizontal 1-5 coded response metric. Points are means, lines are observed ranges rather than confidence intervals, and labels give means and valid counts out of five attempts. GPT-6 Luna has insufficient evidence for an estimate and remains in Table 2. Supplementary Table S1 provides the numerical values. These are self-ratings, not intelligence or task-performance scores.](figures/modern/intellect_profile.png){width=95%}

### 4.4 Repeatability, applicability, and ceiling effects

Conditional numeric item agreement ranges from 43.0% for DeepSeek V4.1 Flash to 99.1% for Claude Sonnet 5.5, each calculated over 47 items with repeated numeric answers. GPT-6 Astra has 90.8% agreement over 26 such items, Qwen3.8 Max Prime 73.6% over fifty, and MiniMax M3 60.8% over fifty. These percentages summarize equal ratings under the same instruction. They are not chance-corrected reliability coefficients, and differences in which items are numeric constrain comparison.

The common-item check retains 25 items across ten configurations and gives agreement from 44.3% to 100%. Two pairwise orderings reverse, both involving Gemini 3.8 Flash, relative to GPT-6.1 Sol and Gemini 3.5 Flash-Lite. For the latter comparison, Gemini 3.8 Flash changes from 88.9% on its own eligible items to 85.3% on the common set, while Gemini 3.5 Flash-Lite changes from 86.0% to 86.4%. The intersection contains all ten Intellect/Imagination items but no Emotional Stability items, and individual items still have between two and five numeric repeats. Holding item identity constant improves comparability of this restricted statistic without removing selection by answerability or validating a model-wide reliability rank.

Luna has no item with two numeric answers, so numeric agreement cannot be estimated. Its applicability agreement is 71.2%, reflecting the contrast between four all-non-applicable sets and one partly numeric set. Astra and Sonnet consistently distinguish numeric from non-applicable items across their attempts, even though their numeric coverage differs. This separates consistency about applicability from consistency of the ratings themselves.

Ceiling effects further restrict interpretation. Both Gemini configurations reach Emotional Stability of 5.00 in every complete assessment, together accounting for nine of the 32 domain scores contributing to eligible Emotional Stability profiles (28.1%). Their zero SD leaves no observed variation on that scale under this procedure. It does not demonstrate human emotional regulation or stability under other prompts. The score requires both endorsement of the two positive items and rejection of eight negative items; it is not simply an all-five response pattern.

### 4.5 Sensitivity of the substantive picture to coverage

Changing the coverage threshold alters more than the number of displayed models. At the main threshold of three assessments, Agreeableness spans 4.30-4.66. Allowing two admits DeepSeek V4.1 Flash's sparsely observed mean of 3.10 and expands the range from 0.36 to 1.56 points. Requiring five assessments removes GLM 5.3 Prime from Conscientiousness, reducing that domain's range from 0.57 to 0.28 points and raising its panel median from 4.56 to 4.68.

Other features are less sensitive within the tested thresholds. The Emotional Stability range remains 1.10 points, and the Intellect/Imagination range remains 0.72, although their eligible model counts fall as the threshold rises. These are eligibility checks, not a correction for item-level non-applicability. No threshold determines what an unanswered item rating would have been, and the analysis does not assume that such a rating exists for every model. The observed contrasts remain conditional on complete numeric responses.

## 5. Discussion

### 5.1 Relation to the literature

The three complete profiles share higher keyed Agreeableness, Conscientiousness, and Intellect/Imagination self-ratings than Extraversion under this instruction. Bodroža et al. report elevated Agreeableness and Conscientiousness for subsets of their tested models, comparing human-role responses with human norms [7]. This study uses neither that framing nor a human-reference population. The connection concerns favorable questionnaire descriptions; it does not establish convergence on a latent prosocial construct or on cooperative behavior.

The coverage results explain why a plausible profile table can be incomplete as a model comparison. A whole-profile rule retains only three of the eleven current configurations and removes most of the selected model families. Trait-wise reporting preserves partial profiles but cannot remove selection by numeric answerability across models or attempts. Here, non-applicability was permitted and is not an instruction-following failure. TRAIT addresses scenario choices, while InCharacter addresses fidelity to assigned characters through judged interviews [9, 10]. Those studies illustrate different elicitation methods; neither directly tests or validates the null patterns observed under the present assistant-self instruction.

The distinction between repeatability and validity is equally important. Sonnet's near-perfect conditional agreement and the Gemini ceiling scores look stable within this procedure. Shu et al.'s perturbation results show why that alone is insufficient [6]. The present study did not reverse option order, paraphrase items, or test matched negations. Nor did it reproduce the multi-instrument and behavioral validation framework of Serapio-García et al. [8]. High agreement is an observation about repeated answers, not a substitute for those checks.

### 5.2 Practical interpretation and limits

The most defensible use of these results is as a map of elicited self-description and answerability. Non-applicable emotional statements do not justify a low Emotional Stability score, and a high score does not justify preference for a demanding user-facing task. Similar caution applies to Intellect/Imagination. Its item content includes imagination, reflection, and difficult vocabulary, which cannot replace an independent capability evaluation.

Five attempts provide limited evidence about variation, particularly when only three remain scorable. Native controls differ across configurations. Training exposure to the public questionnaire was not measured, so familiarity remains an unresolved alternative explanation. The same prompt can also invite different interpretations of what an AI assistant can meaningfully say about itself. Favorable self-presentation, item interpretation, response style, and generation behavior cannot be separated by this design. Reverse-keyed summaries alone do not test acquiescence or social desirability. The English-only, fixed-order study does not establish transfer across languages, contexts, or model updates, or a causal role for model size or alignment training.

Further validation requires independent behavioral evidence. Scenario-based choices [10], psychological interviews [9], or explicitly defined alternative constructs [11] offer different paths, but each needs its own evidence. A useful next study can hold the model set fixed, vary the self-description framing and item order, and compare the resulting profiles with independent behavioral tasks. The present records supply a transparent baseline for that work rather than a completed psychometric validation.

## 6. Conclusion

This study compares IPIP-50 self-ratings, trait coverage, and short-run variation in eleven configurations selected in October 2026. Five attempts per configuration yielded 54 interpretable response sets. For the first research question, the three complete profiles have higher coded Agreeableness, Conscientiousness, and Intellect/Imagination means than Extraversion, while their Emotional Stability means range from 3.90 to 5.00. Item-orientation summaries and the GLM-Astra decomposition relate these means to particular responses. The evidence supports those conditional comparisons, not a common personality across all eleven models.

For the second question, numeric agreement varies from 43.0% to 99.1% over model-specific item sets. The common-item check still finds variation and reverses two between-model orderings, showing why agreement depends on which items can be compared. Identical domain scores and ceiling values describe the observed attempts, not zero underlying variation or stability across prompts. For the third question, only 31 of 55 model-trait combinations qualify, and Luna has no reportable estimate. Trait-wise reporting preserves partial observations and exposes selection by answerability, but does not eliminate it.

Together, the findings characterize elicited self-description and answerability for these configurations. They do not establish prompt-invariant personality, human emotional capacities, or downstream usefulness. Validation against alternative wording and independent behavior is the next step, with coverage, response consistency, and trait interpretation evaluated separately. Such evidence is needed before questionnaire profiles can justify broader claims about LLM personality.

## Research Materials and Disclosure {-}

Companion package FC-1 is distributed with this manuscript. It includes text-readable Supplementary Tables S1-S3, the exact prompt, source-matched items and key, retained responses, configuration records, a data dictionary, and scripts for reproducing the current estimates and checks. Historical exploratory records are identified separately. This is direct distribution of the research materials; a public repository or persistent identifier has not been assigned.

AI assistance supported primary-source reading, data collection, coding, deterministic verification, and drafting. Model-generated reader critiques informed revisions; their numerical and source claims were checked against the retained evidence. Neither these critiques nor the software checks constitute independent human peer review. The distributed materials omit credentials and do not assert that the reported self-ratings have received behavioral validation.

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
