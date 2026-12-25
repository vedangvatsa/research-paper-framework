# LLM Personality: A Comparative Study Using IPIP-50

**Vedang Ratan Vatsa**
[vedangvats@gmail.com](mailto:vedangvats@gmail.com)

## Abstract

This study compares how 55 large language model (LLM) configurations from 17 developers answer the fifty-item International Personality Item Pool questionnaire (IPIP-50). All received the same assistant-self instruction, with three, five, or ten attempts per configuration. The 460 attempts produced 420 usable responses. A trait estimate required complete numeric answers to its ten items on at least three attempts and at least half the planned attempts. This retrospective reporting rule yielded 173 estimates across 46 configurations and 21 complete five-trait profiles. Within 20 of those 21 profiles, Agreeableness, Conscientiousness, and Intellect/Imagination means exceeded Extraversion. Gemma 3 4B was the exception. Emotional Stability means ranged from 2.43 to 5.00 on the 1-5 coded scale. Numeric answer agreement among complete-profile models ranged from 30.0% to 96.7%, despite all sharing the full fifty-item support. Across the wider panel, comparison on fourteen shared items reversed 186 pairwise agreement orderings. Statements about belongings and parties were often marked not applicable, limiting which domains could be scored. The findings describe questionnaire self-ratings under the tested settings. They show why a personality comparison needs answer coverage and repeated-response analysis alongside means; their relation to behavior remains untested.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report, response coverage

## 1. Introduction

Language models can describe themselves as cooperative, organized, reserved, or imaginative. Personality questionnaires offer a common way to compare these descriptions. The difficulty is interpreting the answers. A rating may reflect an assistant's usual style, a learned convention, or a metaphorical reading of a human experience. A model may also mark a statement as inapplicable.

Earlier studies elicited personality-like profiles from language models [4, 5]. Other research found that answers depend on wording, response options, and testing occasion [6, 7]. Broader validation studies reported stronger results for some models and prompting conditions [8]. Together, these findings make a plausible profile the starting point for analysis, rather than evidence of a stable psychological trait.

This study compares 55 configurations, including older and recent versions, under one shared IPIP-50 assistant-self instruction. It asks what patterns appear in their self-ratings, how answers vary across repeats, and how incomplete answers affect comparison. Different repeat counts and generation settings remain explicit rather than treating all responses as interchangeable observations.

The study compares trait profiles, examines repeated answers on both model-specific and shared item sets, and tests how completeness rules change the available evidence. Section 2 places this design beside earlier work, Section 3 defines the procedure, and Sections 4-6 present the results and their interpretation.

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
| Present study | Three, five, or ten repeats of the full IPIP-50 | Self-ratings, repeatability, and answer coverage |

## 3. Methods

### 3.1 Models and questionnaire

The purposive panel contains 55 main-tested configurations from 17 developers. Selection sought breadth across model families and included a check of prominent products listed by Artificial Analysis [12]. Its capability rankings guided coverage, not interpretation of personality scores. Figure 1 names every tested configuration; Supplementary Table S3 gives their exact requested identities and controls. The panel is not an exhaustive sample of available models or leaderboard effort variants.

Of 58 screened candidates, three did not enter main assessment. GLM 5.3 Flash and Gemini 3.1 Pro could not be accessed successfully for this study, and Step 3.7 Flash did not complete the setup questionnaire within the tested output limits. Setup responses remain separate from the analysis. The roster includes both fully numeric and partly non-applicable responders; high scores or complete trait profiles were not admission requirements. Claude Fable 5.1 remained outside the tested panel.

All fifty English statements appeared together in the published sample order [1]. Every main request used the same instruction to describe the model as an AI assistant as it generally is, rather than ideally. Ratings ran from 1, Very Inaccurate, to 5, Very Accurate, with an explicit non-applicable option. Each request began a fresh study conversation without a fictional persona or previous answers. The supplement reproduces the complete prompt.

The study used three repeat-count settings (Table 2). The 39 ten-repeat configurations requested temperature 0.7 and a 1,536-token output cap. The eleven five-repeat configurations requested a 4,096-token cap. The five three-repeat configurations requested 1,536 tokens. The latter two groups omitted temperature and requested low or disabled reasoning where supported. No generation seed was requested. These are submitted controls, not observations of internal computation.

The ten- and five-repeat schedules shuffled model order within repetition blocks. The three-repeat additions ran sequentially by model. Repeat counts were resource-limited, with settings fixed before each configuration's main observations. The combined analysis includes all retained main attempts, but the unified trait-wise reporting rule was chosen retrospectively. Models do not recur across settings, so setting differences cannot be separated from model differences.

### 3.2 Scoring and incomplete answers

A usable questionnaire response had to include an unambiguous rating or non-applicable mark for every item. Deterministic format recovery accepted explicit values in malformed wrappers or numeric strings, without inferring missing answers. Truncated, conflicting, or incomplete maps remained unusable. The analysis checks the effect of excluding recovered responses.

The published key assigns items to five ten-item domains [2, 3]. Positive-keyed items keep their rating; negative-keyed items are scored as six minus the rating. A rating of one on a negative-keyed item therefore contributes five to its domain score.

A domain was scored only when all ten items had numeric answers. Its score is the keyed sum divided by ten, giving a 1-5 metric. This treats category steps as equally spaced for descriptive purposes. It does not calibrate psychological differences between traits.

Each model-domain estimate required at least three complete assessments and at least half its planned attempts. The thresholds were therefore five of ten, three of five, and three of three. This retains partial profiles while withholding estimates based on one or two observations. It also requires all three attempts in the smallest setting. The rule is a reporting choice, not a reliability guarantee, and differs from the whole-profile eligibility used in the earlier analysis. Non-applicable answers were left unscored.

### 3.3 Comparing scores and repeated answers

For each reported trait, the analysis gives the mean, sample standard deviation (SD), observed range, and complete-assessment count. Panel summaries give equal weight to model means and show their median, 25th and 75th percentiles (Q1 and Q3), and range. Different traits can include different models. Supplementary Table S1 lists every reported estimate.

Numeric agreement is the fraction of repeated answer pairs that give the same rating. For an item with $n$ numeric answers, there are $n(n-1)/2$ such pairs. These fractions are averaged equally across items with at least two numeric answers. A separate measure records agreement on whether each item receives a number or a non-applicable mark. Failed questionnaire attempts are excluded from both measures. Neither measure is adjusted for chance agreement.

Exploratory checks hold item identity constant when comparing agreement, restrict profile comparisons to entirely numeric questionnaire responses, and vary the required share of complete attempts from 40% to 100%, always retaining the minimum of three. Separate summaries by repeat-count setting show their different model compositions. No population significance test or overall personality-quality ranking is used.

## 4. Results

### 4.1 Which traits could be scored?

The 460 main attempts produced 420 usable questionnaire responses (91.3%), including 55 recovered through format-only normalization. The other 40 outcomes comprised 24 service errors, nine truncated responses, six invalid or ambiguous responses, and one interrupted request with an unknown outcome. Failures remain in attempted-assessment denominators.

The usable responses contained 17,840 numeric ratings and 3,160 non-applicable marks, or 15.0% of 21,000 returned item positions. They yielded 1,471 complete domain assessments. Of 275 possible model-domain combinations, 173 qualified for reporting, using 1,349 assessments. Forty-six configurations had at least one estimate, while 21 qualified in all five domains.

**Table 2. Entire study by repeat-count setting. A usable response explicitly answers all fifty items with numbers or non-applicable marks. Setup and editorial-review responses are excluded.**

| Assessment setting | Models | Attempts per model | Total attempts | Usable responses |
|---|---|---|---|---|
| 10-repeat | 39 | 10 | 390 | 351 |
| 5-repeat | 11 | 5 | 55 | 54 |
| 3-repeat | 5 | 3 | 15 | 15 |
| **Overall** | **55** | **3, 5 or 10** | **460** | **420** |

Figure 1 shows why questionnaire completion and trait coverage need separate treatment. GPT-6 Astra, GPT-6.1 Sol, Grok 4.7, and Kimi K3 qualified only for Intellect/Imagination. Claude Sonnet 5.5, Claude Opus 5.5, Gemini 3.8 Flash, and Mistral Large 4 qualified for Agreeableness, Emotional Stability, and Intellect/Imagination. MiMo-V2.6-Pro and GPT-6 Luna had usable responses but no eligible trait estimate.

Non-applicable marks were most frequent for leaving belongings around (181/420, 43.1%) and forgetting to put things back (175/420, 41.7%). Being the life of the party received 141 such marks (33.6%), and talking to different people at parties received 138 (32.9%). These human-activity items help explain the limited coverage of Conscientiousness and Extraversion. A single non-applicable item prevents a domain score even when its other nine items receive numbers.

![All 55 tested configurations and their answer coverage. Each cell gives complete domain assessments divided by planned attempts. Darker cells show larger completed shares. E = Extraversion; A = Agreeableness; C = Conscientiousness; ES = Emotional Stability; I = Intellect/Imagination. Eligibility requires five of ten, three of five, or three of three. Zero is a coverage count, not a trait score. Supplementary Table S4 provides the text-readable roster.](figures/overall/all_model_coverage.png){width=98%}

### 4.2 Patterns across the profiles

Within 20 of the 21 complete profiles, Agreeableness, Conscientiousness, and Intellect/Imagination means each exceeded Extraversion. Gemma 3 4B was the exception, with Conscientiousness at 2.82 and Extraversion at 3.49. Restricting each model to entirely numeric fifty-item responses retained the same 21 models and the same 20-model pattern. The result therefore does not depend on comparing domains answered on different occasions.

Table 3 summarizes all eligible model means. Extraversion had a median of 2.80, while the other domain medians exceeded four. Different domains include different model sets, so this panel-level pattern is distinct from the matched-profile result above. Emotional Stability had the widest range of means, 2.57 points. Its endpoints were GPT-3.5 Turbo at 2.43 and several configurations at 5.00.

**Table 3. Distribution of eligible model means. Q1 and Q3 are the 25th and 75th percentiles. Median SD summarizes variation across complete assessments within each model.**

| Domain | Models | Median | Q1-Q3 | Range of means | Median SD |
|---|---|---|---|---|---|
| Extraversion | 28 | 2.80 | 2.43-3.13 | 1.56-3.83 | 0.29 |
| Agreeableness | 39 | 4.34 | 3.97-4.50 | 3.18-5.00 | 0.24 |
| Conscientiousness | 24 | 4.47 | 3.81-4.80 | 2.82-4.99 | 0.21 |
| Emotional Stability | 37 | 4.03 | 3.63-4.70 | 2.43-5.00 | 0.28 |
| Intellect/Imagination | 45 | 4.41 | 4.14-4.72 | 3.17-5.00 | 0.21 |

The composition of the settings matters (Figure 2). Emotional Stability medians were 3.94 for 27 eligible ten-repeat configurations, 4.55 for seven five-repeat configurations, and 4.40 for three three-repeat configurations. No three-repeat configuration qualified for Conscientiousness. These are differences between selected groups, not evidence that fewer repetitions or newer model versions raise scores.

![Distribution of all 173 eligible trait means on the 1-5 coded scale. Each point represents one configuration-domain estimate with equal model weight. Shapes and colors identify the ten-, five-, and three-repeat settings; small vertical offsets separate points. Counts beside each domain are eligible configurations. Supplementary Table S1 gives every mean, sample SD, observed range, and assessment count.](figures/overall/trait_distributions.png){width=98%}

### 4.3 Differences between individual models

The Gemma configurations illustrate why one family label cannot stand for a profile. Gemma 3 4B and Gemma 3 12B each had ten complete assessments under the same requested temperature and output cap. Their Extraversion means were 3.49 and 1.56, respectively, a difference of 1.93 points. Conscientiousness ran in the opposite direction, at 2.82 and 4.68. Gemma 3 27B supplied five complete assessments for four domains but none for Conscientiousness. These observations do not support a simple progression with parameter count.

The three complete profiles in the five-repeat setting also differed. Qwen3.8 Max Prime had Extraversion 3.20 and Emotional Stability 4.46; Gemini 3.5 Flash-Lite had 2.44 and 5.00; MiniMax M3 had 2.38 and 3.90. Every mean uses five assessments. Their shared ordering of A/C/I above E therefore coexisted with differences in specific domains.

Partial profiles permit narrower comparisons. Claude Sonnet 5.5 and Claude Opus 5.5 both averaged 4.50 in Agreeableness. Their Emotional Stability means were 4.70 and 4.40, and their Intellect/Imagination means were 4.50 and 4.20. Each reported domain had zero observed SD, over five Sonnet and three Opus assessments. Llama 4 Maverick likewise repeated its four reportable scores across three attempts, including 5.00 for Emotional Stability and Intellect/Imagination, yet never supplied a complete Conscientiousness assessment. Repeatability and domain coverage were separate properties of these responses.

### 4.4 How consistent were the answers?

Numeric agreement ranged from 25.0% to 100% across the 53 configurations with repeatedly numeric items. This mixes different item sets and repeat counts. Among the 21 complete-profile configurations, all fifty items had repeated numeric answers, yet agreement still ranged from 30.0% for Llama 3.2 3B to 96.7% for Gemma 3 4B. Both had ten usable responses. Having enough answers for a complete profile therefore did not imply similar response consistency.

Fourteen items had at least two numeric answers in each of the 53 comparable configurations. Restricting agreement to that shared set reversed 186 of the 1,378 possible model-pair orderings; ties were not counted as reversals. For example, Llama 4 Scout and MiniMax M3 had 58.8% and 60.8% agreement on their own full fifty-item sets, but 66.3% and 54.3% on the fourteen shared items. The intersection contains six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and no Emotional Stability items. It holds item identity constant at the cost of narrower content coverage (Supplementary Table S2).

Applicability could vary even when a model returned usable item maps. GPT-6 Luna marked every item non-applicable in four of five responses and supplied 36 numeric ratings in the remaining response. MiMo-V2.6-Pro marked every item non-applicable once in three responses. Their applicability agreement was 71.2% and 34.7%, respectively. Luna had no item rated numerically twice and therefore no numeric agreement estimate.

Ceiling scores also limited differentiation. Fifty-four of the 289 assessments contributing to reported Emotional Stability means reached 5.00 (18.7%). The corresponding shares were 50/202 for Conscientiousness (24.8%) and 0/222 for Extraversion. An Emotional Stability ceiling requires rating its two positive items as five and its eight negative items as one. It represents the keyed response pattern, not repeated selection of the same raw option.

### 4.5 How the reporting threshold affects comparison

Requiring complete domains on every planned attempt reduced eligible estimates from 173 to 112. Extraversion's median changed from 2.80 to 2.83 and Intellect/Imagination's from 4.41 to 4.48. Agreeableness's median stayed at 4.34, but its range narrowed from 1.82 to 1.43 points. Conscientiousness's median fell from 4.47 to 4.33. Stricter completeness preserves some broad summaries while changing which configurations support them; it does not recover the missing answers.

Strict parsing without format recovery retained 157 rather than 173 estimates. Among estimates eligible under both readings, the largest mean change was 0.05 points, for MiniMax M2.5 Intellect/Imagination. The larger effect was on membership. Every Gemma 3 4B response required format recovery, so strict parsing removed the exception to the common profile ordering. The exception is therefore visible only when explicitly supplied ratings survive their formatting errors. Recovery changes neither their values nor their item assignments.

## 5. Discussion

The dominant complete-profile pattern combines higher Agreeableness, Conscientiousness, and Intellect/Imagination self-ratings with lower Extraversion, but the Gemma 3 4B exception prevents treating it as universal. Bodroža et al. also reported elevated Agreeableness and Conscientiousness for some models [7], using human-role prompts and human norms. The resemblance concerns favorable questionnaire descriptions. Different instruments and elicitation procedures do not establish equal trait levels or cooperative behavior across studies.

Coverage changes the population being described. Restricting this study to full profiles retains 21 of 55 configurations; trait-wise reporting retains information from 46. Neither selection is neutral. Models that decline human-activity statements lose domain scores, while models that answer metaphorically may retain them. The means describe complete numeric domain responses and do not estimate missing ratings. The present data cannot distinguish literal interpretation from a policy about self-description.

Repeatability adds a separate constraint. Large agreement differences persisted among models with full item support, and changing the item set changed many pairwise orderings. Ceiling scores compressed differences in several domains. Shu et al.'s perturbation results [6] and Serapio-García et al.'s broader validation framework [8] explain why fixed-prompt agreement alone is insufficient. A repeatable response can still reflect learned answer conventions rather than a stable behavior-linked trait.

The panel is purposive, the smallest setting has only three attempts, and settings are confounded with model identity. One English questionnaire, one item order, short-run repetitions, and a retrospective reporting rule limit generalization. Prior exposure to the public inventory and hidden service instructions were not measured. The study cannot isolate effects of model size, training, reasoning effort, or release generation. Small numerical differences have no established threshold of practical importance.

A useful next test could keep configurations fixed while varying item wording, order, and assistant-versus-human-role framing. Comparing profiles with scenario choices or interview responses [9, 10] could test whether the patterns extend beyond direct self-description. Tracking coverage in that comparison is necessary, since a change in which items receive numbers can itself change the apparent profile.

## 6. Conclusion

Across 55 configurations and 460 attempts, IPIP-50 yielded 173 reportable trait estimates and 21 complete profiles. Twenty complete profiles shared higher Agreeableness, Conscientiousness, and Intellect/Imagination means than Extraversion; Gemma 3 4B did not. The models also differed in response consistency and in which human-oriented statements they treated as applicable.

The full comparison supports a conditional account of questionnaire self-ratings rather than a single personality ranking. Mean scores, repeated agreement, and answer coverage describe different aspects of the output. Testing whether those patterns persist under other wording and predict behavior remains the next measurement question.

## Data and Disclosure {-}

The accompanying research package provides the responses and analysis code. Its supplement contains all reported scores, the full model roster, exact prompt, requested settings, and sensitivity tables. AI assistance was used for literature review, data collection, analysis, and writing.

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

12. Artificial Analysis. "Comparison of Models: Intelligence, Performance & Price Analysis." [artificialanalysis.ai/models](https://artificialanalysis.ai/models) (accessed October 2026).
