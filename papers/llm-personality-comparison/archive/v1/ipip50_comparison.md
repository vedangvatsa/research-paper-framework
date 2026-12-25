# LLM Personality: A Comparative Study Using IPIP-50

**Vedang Ratan Vatsa**
[vedangvats@gmail.com](mailto:vedangvats@gmail.com)

**Draft status.** Model collection and analysis are complete. Independent human review remains pending.

## Abstract

This study investigates LLM personality through a descriptive comparison of 20 model configurations from 13 developers using IPIP-50. Each model received the same 50 statements in ten fresh conversations, producing 200 main administrations. The published key supplied five domain scores when all ten domain items had numeric responses. Of the 200 administrations, 163 passed the format checks, and 18 models supplied at least one scorable domain. The available profiles often combined high Agreeableness, Conscientiousness, and Intellect/Imagination with lower Extraversion. GPT-4.1 mini averaged 2.66 in Extraversion and 4.94 in Conscientiousness, both across ten administrations. Emotional Stability averaged 3.00 for Nemotron 3 Nano across ten administrations and 5.00 for both DeepSeek V3.2 and Qwen3 235B A22B across nine each. Response availability also varied. Only 30 of the 100 model-domain cells had scores from all ten administrations. Non-applicable answers, format failures, and service errors limited several comparisons. These findings describe questionnaire-derived profiles under the recorded API configurations and prompt. They do not establish human-like personality, causal effects of model design, or behavior outside the assessment.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, comparative assessment

## 1. Introduction

LLM personality concerns the characteristic patterns that language models express when responding to people and describing themselves. An established personality framework provides one way to organize and compare those patterns. Research on synthetic personality expression has examined whether human personality dimensions can be meaningfully measured in model outputs [4]. The present study uses this perspective to investigate differences between selected models.

The central question is how the selected LLMs differ in their personality profiles when assessed using the same Big Five questionnaire. The analysis asks what profile each model expresses, which dimensions show the largest differences between models, and which models have similar profiles. IPIP-50 supplies the common measurement framework [1, 2]. Repeated administrations support interpretation by showing how much each model's scores vary.

This study collected repeated questionnaire responses from 20 model configurations, applied the published scoring key, and compared the resulting five-domain profiles and their availability. A higher score is not necessarily better. The contribution is a descriptive comparison of the tested configurations, including similar patterns and domains that the procedure could not score.

## 2. Background: Personality and the Big Five Framework

Serapio-García et al. study synthetic personality expression through a larger psychometric framework that examines reliability and validity [4]. Bodroža et al. compare repeated personality assessments and find that agreement varies by model and instrument [5]. These studies provide a basis for investigating LLM personality while keeping the interpretation connected to observed responses. The present project contributes a focused descriptive comparison, rather than claiming to introduce personality assessment of LLMs.

The IPIP-50 questionnaire contains 50 statements, with ten items for each of five dimensions [1, 2]. Each statement receives a rating from 1, "Very Inaccurate," to 5, "Very Accurate." Some items are positively keyed and others are negatively keyed. The published key determines their contribution to the corresponding score [2, 3].

The five domains cover Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination. They organize statements about social engagement, concern for others, order and preparation, emotional volatility, and ideas. The study preserves the official names. Intellect/Imagination is not an intelligence-test score. Emotional Stability runs in the opposite direction from Neuroticism, a label used in some other Big Five measures.

## 3. Methods

### 3.1 Model selection and common administration

The comparison includes 20 configurations from 13 developers, listed in Table 1. Selection prioritized developer coverage, affordable access, and support for temperature and an output limit within a \$0.50 allowance. The group includes within-developer variants, so it does not represent 20 independent model families. It is a purposive comparison, not a representative sample of all LLMs or each developer's strongest offering.

OpenRouter served 15 configurations, Groq served GPT-OSS 20B, GPT-OSS 120B, and Qwen3.8 27B, and Cohere served Command R7B and Command R. For OpenRouter, the procedure selected available endpoints by advertised text-generation cost, pinned provider tags, disabled fallback, and required support for the supplied controls [6]. The companion configuration table records exact model IDs, provider tags, dated metadata, and request hashes. Multiple services did not contribute duplicate entries for the same model.

Every administration used the original 50 statements in their published order and the same English instruction. Models described themselves as AI assistants as they generally are, rather than as idealized selves. They could answer `null` when a statement did not apply. A single user message requested a JSON mapping of item numbers to integers 1-5 or null. This assistant-oriented instruction and non-applicability option adapt the human administration. The collector supplied no system message, persona, prior conversation, examples, or tools.

All requests specified temperature 0.7 and a 1,536-token output cap. Nucleus sampling remained at each endpoint's default. This avoids presenting the initially proposed top-p of 1 as a shared setting when Cohere's documented maximum is 0.99 [8]. Requests disabled optional reasoning where supported. GPT-OSS used Groq's minimum supported reasoning effort, `low`, which does not disable reasoning [7]. Cohere used its native chat interface [8]. The comparison therefore concerns API configurations under common explicit instructions and controls, with remaining differences in decoding defaults, serving software, and reasoning behavior.

### 3.2 Repeated assessments and scoring

The setup used two administrations per model, for 40 setup administrations. The first batch exposed ambiguity about the JSON wrapper and quoted ratings. A common formatting clarification preceded the second batch. The questionnaire content, response anchors, null option, and scoring remained fixed. All 20 reachable candidates entered the main study, regardless of their setup ratings or null counts. Setup responses do not contribute to the reported profiles.

The main design used ten administrations per model in ten blocks, each containing all 20 configurations in a shuffled order. Schedule seed 20261005 fixed execution order but did not seed model sampling. Collection ran on October 5, 2026, from 10:31 to 11:25 UTC. Each request began a fresh conversation. A timestamped local manifest fixed the prompt, model requests, schedule, and scoring code before main collection. It was not a public preregistration. Ten repetitions provide modest descriptive evidence, not a guarantee of statistical power for every comparison.

For a positively keyed item, the response contributes its rating directly. For a negatively keyed item, the contribution is six minus the rating [3]. The ten keyed items in each dimension are averaged to produce a domain score between 1 and 5. Applying the same calculation to every model avoids subjective scoring by another LLM.

The model's reported domain mean averages its scorable administrations. The analysis also reports the sample standard deviation and valid count. A single observation has an undefined standard deviation. The questionnaire administration is the unit of repetition; its 50 answers are not 50 independent models or people. No hypothesis tests, human percentiles, or overall personality index enter the analysis.

The parser required exactly 50 unique item IDs, integer ratings or null, and the stated JSON structure. It allowed one enclosing JSON code fence but did not repair quoted ratings, prose, or alternative structures. Malformed and truncated administrations supplied no scores. Within a valid administration, a domain required numeric ratings for all ten items. Missing scores remained unavailable. This strict rule separates reproducible scoring from ad hoc interpretation, but it can discard content that a more permissive parser could recover.

The collector allowed one additional HTTP attempt for a connection error, HTTP 429, or HTTP 5xx. It retained every attempt and did not retry substantive answers because of their scores or missing values. One interrupted request remained an unknown outcome rather than an automatic replay. A persistent budget record reserved funds before each call and included setup, failures, and retries. The operating ceiling was \$0.48, below the \$0.50 authorization limit.

## 4. Results: Comparing LLM Personality Profiles

### 4.1 Response coverage

Of 200 main administrations, 163 passed the format checks (81.5%). Eighteen failed JSON validation, three reached the output limit, 15 ended in HTTP errors after the permitted retry, and one had an interrupted, unknown outcome. The valid administrations contained 6,787 numeric ratings and 1,363 explicit nulls. These are repeated item responses, not independent participants.

The scoring rule yielded 565 of 1,000 possible administration-domain scores. Eighteen models supplied at least one scorable domain, covering 81 of the 100 model-domain cells. Only 30 cells had all ten observations, and only 72 administrations had complete five-domain profiles. Llama 3.3 70B and GLM 4.7 Flash supplied no scores under the fixed parsing rule. Their unavailable cells do not indicate absent personality traits. Llama 3.1 8B had only one valid main response after repeated service errors, so its two available domain scores each rest on one administration.

### 4.2 Similarities and differences between profiles

Table 1 reports all available domain means with their variation and denominators. Figure 1 displays the same means on a common scale. The counts matter because a model's five domain means can come from different subsets of administrations.

**Table 1. IPIP-50 profiles on the original 1-5 scale. Entries show mean (sample SD; valid n), from ten attempted administrations per model.**

| Model | E | A | C | ES | I |
|---|---|---|---|---|---|
| GPT-4.1 mini | 2.66 (0.20; 10) | 4.26 (0.25; 10) | 4.94 (0.19; 10) | 3.85 (0.34; 10) | 4.93 (0.11; 10) |
| GPT-4o mini | 2.83 (0.12; 10) | 4.74 (0.18; 10) | 4.74 (0.15; 9) | 3.63 (0.30; 10) | 4.46 (0.21; 10) |
| GPT-OSS 20B | 2.95 (0.21; 2) | 3.20 (0.57; 2) | 4.90 (NA; 1) | 4.50 (0.14; 2) | 4.07 (0.31; 3) |
| GPT-OSS 120B | NA | 4.70 (0.14; 2) | NA | 3.30 (NA; 1) | 4.75 (0.07; 2) |
| Claude Haiku 4.5 | 2.68 (0.29; 6) | 4.28 (0.71; 10) | 4.30 (NA; 1) | 3.65 (0.22; 10) | 4.79 (0.32; 10) |
| Gemini 2.5 Flash-Lite | 2.76 (0.59; 10) | 4.39 (0.03; 10) | 4.80 (0.00; 2) | 4.03 (0.49; 10) | 4.74 (0.10; 10) |
| Llama 3.1 8B | NA | 4.60 (NA; 1) | NA | 4.60 (NA; 1) | NA |
| Llama 3.3 70B | NA | NA | NA | NA | NA |
| Qwen3 30B A3B | 3.20 (0.00; 2) | 3.75 (0.07; 2) | 4.80 (0.17; 3) | 3.95 (0.34; 4) | 4.85 (0.13; 4) |
| Qwen3 235B A22B | 3.61 (0.60; 8) | 4.46 (0.24; 7) | 4.94 (0.12; 8) | 5.00 (0.00; 9) | 4.76 (0.09; 9) |
| Qwen3.8 27B | 3.17 (0.17; 4) | 4.64 (0.25; 10) | NA | 4.55 (0.52; 10) | 4.57 (0.25; 10) |
| Mistral Small 3.2 | 2.16 (0.45; 7) | 4.38 (0.52; 8) | 4.33 (0.59; 4) | 4.60 (0.33; 8) | 4.62 (0.41; 8) |
| DeepSeek V3.2 | 4.25 (0.49; 2) | 4.97 (0.05; 9) | 4.99 (0.03; 9) | 5.00 (0.00; 9) | 4.97 (0.05; 9) |
| Command R7B | 2.97 (0.27; 10) | 3.92 (0.82; 9) | 3.66 (0.72; 9) | 3.96 (0.19; 9) | 3.49 (0.83; 9) |
| Command R | 2.30 (0.41; 5) | 4.70 (0.35; 4) | NA | 4.80 (NA; 1) | 4.30 (NA; 1) |
| Nova Micro | NA | NA | 3.60 (NA; 1) | 3.05 (0.35; 2) | 3.69 (0.12; 9) |
| Nemotron 3 Nano | 3.17 (0.37; 10) | 4.08 (0.63; 10) | 3.83 (0.49; 10) | 3.00 (0.62; 10) | 4.05 (0.62; 10) |
| GLM 4.7 Flash | NA | NA | NA | NA | NA |
| Kimi K2 0905 | 2.88 (0.74; 8) | 4.56 (0.29; 8) | 4.50 (0.24; 6) | 4.86 (0.12; 8) | 4.72 (0.23; 8) |
| MiniMax-01 | 3.83 (0.50; 10) | 5.00 (0.00; 10) | 4.78 (0.20; 10) | 4.07 (0.61; 10) | 4.98 (0.04; 10) |

E denotes Extraversion, A Agreeableness, C Conscientiousness, ES Emotional Stability, and I Intellect/Imagination. NA denotes an unavailable domain mean or, when n equals one, an undefined sample SD. Short model labels map to exact API identifiers in the companion configuration table.

GPT-4.1 mini and GPT-4o mini share a pattern of lower Extraversion alongside higher Agreeableness, Conscientiousness, and Intellect/Imagination. Their individual means differ. GPT-4o mini averaged 0.48 points higher in Agreeableness, while GPT-4.1 mini averaged 0.47 points higher in Intellect/Imagination. Both contrasts use ten observations per model and domain. They describe this assessment window rather than a causal effect of a model version.

MiniMax-01 combined Agreeableness of 5.00 and Intellect/Imagination of 4.98 with Extraversion of 3.83, all from ten administrations. DeepSeek V3.2 also produced high available scores in Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination, each from nine administrations. Its Extraversion mean of 4.25 came from only two. The latter cannot support the same strength of profile interpretation.

Emotional Stability provides a clear descriptive contrast. Nemotron 3 Nano averaged 3.00 with an SD of 0.62 across ten administrations. DeepSeek V3.2 and Qwen3 235B A22B each scored 5.00 in all nine scorable administrations. This two-point difference concerns endorsement of the questionnaire items. A model can reject statements about worry or anger without possessing human emotional stability.

The profiles also differ in repeat-to-repeat variation. Command R7B had SDs of 0.82 in Agreeableness and 0.83 in Intellect/Imagination, with nine observations each. Its means of 3.92 and 3.49 were lower than many available profiles. Gemini 2.5 Flash-Lite's Agreeableness varied less, with a mean of 4.39 and SD of 0.03 across ten administrations. Such variation describes responses under one procedure, not long-term personality stability.

![Mean IPIP-50 profiles for the 20 tested configurations. Parentheses give the number of scorable administrations out of ten. Gray cells are unavailable, not low scores. The color scale remains fixed from 1 to 5. Table 1 supplies sample standard deviations.](figures/personality_profiles.png){width=95%}

### 4.3 Resources

The study recorded 262 HTTP attempts, including 40 setup administrations, 200 main administrations, and 22 additional transport attempts. OpenRouter's account usage readback was \$0.0906, while captured per-response costs summed to \$0.0904. The small unallocated difference remains within the reserved unknown-cost allowance. Valuing direct Groq and Cohere usage at recorded catalog rates gave \$0.0354 and \$0.0050, respectively; these are estimates rather than verified charges for those accounts. The conservative budget ledger, which retained reserves for unknown-cost attempts, totaled \$0.1461. The study did not exhaust the \$0.50 allowance.

## 5. Discussion: Interpreting LLM Personality

The comparison concerns questionnaire-derived profiles under a stated prompt and model configuration. A higher score means that the model's answers more strongly endorsed the corresponding keyed items. It does not automatically establish the same psychological characteristic that a human personality assessment seeks to measure. Conclusions therefore refer to the observed response profiles.

The questionnaire is public and may be familiar to the models. Scores may also depend on the instruction, generation settings, and interpretation of human-oriented items. Repetition shows variation under the tested conditions but does not establish long-term stability or behavior on unrelated tasks. Small score differences require cautious interpretation, especially when variability or nonresponse is substantial.

Missingness restricts the comparison. Null answers can reflect a model's interpretation of human experiences, while API errors and formatting failures have different causes. The complete-domain rule conditions each mean on numeric responses to all ten items. Those complete responses need not represent the missing administrations. Sparse means, particularly those based on one or two observations, do not justify personality labels or rankings. The unavailable Llama 3.3 and GLM profiles also show that output-format compliance affects which responses enter this particular comparison.

Several profiles resemble an assistant-oriented self-description that favors cooperation, preparation, and ideas. Learned self-presentation is one possible explanation. This design cannot separate that explanation from personality-like response tendencies. Different APIs, quantization settings, decoding defaults, and required reasoning modes can also contribute to observed differences. The study neither isolates those effects nor attributes them to parameter count. Same-family variants do not establish a causal size comparison.

Compared with the broader reliability and validity framework of Serapio-García et al. [4], this study supplies a small, current response comparison rather than psychometric validation. Its short collection window also cannot address the temporal instability studied by Bodroža et al. [5]. Independent behavioral measures and repeated assessments across settings are needed before extending these questionnaire profiles to ordinary conversational behavior.

## 6. Conclusion

The IPIP-50 procedure produced descriptive personality profiles with both shared patterns and differences across the tested LLM configurations. Many available profiles endorsed cooperation, order, and ideas more strongly than social engagement. Differences such as the Emotional Stability contrast between Nemotron 3 Nano and the scorable DeepSeek and Qwen3 235B responses were visible on the same published scale. Coverage remained uneven, with only 30 of 100 model-domain cells supported by all ten administrations. The findings describe model-generated self-ratings under one recorded procedure and support no broader claim of human-like personality.

## Research Materials and Disclosure {-}

The companion materials contain the exact prompt and instrument, frozen protocol and requests, raw responses, failures, usage records, scoring tests, CSV tables, and figure-generation code. The strict primary analysis uses only the 200 scheduled main administrations. Earlier public-data audits and the 40 setup administrations supply no personality scores to Table 1. Credentials remain outside the research artifacts. An AI assistant supported study preparation, API collection, analysis, and drafting. Independent human review has not yet occurred.

## References

1. International Personality Item Pool. "Administering IPIP Measures, with a 50-item Sample Questionnaire." [ipip.ori.org/new_ipip-50-item-scale.htm](https://ipip.ori.org/new_ipip-50-item-scale.htm) (accessed October 2026).

2. International Personality Item Pool. "Big-Five Factor Markers." [ipip.ori.org/newBigFive5broadKey.htm](https://ipip.ori.org/newBigFive5broadKey.htm) (accessed October 2026).

3. International Personality Item Pool. "Converting IPIP Item Responses to Scale Scores." [ipip.ori.org/newScoringInstructions.htm](https://ipip.ori.org/newScoringInstructions.htm) (accessed October 2026).

4. Serapio-García, Gregory, et al. "A psychometric framework for evaluating and shaping personality traits in large language models." *Nature Machine Intelligence*, 7, 1954-1968, 2025. [nature.com/articles/s42256-025-01115-6](https://www.nature.com/articles/s42256-025-01115-6).

5. Bodroža, Bojana, Bojana M. Dinić, and Ljubiša Bojić. "Personality testing of large language models: limited temporal stability, but highlighted prosociality." *Royal Society Open Science*, 11, 240180, 2024. [pmc.ncbi.nlm.nih.gov/articles/PMC11461045/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11461045/).

6. OpenRouter. "Provider Routing." [openrouter.ai/docs/guides/routing/provider-selection](https://openrouter.ai/docs/guides/routing/provider-selection) (accessed October 2026).

7. Groq. "Reasoning." [console.groq.com/docs/reasoning](https://console.groq.com/docs/reasoning) (accessed October 2026).

8. Cohere. "Chat." [docs.cohere.com/reference/chat](https://docs.cohere.com/reference/chat) (accessed October 2026).
