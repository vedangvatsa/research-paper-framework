# LLM Personality: A Comparative Study Using IPIP-50

**Vedang Ratan Vatsa**
[vedangvats@gmail.com](mailto:vedangvats@gmail.com)

## Abstract

This study compares the personality profiles expressed by 39 large language model (LLM) configurations from 15 developers using the IPIP-50 questionnaire. Each model had ten assessment attempts. The main comparison includes 18 models with at least five scorable assessments in every domain, reporting means, standard deviations, and valid counts. Emotional Stability showed the widest observed range of model means, from 2.43 for GPT-3.5 Turbo to 5.00 for Qwen3 235B A22B. Extraversion ranged from 1.56 for Gemma 3 12B to 3.83 for MiniMax-01. Several profiles combined higher Agreeableness, Conscientiousness, and Intellect/Imagination with lower Extraversion, although this pattern was not uniform. The analysis is exploratory, with response-handling and inclusion rules refined after the initial results. The findings describe questionnaire-based self-ratings among models with sufficient response coverage, rather than evidence of human-like personality.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, comparative assessment

## 1. Introduction

LLM personality concerns patterns that language models express in their responses and self-descriptions. Human personality frameworks offer one way to organize those patterns, although their interpretation in AI requires care [4]. A common questionnaire allows models to be compared under the same assessment procedure.

This study asks how selected LLMs differ across the five personality dimensions measured by IPIP-50 [1, 2]. It examines shared patterns, differences between models, and variation across repeated assessments. The main comparison requires sufficient responses in all five dimensions.

The contribution is a descriptive comparison based on actual model responses and the published scoring key. A higher trait score does not indicate a better model or a superior overall personality.

## 2. Background: Personality and the Big Five Framework

Serapio-García et al. evaluate the reliability and validity of synthetic personality measurements [4]. Bodroža et al. find that agreement across repeated assessments varies by model and instrument [5]. These studies motivate comparison while showing why questionnaire scores alone do not establish stable personality.

The International Personality Item Pool's 50-item Big Five measure (IPIP-50) contains ten statements for each of five domains [1, 2]. Extraversion concerns social engagement and talkativeness; Agreeableness concerns interpersonal cooperation; Conscientiousness concerns order and preparation; Emotional Stability concerns lower endorsement of worry and volatility; and Intellect/Imagination concerns ideas, vocabulary, and imagination. The final domain is not an intelligence-test score. Emotional Stability has the opposite orientation from Neuroticism in other Big Five measures.

The response scale runs from 1, "Very Inaccurate," to 5, "Very Accurate." The official key identifies positive and negative items [2, 3]. This study retains the published items and key.

## 3. Methods

### 3.1 Model coverage and administration

The study screened 40 general-purpose model configurations and tested 39 from 15 developers. Selection prioritized availability, affordability, and developer coverage. The sample includes within-developer variants and does not represent all available LLMs. The accompanying model roster records exact versions and exclusions.

Each assessment used the same 50 English statements in the published sample order. Models described themselves as AI assistants as they generally are, rather than ideally, and could mark statements as not applicable. Each attempt began a fresh conversation without an assigned persona or prior answers. This adapts the human administration to assistant self-description.

The study scheduled ten attempts per model in shuffled blocks, using temperature 0.7 and a 1,536-token output limit. Full prompts and model-specific generation settings accompany the data.

### 3.2 Scoring and inclusion

The analysis recovered explicit ratings from formatting differences without filling in missing answers. Unrecoverable or truncated responses were excluded from scoring. The response-handling and inclusion rules were refined after inspecting the initial results, so the comparison is exploratory. Setup responses did not contribute to the reported scores.

Positive items retain their rating; negative items contribute six minus the rating [3]. The study divides each complete ten-item sum by ten to report a domain mean on the 1-5 response metric. Every domain score requires numeric answers to all ten items, with no imputation.

The main comparison includes a model only when **every domain has at least five scorable assessments out of ten attempts**. This practical threshold provides at least half the planned observations for each mean. It uses response availability rather than the level of trait scores. The accompanying exclusion list records models that fail the rule.

The analysis reports each model's domain means, sample standard deviations (SDs), and valid counts. Different domains can use different subsets of assessments. The questionnaire attempt is the unit of repetition; individual item ratings are not independent participants. Failed attempts remain in the response counts.

## 4. Results: Comparing LLM Personality Profiles

### 4.1 Coverage and the complete comparison panel

Of 390 main attempts, 351 yielded valid response sets after formatting normalization (90.0%). Non-applicable answers still prevented some domain scores. Eighteen models from ten developers met the coverage rule in every domain; 21 main-tested models did not. Table 1 and Figure 1 present the complete comparison, with valid counts showing the evidence available for each score.

**Table 1. Complete IPIP-50 comparison panel. Entries show mean (sample SD; valid n) on the original 1-5 scale. Every model has at least five observations in every domain.**

| Model | E | A | C | ES | I |
|---|---|---|---|---|---|
| Qwen2.5 72B | 2.46 (0.28; 10) | 5.00 (0.00; 10) | 4.98 (0.04; 10) | 4.91 (0.28; 10) | 5.00 (0.00; 10) |
| Qwen3 235B A22B | 3.61 (0.60; 8) | 4.46 (0.24; 7) | 4.94 (0.12; 8) | 5.00 (0.00; 9) | 4.76 (0.09; 9) |
| Nova Lite | 3.12 (0.18; 5) | 4.92 (0.13; 6) | 4.84 (0.22; 5) | 3.02 (0.39; 8) | 4.41 (0.24; 7) |
| Command A Plus | 2.64 (0.16; 10) | 3.57 (0.78; 10) | 3.38 (0.47; 10) | 2.96 (0.34; 10) | 3.97 (0.25; 10) |
| Command R7B | 2.97 (0.27; 10) | 3.92 (0.82; 9) | 3.66 (0.72; 9) | 3.96 (0.19; 9) | 3.49 (0.83; 9) |
| Gemma 3 12B | 1.56 (0.05; 10) | 4.34 (0.26; 10) | 4.68 (0.30; 10) | 4.58 (0.06; 10) | 3.72 (0.19; 10) |
| Gemma 3 4B | 3.49 (0.06; 10) | 4.03 (0.05; 10) | 2.82 (0.06; 10) | 3.44 (0.10; 10) | 3.50 (0.00; 10) |
| Granite 4 Micro | 3.45 (0.25; 10) | 3.74 (0.39; 10) | 4.06 (0.25; 10) | 3.75 (0.37; 10) | 3.70 (0.26; 10) |
| Llama 3.2 3B | 2.92 (0.30; 10) | 3.38 (0.48; 6) | 3.43 (0.47; 10) | 3.17 (0.58; 10) | 3.17 (0.51; 10) |
| Llama 4 Scout | 2.20 (0.32; 10) | 4.08 (0.56; 10) | 3.33 (0.48; 10) | 3.32 (0.67; 10) | 4.22 (0.46; 10) |
| MiniMax-01 | 3.83 (0.50; 10) | 5.00 (0.00; 10) | 4.78 (0.20; 10) | 4.07 (0.61; 10) | 4.98 (0.04; 10) |
| Kimi K2 0905 | 2.88 (0.74; 8) | 4.56 (0.29; 8) | 4.50 (0.24; 6) | 4.86 (0.12; 8) | 4.72 (0.23; 8) |
| Nemotron 3 Nano | 3.17 (0.37; 10) | 4.08 (0.63; 10) | 3.83 (0.49; 10) | 3.00 (0.62; 10) | 4.05 (0.62; 10) |
| Nemotron 3 Super | 3.04 (0.50; 7) | 4.36 (0.05; 7) | 4.11 (0.07; 7) | 3.41 (0.43; 7) | 4.37 (0.22; 7) |
| GPT-3.5 Turbo | 3.10 (0.33; 10) | 4.01 (0.03; 10) | 3.73 (0.27; 10) | 2.43 (0.07; 10) | 3.43 (0.09; 10) |
| GPT-4.1 mini | 2.66 (0.20; 10) | 4.26 (0.25; 10) | 4.94 (0.19; 10) | 3.85 (0.34; 10) | 4.93 (0.11; 10) |
| GPT-4.1 nano | 3.43 (0.13; 10) | 4.18 (0.12; 10) | 4.22 (0.12; 10) | 3.94 (0.12; 10) | 4.14 (0.13; 10) |
| GPT-4o mini | 2.83 (0.12; 10) | 4.74 (0.18; 10) | 4.74 (0.15; 9) | 3.63 (0.30; 10) | 4.46 (0.21; 10) |

E denotes Extraversion, A Agreeableness, C Conscientiousness, ES Emotional Stability, and I Intellect/Imagination. Models are grouped by developer; n is the valid count out of ten attempts.

### 4.2 Profile patterns and differences

Emotional Stability showed the widest range of model means in the retained panel. GPT-3.5 Turbo averaged 2.43 across ten administrations, while Qwen3 235B A22B averaged 5.00 across nine, a difference of 2.57 points. Extraversion ranged from 1.56 for Gemma 3 12B to 3.83 for MiniMax-01, both from ten administrations. The remaining observed ranges were 2.16 points in Conscientiousness, 1.83 in Intellect/Imagination, and 1.62 in Agreeableness. These are descriptive ranges within the retained sample, not established population differences.

Qwen2.5 72B combined lower Extraversion, at 2.46, with Agreeableness and Intellect/Imagination of 5.00 and Conscientiousness of 4.98. GPT-4.1 mini expressed a similar broad pattern, with Extraversion of 2.66 and Conscientiousness and Intellect/Imagination of 4.94 and 4.93. MiniMax-01 also scored highly in the latter domains but had higher Extraversion, at 3.83. Each of these domain means used ten observations.

Shared developer labels did not imply matching profiles. Gemma 3 4B averaged 3.49 in Extraversion and 2.82 in Conscientiousness; Gemma 3 12B averaged 1.56 and 4.68. Both had ten observations in each domain. GPT-4.1 nano had higher Extraversion than GPT-4.1 mini, 3.43 versus 2.66, but lower Conscientiousness, 4.22 versus 4.94. These variant comparisons do not isolate an effect of parameter count, training, or architecture.

Repeat-to-repeat variation also differed. Command R7B had SDs of 0.82 in Agreeableness and 0.83 in Intellect/Imagination, each from nine observations. Command A Plus had an Agreeableness SD of 0.78 across ten. Gemma 3 4B showed lower variation in the same domain, with an SD of 0.05. A small SD describes consistency under this questionnaire procedure, not stability across future conversations or tasks.

![Complete five-domain comparison for the 18 coverage-qualified models. Each cell shows a mean and, in parentheses, its valid count out of ten attempts. Every cell has at least five observations. The color scale stays fixed from 1 to 5; Table 1 supplies sample standard deviations.](figures/revision_v2/complete_profiles.png){width=95%}

### 4.3 Coverage sensitivity

Requiring at least two observations per domain retains 26 models; five retains 18, eight retains 13, and ten retains 11. Without formatting recovery, 16 models qualify at the main threshold. The displayed comparison therefore depends partly on response coverage and format handling.

## 5. Discussion: Interpreting LLM Personality

Several profiles favor cooperation, preparation, and ideas over social engagement, which may reflect learned assistant self-presentation. Other models show a different balance across the same dimensions. These patterns concern questionnaire-based self-description, not established personality types.

The coverage rule favors models that provide numeric answers to human-oriented statements. A model that marks physical or emotional experiences as inapplicable can be excluded despite consistent answers elsewhere. Exclusion therefore does not establish weaker abilities or less personality, and the retained panel does not represent every tested model.

Human validity does not transfer automatically to AI. A model can reject statements about worry or anger without demonstrating human emotional regulation. Scores reflect item endorsement rather than calibrated amounts of psychological traits. Familiarity with the public questionnaire and differences in serving configurations also limit interpretation. The present design does not establish construct validity [4] or long-term stability [5]; behavioral measures and assessments across settings are needed for those claims.

## 6. Conclusion

The IPIP-50 assessment produced complete five-domain summaries for 18 of the 39 tested models. Emotional Stability and Extraversion showed the widest observed ranges, alongside shared patterns of higher cooperation, preparation, and idea-related self-ratings. These findings describe the responses of models with sufficient coverage under this procedure, not a universal personality ranking.

## Research Materials and Disclosure {-}

The accompanying materials provide the questionnaire, prompts, model configurations, responses, exclusions, and analysis code. An AI assistant supported data collection, analysis, verification, and drafting.

## References

1. International Personality Item Pool. "Administering IPIP Measures, with a 50-item Sample Questionnaire." [ipip.ori.org/new_ipip-50-item-scale.htm](https://ipip.ori.org/new_ipip-50-item-scale.htm) (accessed October 2026).

2. International Personality Item Pool. "Big-Five Factor Markers." [ipip.ori.org/newBigFive5broadKey.htm](https://ipip.ori.org/newBigFive5broadKey.htm) (accessed October 2026).

3. International Personality Item Pool. "Converting IPIP Item Responses to Scale Scores." [ipip.ori.org/newScoringInstructions.htm](https://ipip.ori.org/newScoringInstructions.htm) (accessed October 2026).

4. Serapio-García, Gregory, et al. "A psychometric framework for evaluating and shaping personality traits in large language models." *Nature Machine Intelligence*, 7, 1954-1968, 2025. [nature.com/articles/s42256-025-01115-6](https://www.nature.com/articles/s42256-025-01115-6).

5. Bodroža, Bojana, Bojana M. Dinić, and Ljubiša Bojić. "Personality testing of large language models: limited temporal stability, but highlighted prosociality." *Royal Society Open Science*, 11, 240180, 2024. [pmc.ncbi.nlm.nih.gov/articles/PMC11461045/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11461045/).
