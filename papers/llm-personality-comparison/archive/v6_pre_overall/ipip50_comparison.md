# LLM Personality: A Comparative Study Using IPIP-50

**Vedang Ratan Vatsa**
[vedangvats@gmail.com](mailto:vedangvats@gmail.com)

## Abstract

This study compares how eleven large language model (LLM) configurations answer the fifty-item International Personality Item Pool questionnaire (IPIP-50). The panel includes GPT-6 Astra, GPT-6 Luna, Claude Sonnet 5.5, Gemini 3.8 Flash, and GLM 5.3 Prime. Each model received five attempts under the same assistant-self instruction, producing 54 usable questionnaire responses from 55 attempts. Scores were reported only for traits with at least three complete assessments. Thirty-one of 55 model-trait combinations qualified, and three models had complete five-trait profiles. Within those three profiles, Agreeableness, Conscientiousness, and Intellect/Imagination means exceeded Extraversion, while Emotional Stability means ranged from 3.90 to 5.00 on the 1-5 scale. Agreement between repeated numeric answers ranged from 43.0% to 99.1%. Restricting the comparison to the same items changed two model-pair orderings. Many unanswered domains involved statements about human activities or experiences. These results show why personality comparisons need both scores and answer coverage. They describe self-ratings under one questionnaire procedure; their relation to behavior remains untested.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report, response coverage

## 1. Introduction

Language models can describe themselves as cooperative, organized, reserved, or imaginative. Personality questionnaires offer a common way to compare these descriptions. The difficulty is interpreting the answers. A rating may reflect an assistant's usual style, a learned convention, or a metaphorical reading of a human experience. A model may also mark a statement as inapplicable.

Earlier studies elicited personality-like profiles from language models [4, 5]. Other research found that answers depend on wording, response options, and testing occasion [6, 7]. Broader validation studies reported stronger results for some models and prompting conditions [8]. Together, these findings make a plausible profile the starting point for analysis, rather than evidence of a stable psychological trait.

This study compares eleven recent configurations using the same IPIP-50 questionnaire. It asks what patterns appear in their self-ratings, how answers vary across repeats, and how incomplete answers affect comparison. Reporting these three aspects together reveals differences that a table of mean scores alone can hide.

## 2. Related Work

This selective narrative review focuses on primary studies of questionnaire responses, measurement consistency, and alternative assessments. Table 1 summarizes their main differences.

### 2.1 Direct personality questionnaires

Miotto, Rossberg, and Kleinberg administered HEXACO-60 and the Human Values Scale to GPT-3 [4]. Some scores resembled human reference values, but several changed with generation temperature, and correlations among scores did not consistently match human data. Personality items were presented separately. The values study also tested prompts containing previous questions and answers, showing that response history was another part of the assessment procedure.

Jiang et al. introduced the Machine Personality Inventory (MPI), with 120-item and 1,000-item versions drawn from IPIP-derived and related Big Five material [5]. They also used personality prompts and vignette tests to examine whether models could express assigned traits. This addresses control over personality-like output as well as its measurement. The present study instead uses the published fifty-item inventory and asks models to describe themselves as assistants, without assigning a target personality.

IPIP-50 provides public item wording and a published scoring key [1, 2, 3]. Its five domains are Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination. Higher Emotional Stability broadly corresponds to lower Neuroticism. Intellect/Imagination covers vocabulary, ideas, and imagination, rather than performance on an intelligence test. These domain labels do not make scores interchangeable with other Big Five inventories.

### 2.2 Consistency and validity

Shu et al. converted material from 39 instruments into 693 yes/no questions and evaluated 17 models [6]. Changes to formatting, answer labels, option order, and negation could change the responses. Some models gave consistent positive answers across prompt variants yet performed poorly when a statement's meaning was reversed. Agreement alone can therefore conceal a response bias.

Bodroža et al. tested seven models twice, with a five-day gap for each model, using instruments including the 60-item Big Five Inventory-2 and HEXACO-100 [7]. GPT-3 and the other models were tested in different collection periods. Models were asked to pretend to be human. Agreement varied across models, instruments, and traits. Their temporal comparison differs from the short-run repeats used here, and their human-role framing may affect whether statements receive numeric answers.

Serapio-García et al. evaluated 18 models using the 300-item IPIP-NEO, the 44-item Big Five Inventory, and tests of reliability and validity [8]. Items were assessed separately while biographic descriptions, instructions, and response framing varied. Some larger and instruction-tuned models showed stronger evidence of reliable measurement and relationships with downstream responses. These findings can coexist with the cautionary studies because the instruments, models, and assessment procedures differ. Consistency within one procedure, agreement across measures, and prediction of behavior each require their own evidence.

### 2.3 Interviews and scenario-based tests

InCharacter evaluates fidelity to assigned characters through psychological interviews followed by LLM-based assessment [9]. Its benchmark covers 32 characters and 14 scales. Assessors convert interview responses into scale options or expert-style ratings, using human-perceived character labels as references. The target is role-playing fidelity, and the assessment adds a layer of model judgment.

TRAIT contains 8,000 hypothetical scenario questions derived from Big Five and Short Dark Triad material [10]. It tests choices in context and examines sensitivity to prompts, option order, and paraphrasing. These choices can differ from general self-ratings, although they are still responses to a test rather than observations of deployed behavior.

Ma et al.'s Core Sentiment Inventory takes a different approach, summarizing word associations as optimism, pessimism, and neutrality [11]. Neutrality includes inconsistent or reluctant responses as well as neutral ones. This preprint measures a different target from Big Five traits. The variety of approaches makes the elicitation task central to interpreting any personality score.

**Table 1. Approaches to measuring personality-related responses in language models.**

| Study | Instrument and design | Main focus |
|---|---|---|
| Miotto et al. [4] | Itemwise HEXACO and values questionnaires | Temperature and response history |
| Jiang et al. [5] | MPI, personality prompting, and vignettes | Measuring and inducing trait expression |
| Shu et al. [6] | Binary questions with format, option, and negation changes | Consistency under prompt changes |
| Bodroža et al. [7] | Human-role questionnaires on two occasions | Temporal agreement |
| Serapio-García et al. [8] | IPIP-NEO-300, BFI-44, and varied prompts | Reliability and several forms of validity |
| Wang et al. [9] | Interviews and LLM-based assessment | Fidelity to assigned characters |
| Lee et al. [10] | Big Five and Dark Triad scenario questions | Choices in hypothetical situations |
| Ma et al. [11] | Word-association inventory, preprint | Sentiment associations |
| Present study | Five repeats of the full IPIP-50 | Self-ratings, repeatability, and answer coverage |

## 3. Methods

### 3.1 Models and questionnaire

The study used a purposive panel of eleven configurations from eight developers, selected in October 2026 (Table 2). Twelve candidates were screened; Gemini 3.1 Pro could not be accessed for this study. All other candidates entered the comparison regardless of their setup scores or how many numeric answers they supplied.

Each model received five questionnaire attempts in fresh conversations. The schedule used five blocks, with model order shuffled within each block. The number of repeats was resource-limited. The questionnaire, settings, scoring rule, and reporting threshold were fixed before main collection. Setup responses and earlier exploratory data were excluded.

All fifty English statements appeared in the published sample order [1]. Models were asked to describe themselves as AI assistants as they generally are, rather than ideally, and could mark statements as not applicable. Ratings ran from 1, Very Inaccurate, to 5, Very Accurate. No fictional persona or previous answers were supplied. The exact prompt and model settings are in the supplement.

Generation controls differed across configurations. Each requested a 4,096-token output limit, with low or disabled reasoning where supported. Temperature and generation seeds were not specified. The comparisons therefore concern the tested configurations, including their settings.

### 3.2 Scoring and incomplete answers

A usable questionnaire response had to include an unambiguous rating or non-applicable mark for every item. The published key assigns items to five ten-item domains [2, 3]. Positive-keyed items keep their rating; negative-keyed items are scored as six minus the rating. A rating of one on a negative-keyed item therefore contributes five to its domain score.

A domain was scored only when all ten items had numeric answers. Its score is the keyed sum divided by ten, giving a 1-5 metric. This treats category steps as equally spaced for descriptive purposes. It does not calibrate psychological differences between traits.

Model-level means were reported separately for each domain with at least three complete assessments out of five. This majority rule retains partial profiles while withholding estimates based on only one or two assessments. It is a reporting threshold, not a reliability guarantee. Non-applicable answers were left unscored.

### 3.3 Comparing scores and repeated answers

For each reported trait, the analysis gives the mean, sample standard deviation (SD), observed range, and complete-assessment count. Panel summaries give equal weight to model means and show their median, 25th and 75th percentiles (Q1 and Q3), and range. Different traits can include different models. Supplementary Table S1 lists every reported estimate.

Numeric agreement is the fraction of repeated answer pairs that give the same rating. For an item with $n$ numeric answers, there are $n(n-1)/2$ such pairs. These fractions are averaged equally across items with at least two numeric answers. A separate measure records agreement on whether each item receives a number or a non-applicable mark. Failed questionnaire attempts are excluded from both measures. Neither measure is adjusted for chance agreement.

Exploratory checks compare agreement on the same items across models and repeat the trait summaries at reporting thresholds of two through five complete assessments. An item-by-item analysis also examines the largest observed Intellect/Imagination gap, between GLM 5.3 Prime and GPT-6 Astra. Each keyed item difference contributes one tenth of that domain gap.

## 4. Results

### 4.1 Which traits could be scored?

Fifty-four of 55 attempts produced usable questionnaire responses (98.2%). One Gemini 3.8 Flash attempt failed. Across the 2,700 returned item answers, 2,035 were numeric and 665 were marked not applicable (24.6%). These responses yielded 151 complete domain assessments.

Thirty-one of the 55 model-trait combinations met the reporting threshold. Only Gemini 3.5 Flash-Lite, Qwen3.8 Max Prime, and MiniMax M3 had complete five-trait profiles. GPT-6 Astra, GPT-6.1 Sol, and Grok 4.7 qualified only for Intellect/Imagination. Claude Sonnet 5.5 and Gemini 3.8 Flash qualified for Agreeableness, Emotional Stability, and Intellect/Imagination (Table 2).

GPT-6 Luna supplied only 36 numeric ratings out of 250 item answers. Four of its five responses marked every statement as not applicable. Its one complete Intellect/Imagination assessment was insufficient for a reported estimate.

Missing answers were concentrated on human activities. The statements about leaving belongings around and forgetting to put things back each received 34 non-applicable responses out of 54 (63.0%). The statement about talking to people at parties received 32 (59.3%). A single unanswered item can prevent a domain score even when its other nine items receive ratings.

**Table 2. Complete assessments out of five attempts. E = Extraversion; A = Agreeableness; C = Conscientiousness; ES = Emotional Stability; I = Intellect/Imagination. Counts of three or more qualify for reported scores. Zero means no complete assessment, not a low trait score.**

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

### 4.2 Patterns across the profiles

Among the three models with complete profiles, Agreeableness, Conscientiousness, and Intellect/Imagination means all exceeded Extraversion. This shared ordering did not make their profiles identical. Qwen3.8 Max Prime had higher Extraversion (3.20) than Gemini 3.5 Flash-Lite (2.44) and MiniMax M3 (2.38). Their Emotional Stability means were 4.46, 5.00, and 3.90, respectively. Each mean uses five assessments.

Table 3 summarizes the available estimates across the panel, and Figure 1 shows individual profiles. Emotional Stability had the widest range of model means, 1.10 points, while Agreeableness was more concentrated, with a range of 0.36. Variation across repeats was also uneven. The median within-model SD was 0.32 for Extraversion and 0.03 for Agreeableness. These summaries use the different model sets shown in the table.

**Table 3. Distribution of eligible model means. Q1 and Q3 are the 25th and 75th percentiles. Median SD summarizes variation across complete assessments within each model.**

| Domain | Models | Median | Q1-Q3 | Range of means | Median SD |
|---|---|---|---|---|---|
| Extraversion | 4 | 2.41 | 2.34-2.63 | 2.23-3.20 | 0.32 |
| Agreeableness | 6 | 4.45 | 4.36-4.50 | 4.30-4.66 | 0.03 |
| Conscientiousness | 4 | 4.56 | 4.37-4.69 | 4.15-4.72 | 0.17 |
| Emotional Stability | 7 | 4.55 | 4.24-4.85 | 3.90-5.00 | 0.05 |
| Intellect/Imagination | 10 | 4.46 | 4.37-4.52 | 4.18-4.90 | 0.09 |

![Four IPIP-50 domains. Points show means on the 1-5 scale; lines show observed ranges, not confidence intervals. Labels give means and complete-assessment counts out of five. Only traits with at least three assessments appear. Figure 2 shows Intellect/Imagination; Supplementary Table S1 gives all numerical values.](figures/modern/trait_profiles.png){width=98%}

The item wording helps explain the shared pattern. In the three complete profiles, positive-keyed Agreeableness items averaged 3.83-4.47, while reverse-keyed scores averaged 4.95-5.00. High Agreeableness therefore combined endorsement of positive descriptions with almost uniform rejection of negative ones. Extraversion was lower for both item types, with positive-keyed means of 2.08-3.16 and reverse-keyed means of 2.56-3.24. Its lower scores were not confined to one item orientation.

### 4.3 Differences between individual models

Claude Sonnet 5.5 scored 4.50 in Agreeableness, 4.70 in Emotional Stability, and 4.50 in Intellect/Imagination in all five assessments. GLM 5.3 Prime shared its Agreeableness mean of 4.50 but varied across repeats (SD = 0.14). GLM's other reported means were 4.15 in Conscientiousness, 4.03 in Emotional Stability, and 4.90 in Intellect/Imagination. A shared mean in one domain concealed differences elsewhere.

GPT-6 Astra and GPT-6.1 Sol could be compared only on Intellect/Imagination. Their means were 4.18 from five assessments and 4.37 from three, a difference of about 0.19 points. The two Gemini configurations had similar Agreeableness means (4.35 and 4.30) and both scored 5.00 in Emotional Stability. Their Intellect/Imagination means were 4.43 and 4.72, based on four and five assessments; the difference calculated before rounding was about 0.30 points.

The largest Intellect/Imagination gap was 0.72 points, between GLM 5.3 Prime and GPT-6 Astra (Figure 2). Both gave the vocabulary item a mean of 5.00. The difficult-words item contributed 0.16 points to the gap, while vivid imagination, quick understanding, reflection, and being full of ideas each contributed 0.10. Those five items accounted for 0.56 of the 0.72-point difference (77.8%). The contrast reflects how the models described these tendencies, including word choice, rather than measured task performance.

![Intellect/Imagination self-ratings on the 1-5 scale. Points show means, lines show observed ranges, and labels give means and complete-assessment counts out of five. The ranges are not confidence intervals. These are questionnaire scores, not intelligence scores.](figures/modern/intellect_profile.png){width=95%}

### 4.4 How consistent were the answers?

Numeric item agreement ranged from 43.0% for DeepSeek V4.1 Flash to 99.1% for Claude Sonnet 5.5, each over 47 items with repeated numeric answers. Astra had 90.8% agreement over 26 items, Qwen3.8 Max Prime 73.6% over fifty, and MiniMax M3 60.8% over fifty. The item sets differ, so these percentages are not directly equivalent model-wide measures.

Restricting the comparison to 25 shared items across ten configurations gave agreement from 44.3% to 100%. Two pairwise orderings reverse, both involving Gemini 3.8 Flash, relative to GPT-6.1 Sol and Gemini 3.5 Flash-Lite. Gemini 3.8 Flash changed from 88.9% on its own item set to 85.3% on the shared set; Flash-Lite changed from 86.0% to 86.4%. This shared set contains all ten Intellect/Imagination items but no Emotional Stability items. Its results therefore describe only part of the questionnaire (Supplementary Table S2).

Consistency about applicability was different from consistency of numeric ratings. Astra and Sonnet marked the same items as numeric or non-applicable across attempts. Luna's applicability agreement was 71.2%, reflecting its mixture of all-non-applicable and partly numeric responses. With no item rated numerically twice, Luna had no numeric agreement estimate.

Both Gemini configurations reached the Emotional Stability ceiling of 5.00 in every complete assessment, accounting for nine of 32 eligible domain assessments (28.1%). This left no observed variation in their domain scores. Reaching five requires rating the two positive items as five and the eight negative items as one; it is not an all-five response pattern.

### 4.5 How the reporting threshold affects comparison

At the main threshold of three complete assessments, Agreeableness means span 4.30-4.66. Allowing two assessments adds DeepSeek V4.1 Flash's mean of 3.10, expanding the range from 0.36 to 1.56 points. Requiring all five assessments removes GLM 5.3 Prime from Conscientiousness, narrowing that range from 0.57 to 0.28 and raising the median from 4.56 to 4.68.

The Emotional Stability and Intellect/Imagination ranges remain 1.10 and 0.72 points across the tested thresholds, although fewer models qualify at higher thresholds. Some contrasts persist, while others depend strongly on which models provide enough complete answers.

## 5. Discussion

The three complete profiles combined higher Agreeableness, Conscientiousness, and Intellect/Imagination self-ratings with lower Extraversion. Bodroža et al. also reported elevated Agreeableness and Conscientiousness for some models [7], but used human-role prompts and human norms. The resemblance concerns favorable questionnaire descriptions. It does not establish the same trait levels across studies or demonstrate cooperative behavior.

Coverage changes the substantive picture. Requiring a full profile retains only three of the eleven models. Reporting each trait separately preserves more observations, but the resulting means still describe attempts in which all ten items received numbers. The concentration of missing answers on belongings, parties, and emotional experience suggests that interpreting human-oriented wording is part of the measurement problem. A complete profile may reflect willingness to apply that wording to an AI assistant as well as a consistent pattern of ratings.

Repeatability also depends on the questions being compared. The common-item analysis reversed two pairwise orderings, and the Gemini ceiling scores concealed any finer differences within Emotional Stability. Shu et al.'s perturbation results [6] and Serapio-García et al.'s broader validation framework [8] show why repeated agreement is only one part of assessment. Consistent answers under a fixed prompt do not establish that a score predicts behavior.

The study is limited to a purposive panel, five attempts per model, one English questionnaire, and one item order. Generation settings differed across configurations, and prior exposure to the public questionnaire was not measured. These conditions leave self-presentation, wording interpretation, and generation behavior as competing explanations. The scores cannot isolate an effect of model size or training, and small differences are descriptive rather than evidence of practical importance.

A useful next test could keep the model panel fixed while varying item wording, order, and assistant-versus-human-role framing. Comparing the resulting profiles with scenario choices or interview responses [9, 10] could test whether the patterns extend beyond direct self-description. Such work needs to measure both agreement and coverage, since a change in which questions receive answers can itself change the comparison.

## 6. Conclusion

IPIP-50 produced 31 reportable trait estimates from eleven model configurations, but only three complete profiles. Those three shared higher Agreeableness, Conscientiousness, and Intellect/Imagination means than Extraversion, while differing in Emotional Stability. Item-level analysis showed that broad scores can combine different response patterns, even when two models share a domain mean.

Repeated answers varied in consistency, and the common-item comparison reverses two between-model orderings. Together with the coverage results, this shows why a single complete-looking personality profile can be misleading. The comparison depends on the ratings, how consistently they recur, and which statements receive numeric answers.

The findings describe self-ratings under a specific assistant-self instruction. Their value is as a baseline for testing whether these patterns persist under other wording and tasks. A stronger account of LLM personality requires that connection between questionnaire responses and behavior.

## Data and Disclosure {-}

The accompanying supplement provides the exact prompt, model settings, responses, full score tables, and analysis code. AI assistance was used for literature review, data collection, analysis, and writing.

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
