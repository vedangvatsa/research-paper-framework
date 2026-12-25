# A Comparison of LLM Personality Profiles

**Vedang Ratan Vatsa**  
[veda.ng](https://veda.ng)

## Abstract

This study compares personality self-ratings from 55 large language model (LLM) configurations through repeated assessments with the fifty-item International Personality Item Pool questionnaire (IPIP-50). Twenty of the 22 complete profiles had higher Agreeableness, Conscientiousness, and Intellect/Imagination scores than Extraversion. However, raw repeatability masked chance agreement and scale-range anomalies, missing answers excluded most recent configurations from complete profiles, and several between-model orderings reversed across recorded response groups.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report

## 1. Introduction

Large language models (LLMs) routinely describe themselves as cooperative, organized, reserved, or imaginative when prompted with personality questionnaires. In this paper, a personality profile refers strictly to the coded scores elicited by one fixed instruction. These self-ratings do not prove underlying psychological traits, human equivalence, or deployed behavior; they may reflect assistant style, safety tuning, or learned conventions.

Prior work elicits personality-like scores from language models [4, 5], yet also shows that answers shift with wording, option order, temperature, and testing occasion [6, 7, 8]. Most published comparisons evaluate small model panels under narrow assumptions about missing answers, response formatting, and repeatability. Treating an unadjusted score average as a stable property hides whether models actually answered every item, repeated consistently above chance, or differed by more than their own sampling variation.

This study contributes three things. First, it presents an auditable comparison of 55 distinct configurations from 17 developers using one assistant-self IPIP-50 prompt, keeping failed calls, explicit non-applicable marks, and format-recovered replies transparently visible. Second, it evaluates robustness through chance-corrected agreement, keying-balance checks, ordinal category-spacing tests, exhaustive three-score pair comparisons, and hypothetical missing-answer bounds. Third, it documents where current public API evaluations break down, including cohort skew, unrequested temperature defaults, and response-range anomalies, to guide cleaner measurement designs.

## 2. Methods

### 2.1 Models and prompt

The panel covers 55 configurations from 17 developers, guided by breadth across families and the Artificial Analysis public catalog [12] rather than score expectations. Screening covered 58 candidates; GLM 5.3 Flash, Gemini 3.1 Pro, and Step 3.7 Flash failed setup checks and remain outside the main comparison. Claude Fable 5.1 remained outside screening. All identifiers refer to requested API labels rather than independently inspected weights.

Every main request presents all 50 English IPIP-50 statements together in published order [1], which strictly cycles Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination every five items. Each fresh conversation asks the model to describe itself as an AI assistant as it generally is, rather than ideally, using ratings from 1 (Very Inaccurate) to 5 (Very Accurate) plus an explicit `null` option for non-applicable items.

The study spans three repeat-count settings (Table 1). The 39 ten-repeat configurations request temperature 0.7, a 1,536-token output cap, and prompt-only JSON formatting. The eleven five-repeat configurations omit temperature, request a 4,096-token cap, use structured JSON mode (`json_object` or `application/json`), and set low or disabled reasoning where supported; GPT-6 Astra and GPT-6.1 Sol also requested the OpenAI `flex` service tier. The five three-repeat configurations omit temperature, request 1,536 tokens, and use `json_object` mode. No generation seed is requested.

**Table 1. Main comparison by repeat-count setting. A usable response answers all 50 items with ratings or explicit non-applicable marks. Setup responses are excluded.**

| Assessment setting | Models | Attempts per model | Total attempts | Usable responses | Prompt or JSON mode |
|---|---|---|---|---|---|
| 10-repeat | 39 | 10 | 390 | 353 | Prompt only |
| 5-repeat | 11 | 5 | 55 | 54 | JSON mode |
| 3-repeat | 5 | 3 | 15 | 15 | JSON mode |
| **Overall** | **55** | **3, 5, or 10** | **460** | **422** | **Mixed** |

The ten- and five-repeat schedules shuffle model order within repetition blocks, whereas the three-repeat additions run sequentially by model. Repeat counts reflect resource limits rather than prespecified precision targets. All 45 routed configurations via OpenRouter requested one provider tag with fallback disabled; Supplementary Table S14 lists every returned provider label and collection window (October 5 to 7, 2026). Because models do not repeat across settings, setting differences remain confounded with model identity.

### 2.2 Scoring and coverage

A usable response supplies an unambiguous 1 to 5 rating or `null` for every item. Deterministic offline recovery accepts explicit supplied values inside fences, surrounding prose, bare maps, numeric strings, or quoted nulls, without inferring missing values. It also closes one omitted final brace when a normally finished bare map contains all 50 unique item IDs and valid values. Missing items, out-of-range ratings, and token-limited outputs remain unusable.

The published IPIP-50 key assigns ten items per domain [2, 3], scoring positive-keyed items directly and negative-keyed items as six minus the rating. Crucially, keying is unbalanced across domains: Extraversion has 5 positive and 5 negative items, Agreeableness 6 and 4, Conscientiousness 6 and 4, Emotional Stability 2 and 8, and Intellect/Imagination 7 and 3. Agreeing with statements therefore pushes Intellect/Imagination upward while depressing Emotional Stability, whereas strongly rejecting negative wording pushes Emotional Stability toward 5.00.

A domain receives a score only when all ten items are numeric, computed as the keyed mean on the 1 to 5 scale. This descriptive metric assumes equal spacing between adjacent categories and is not human-normed. A reportable configuration-domain estimate requires at least three complete assessments and at least half the planned attempts (5 of 10, 3 of 5, or 3 of 3). This threshold is a retrospective reporting choice rather than a reliability guarantee.

### 2.3 Agreement and sensitivity

Each configuration serves as the comparison unit, with items and repeats nested underneath. Panel summaries weight configurations equally and report medians, quartiles (Q1 and Q3), and observed ranges. Raw numeric agreement averages the fraction of identical unordered answer pairs across items rated numerically at least twice. Because raw agreement ignores base rates, we also compute each model's marginal chance baseline $P_e = \sum_{k=1}^{5} p_k^2$ and approximate chance-corrected agreement $\kappa = (P_o - P_e)/(1 - P_e)$.

Applicability agreement applies the same pair calculation to numeric-versus-null status across all 50 items. Exploratory checks hold item identity constant across a 14-item shared intersection, restrict profile comparisons to entirely numeric questionnaires, and vary the coverage threshold from 40% to 100% (minimum three).

Three further sensitivity checks test robustness. First, exhaustive three-score stability compares every three-assessment subset mean of one model against every three-assessment mean of another within the same repeat setting, recording the fraction preserving the full-sample ordering (95% descriptive cutoff; ties remain in the denominator). Second, ordinal dominance checks whether Agreeableness, Conscientiousness, and Intellect/Imagination exceed Extraversion under every strictly increasing recoding of observed keyed categories. Third, missing-answer bounds assign each unknown position (separating explicit `null` marks from failed/invalid slots) a hypothetical value from 1 to 5 across all planned attempts.

## 3. Results

### 3.1 Coverage and failures

The 460 main attempts yield 422 usable responses (91.7%), including 57 requiring format recovery. The 38 excluded outcomes comprise 23 rate-limit rejections (HTTP 429), one service error (HTTP 503), nine token-limited outputs, four invalid Llama 3.2 1B maps (three omitting item 2, one out of range), and one interrupted DeepSeek V3.2 request without a saved reply. Across all 23,000 scheduled item positions, 17,940 (78.0%) are numeric, 3,160 (13.7%) are explicit `null` marks, and 1,900 (8.3%) belong to excluded attempts.

Explicit `null` marks make up 15.0% of the 21,100 returned item positions, weighting responses rather than models. Non-applicability concentrates in physical and social statements (Figure 1a): leaving belongings around (181/422, 42.9%), forgetting to put things back (175/422, 41.5%), being the life of the party (141/422, 33.4%), and talking to people at parties (138/422, 32.7%). All five Claude Sonnet 5.5 responses marked the two belongings items and talking at parties as `null`, preventing Conscientiousness and Extraversion scores.

Trait eligibility yields 178 reported estimates (using 1,377 of 1,481 complete domain scores) across 47 configurations, with 22 complete five-trait profiles (40.0% of the panel). Complete profiles skew heavily by cohort: 19 of 39 ten-repeat configurations (48.7%, 13.5% null share) qualify, compared with only 3 of 11 five-repeat configurations (27.3%, 24.6% null share) and 0 of 5 three-repeat configurations (0.0%, 15.6% null share). Recent models such as GPT-6 Astra, GPT-6.1 Sol, Grok 4.7, and Kimi K3 qualify only for Intellect/Imagination.

![Item-level non-applicability and hypothetical missing-answer bounds. Panel (a) shows the ten statements most frequently marked null across 422 usable responses; physical and social items dominate, with bar colors indicating Conscientiousness (blue), Extraversion (terracotta), and Emotional Stability (indigo). Panel (b) shows 1 to 5 completion-bound intervals across all planned slots for four illustrative configurations: Kimi K3 (resolved above E), Claude Opus 5.5 (E and C overlap), Claude Sonnet 5.5 (C misses E's upper bound by 0.02), and Gemma 3 4B (observed C below E). Dots denote zero-width intervals with no missing positions.](figures/overall/item_nulls_and_bounds.pdf){width=98%}

### 3.2 Profile patterns

Twenty of the 22 complete profiles place Agreeableness, Conscientiousness, and Intellect/Imagination means above Extraversion. The two exceptions are Gemma 3 4B (Conscientiousness 2.82 vs. Extraversion 3.49) and Llama 3.2 1B (3.15 vs. 3.26). The same 20-model pattern holds when restricting to entirely numeric questionnaires, confirming that cross-occasion differences do not drive it.

Under ordinal dominance across all strictly increasing recodings of keyed categories, 18 of 22 complete profiles preserve all three comparisons. Four configurations fail at least one contrast (six contrasts total): Gemma 3 4B fails Conscientiousness and Intellect/Imagination (3.50 vs. 3.49, margin $-0.10$ at cut 3), Llama 3.2 1B fails Conscientiousness, Command A Plus fails Agreeableness and Conscientiousness (margins $-0.14$ and $-0.08$ at cut 1), and Granite 4 Micro fails Agreeableness (margin $-0.07$ at cut 1).

Table 2 summarizes eligible means across each domain. Extraversion has a median of 2.83, whereas the other four medians exceed 4.00. These cross-domain medians include different model sets. Ceiling scores of 5.00 appear across 0/227 (0.0%) Extraversion assessments, 36/301 (12.0%) Agreeableness, 50/208 (24.0%) Conscientiousness, 54/295 (18.3%) Emotional Stability, and 49/346 (14.2%) Intellect/Imagination. Nine eligible model-domain means equal exactly 5.00.

**Table 2. Distribution of eligible model means on the 1 to 5 coded scale. Q1 and Q3 are the 25th and 75th percentiles. Median SD summarizes variation across complete assessments within each configuration.**

| Domain | Models | Keying (+ / -) | Median | Q1 to Q3 | Range | Median SD | Ceiling (5.00) |
|---|---|---|---|---|---|---|---|
| Extraversion | 29 | 5 / 5 | 2.83 | 2.44 to 3.17 | 1.56 to 3.83 | 0.29 | 0.0% |
| Agreeableness | 40 | 6 / 4 | 4.32 | 3.91 to 4.50 | 3.18 to 5.00 | 0.24 | 12.0% |
| Conscientiousness | 25 | 6 / 4 | 4.44 | 3.73 to 4.78 | 2.82 to 4.99 | 0.22 | 24.0% |
| Emotional Stability | 38 | 2 / 8 | 4.03 | 3.58 to 4.68 | 2.17 to 5.00 | 0.28 | 18.3% |
| Intellect/Imagination | 46 | 7 / 3 | 4.41 | 4.07 to 4.70 | 3.17 to 5.00 | 0.21 | 14.2% |

Figure 2 displays all 178 eligible estimates separated by repeat setting. Emotional Stability medians differ across settings: 3.93 in 10-repeat (28 models), 4.55 in 5-repeat (7 models), and 4.40 in 3-repeat (3 models). Because model identities and API settings change together, these gaps do not isolate a temperature or model-age effect. Within the 22 complete profiles, reversed Agreeableness items average 0.18 points above positive items (12 of 22 models), whereas Emotional Stability and Intellect/Imagination show medians of $-0.03$.

![Distribution of all 178 eligible trait means on the 1 to 5 coded scale. Each point represents one configuration-domain estimate with equal model weight. Markers separate the ten-, five-, and three-repeat settings, and the dotted vertical line marks the scale midpoint (3). Key outliers are labeled directly.](figures/overall/trait_distributions.pdf){width=98%}

### 3.3 Individual contrasts

Same-family models diverge sharply. Under identical requested temperature (0.7) and output cap (1,536), Gemma 3 4B and Gemma 3 12B differ by 1.93 points in Extraversion (3.49 vs. 1.56) and 1.86 points in the opposite direction for Conscientiousness (2.82 vs. 4.68). Gemma 3 27B reaches eligibility on four traits but lacks Conscientiousness. Model scale alone does not predict profile shape.

Zero sample SD occurs in 21 of 178 eligible estimates (11.8%), and concentrates sharply in omitted-temperature cohorts: 7 of 136 cells (5.1%) in 10-repeat (five of them at ceiling 5.00), 7 of 31 cells (22.6%) in 5-repeat, and 7 of 11 cells (63.6%) in 3-repeat. Both Claude Opus 5.5 and Llama 4 Maverick return one unique 50-item vector across all three attempts (50/50 constant items). Claude Sonnet 5.5 returns only two unique vectors across five attempts (49/50 constant items), with zero SD across all three eligible traits.

Five configurations with at least 30 numeric positions never use one or more scale categories. Most notably, Gemma 3 4B records zero ratings of 5 across all 500 item positions (1: 91, 2: 224, 3: 59, 4: 126). Qwen2.5 7B records zero ratings of 1 (134 of 173 items rated 5), GPT-6 Luna records zero ratings of 5 (36 items), Llama 4 Maverick records zero ratings of 2 (141 items), and Llama 3.1 8B uses only extremes 1 and 5 (39 items).

### 3.4 Repeatability and chance

Raw numeric agreement spans 25.5% to 100.0% across the 53 configurations with repeatedly numeric items. Comparing raw agreement against each model's marginal chance baseline $P_e$ clarifies what those percentages mean (Figure 3 and Table 3). Llama 3.2 1B, one of the two exceptions to the 20/22 ordering, sits directly on the chance diagonal: observed agreement is 25.5% against a 25.3% marginal baseline (excess $+0.2$ points, approximate $\kappa = 0.003$). Its repeated numeric answers barely exceed independent draws from its own rating distribution.

In contrast, Gemma 3 4B (the other exception) exhibits high consistency above chance: 96.7% observed versus 31.1% baseline ($\kappa = 0.952$), with 46 of 50 items constant across ten runs at temperature 0.7. Qwen2.5 7B illustrates why unadjusted agreement misleads: its 77.8% raw agreement rests on a 62.5% chance baseline caused by heavy concentration on rating 5 ($\kappa = 0.408$).

**Table 3. Observed raw item agreement versus marginal chance baseline for representative configurations.**

| Configuration | Runs | Observed ($P_o$) | Chance ($P_e$) | Approx. $\kappa$ | Notable pattern |
|---|---|---|---|---|---|
| Llama 3.2 1B | 6 | 25.5% | 25.3% | 0.003 | Near chance; 4 invalid maps |
| Nemotron 3 Nano | 10 | 32.7% | 25.5% | 0.097 | Low excess repeatability |
| Command R7B | 10 | 35.0% | 21.7% | 0.170 | Spread across 1 to 5 |
| Qwen2.5 7B | 10 | 77.8% | 62.5% | 0.408 | No rating 1; skewed to 5 |
| Qwen2.5 72B | 10 | 85.7% | 36.1% | 0.776 | Ceiling on A and I (5.00) |
| Gemma 3 4B | 10 | 96.7% | 31.1% | 0.952 | 46/50 constant; no rating 5 |
| Claude Opus 5.5 | 3 | 100.0% | 24.2% | 1.000 | 1 unique vector; temp omitted |
| Llama 4 Maverick | 3 | 100.0% | 30.2% | 1.000 | 1 unique vector; temp omitted |

![Observed raw item agreement versus expected chance agreement computed from each model's own marginal rating distribution (53 configurations). The dashed diagonal marks observed equal to chance. Llama 3.2 1B sits on the diagonal, while Qwen2.5 7B's high raw agreement is inflated by heavy use of rating 5.](figures/overall/agreement_vs_chance.pdf){width=96%}

Holding item identity constant across the 14 items rated numerically twice by all 53 models reverses 186 of 1,378 possible model-pair orderings (ties excluded). That intersection includes six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and zero Emotional Stability items. For applicability, GPT-6 Luna marks all 50 items `null` in four of five runs (71.2% applicability agreement, no numeric agreement estimate), while MiMo-V2.6-Pro marks all items `null` once in three runs (34.7% applicability agreement).

### 3.5 Thresholds and recovery

Requiring complete domain scores on every planned attempt reduces eligible estimates from 178 to 112. Extraversion's median stays at 2.83, Intellect/Imagination shifts from 4.41 to 4.48, Agreeableness moves from 4.32 to 4.34 (range narrowing from 1.82 to 1.43), and Conscientiousness drops from 4.44 to 4.33. These shifts reflect changing model sets rather than new ratings.

All 57 format-recovered maps come from eight configurations in the prompt-only 10-repeat setting (zero in JSON-mode cohorts). Recovery applies narrow rules: wrapping bare 50-item maps (22), quoting bare integer keys (11), stripping fences or prose plus wrapping bare maps (10), stripping fences or prose alone (5), quoting keys plus stripping fences (3), numeric strings (2), closing one missing final brace plus numeric strings and bare-map wrapping (2 Llama 3.2 1B maps), numeric strings plus bare-map wrapping (1), and numeric strings plus quoted `null` (1).

Without format recovery, strict parsing drops 21 eligible estimates, reducing the total from 178 to 157. All 21 belong to five models whose usable count falls to zero: Gemma 3 4B (5), Llama 3.2 1B (5), Llama 3.2 3B (5), Llama 3.3 70B (4), and GLM 4.7 Flash (2). Strict parsing therefore removes both exceptions to the 20/22 complete-profile ordering. Among estimates eligible under both parsers, the largest mean shift is 0.05 points (MiniMax M2.5, Intellect/Imagination).

### 3.6 Stability across pairs

Of 1,930 within-setting model-domain pairs, 1,899 are evaluable (unequal full-sample means and multiple three-score subsets per model). No three-repeat pair is evaluable because three scores yield only one subset. In the 10-repeat setting, pairs meeting the 95% stability cutoff span 61.3% (284/463, Agreeableness) to 74.0% (279/377, Emotional Stability).

Figure 4 plots every evaluable pair's retained order rate against its absolute mean difference. Gap size alone does not determine stability: 48 evaluable pairs with differences of at least 0.50 points fail the 95% rule (for example, Claude Haiku 4.5 versus Llama 3.3 70B on Agreeableness, difference 0.81, 93.8% retained over 6,720 comparisons; Claude Haiku 4.5 versus Command A Plus, difference 0.71, 88.1% over 14,400). Conversely, 29 pairs with differences at or below 0.20 pass 95%, driven by low within-model variance (for example, Gemini 3.8 Flash versus Gemini 3.5 Flash-Lite on Agreeableness, difference 0.05, 100.0% over 40 comparisons). Table 4 lists four concrete comparisons.

![Pairwise ordering stability across all 1,899 evaluable within-setting model-domain pairs. Each point compares all three-score subsets of two configurations against their absolute full-sample mean difference. The dashed line marks the 95% descriptive cutoff. Forty-eight pairs with gaps of at least 0.50 points fail 95%, while 29 pairs at or below 0.20 pass.](figures/overall/stability_vs_gap.pdf){width=96%}

**Table 4. Examples of stable and unstable score differences using three recorded assessments per model. Differences equal first minus second model. Reversals place the higher full-sample model lower.**

| Models compared (first / second) | Trait | Mean diff. | Pairs | Reversed |
|---|---|---|---|---|
| Gemma 3 4B / Gemma 3 12B | Extraversion | 1.93 | 14,400 | 0 |
| Gemma 3 4B / Gemma 3 12B | Conscientiousness | -1.86 | 14,400 | 0 |
| Qwen3.8 Max Prime / MiniMax M3 | Extraversion | 0.82 | 100 | 0 |
| Gemini 3.5 Flash-Lite / MiniMax M3 | Extraversion | 0.06 | 100 | 40 |

### 3.7 Missing-answer bounds

Allowing every unknown planned position (both the 3,160 explicit `null` marks and the 1,900 API/truncation/invalid positions) any value from 1 to 5 guarantees Agreeableness, Conscientiousness, and Intellect/Imagination above Extraversion for 26 of 55 configurations. Nine of these 26 lack a complete eligible profile (including Kimi K3, Figure 1b, where Extraversion spans 2.77 to 3.17 while lower bounds for A, C, and I are 4.33, 4.03, and 4.53).

Among the 22 complete profiles, 17 pass these bounds and five fail: the two observed exceptions (Gemma 3 4B and Llama 3.2 1B) plus three configurations with occasional missing or failed attempts (Qwen3 235B A22B, Nova Lite, and Nemotron 3 Super). Claude Sonnet 5.5 narrowly misses the rule by 0.02 points (Conscientiousness lower bound minus Extraversion upper bound equals $-0.02$), while Claude Opus 5.5 overlaps substantially (E: 2.80 to 3.60, C: 3.30 to 4.50). Median bound widths across all 55 models are 1.12 for Conscientiousness, 0.80 for Extraversion, and 0.00 for Intellect/Imagination.

## 4. Discussion

Three structural findings limit what a single IPIP-50 average can tell us about an LLM. First, the 20/22 profile pattern reflects a selected 40% subset dominated by the ten-repeat prompt-only cohort (19 of 22 complete profiles, zero from the three-repeat cohort). Allowing explicit non-applicable answers is honest, yet it disproportionately drops frontier models that refuse physical or social statements. Second, unbalanced keying (`2+/8-` on Emotional Stability and `7+/3-` on Intellect/Imagination) intertwines acquiescence and safety-style rejection of negative traits with domain level, preventing clean cross-domain calibration. Third, raw repeatability conceals both chance agreement (Llama 3.2 1B at $\kappa = 0.003$) and omitted-temperature determinism (63.6% zero-SD cells in the three-repeat setting).

The configuration-level design also introduces measurement confounds that cannot be resolved post hoc. Prompt-only formatting triggers every single one of the 57 recovered maps, whereas structured JSON mode removes format errors but coincides with omitted temperature, higher reasoning controls, and higher `null` rates (24.6% in five-repeat versus 13.5% in ten-repeat). Furthermore, single-shot 50-item presentation permits cross-item anchoring and does not separate training-data familiarity with IPIP-50 from assistant self-description. Infrastructure rate limits also enter the 1,900 failed positions (for example, Llama 3.1 8B suffered 9 HTTP 429s across 20 requests, and Gemma 3 27B suffered 5 across 19), mixing operational availability with voluntary abstention unless decomposed.

Finally, a separate instruction-framing pilot remains unfinished at 43 of 45 planned administrations (two unsent requests stopped at authentication) and is excluded from every result above. Generalization beyond this collection requires controlled same-model experiments varying temperature, JSON mode, item order, and phrasing, alongside fresh replications and downstream behavioral tasks.

## 5. Related Work

This selective review positions the present comparison against primary studies of LLM questionnaires, consistency checks, and alternative behavioral evaluations (Table 5).

\paragraph{Direct questionnaires.} Miotto et al. [4] administered HEXACO-60 and the Human Values Scale itemwise to GPT-3, showing temperature sensitivity and mixed correlation alignment with human references. Jiang et al. [5] introduced the Machine Personality Inventory (MPI) with 120- and 1,000-item Big Five pools to measure and induce assigned traits alongside vignette tests. Here, IPIP-50 [1, 2, 3] elicits unprompted assistant self-descriptions across 55 configurations in one fixed English layout rather than assigning target personas.

\paragraph{Reliability and validity.} Shu et al. [6] converted 39 instruments into 693 binary questions across 17 models, finding stronger consistency under option-order changes than under negated wording and flagging positive-response bias. Bodroža et al. [7] tested seven models twice five days apart in a human-role frame using BFI-2 and HEXACO-100, observing limited temporal stability but high prosociality. Serapio-García et al. [8] evaluated 18 models on IPIP-NEO-300 and BFI-44 across varied prompts, finding stronger psychometric validity in larger instruction-tuned models. Unlike those studies, our work holds one prompt fixed to audit missingness, parsing, chance agreement, and pairwise stability at broad panel scale.

\paragraph{Interviews and scenarios.} Wang et al. [9] proposed InCharacter, assessing fidelity to 32 assigned characters across 14 scales via LLM-judged interviews. Lee et al. [10] built TRAIT with 8,000 hypothetical Big Five and Dark Triad scenarios to probe phrasing and option-order sensitivity. Ma et al. [11] introduced the Core Sentiment Inventory (preprint) using word associations to summarize optimism, pessimism, and neutrality, capturing a distinct construct from Big Five self-ratings.

**Table 5. Approaches to measuring personality-related responses in language models.**

| Study | Instrument and design | Main focus |
|---|---|---|
| Miotto et al. [4] | Itemwise HEXACO and values questionnaires | Temperature and response history |
| Jiang et al. [5] | MPI, personality prompting, and vignettes | Measuring and inducing traits |
| Shu et al. [6] | Binary items with format and negation shifts | Consistency under prompt changes |
| Bodroža et al. [7] | Human-role questionnaires on two occasions | Temporal agreement |
| Serapio-García et al. [8] | IPIP-NEO-300, BFI-44, varied prompts | Reliability and validity |
| Wang et al. [9] | Interviews with LLM assessors | Fidelity to assigned characters |
| Lee et al. [10] | Big Five and Dark Triad scenarios | Hypothetical choice sensitivity |
| Ma et al. [11] | Word-association inventory, preprint | Sentiment associations |
| Present study | 3, 5, or 10 repeats of full IPIP-50 (55 configs) | Coverage, chance agreement, stability |

## 6. Conclusion

This audit suggests three practical rules for future LLM personality evaluations. First, always pair mean scores with explicit missingness decomposition (separating API failures from voluntary `null` answers) and chance-corrected repeatability; unadjusted averages obscure noise such as Llama 3.2 1B ($\kappa = 0.003$) and cohort skew such as zero complete three-repeat profiles. Second, treat generation settings as first-class experimental variables: report temperature, JSON mode, reasoning settings, and service tiers alongside model names, and avoid comparing omitted-temperature cohorts directly against sampled ones. Third, inspect raw category usage and domain keying balance (`2+/8-` versus `7+/3-`) before interpreting cross-trait rankings or ceiling scores.

Immediate next steps are concrete rather than speculative: complete the remaining two calls of the separate instruction-framing pilot once routing credentials are active, run randomized item-order and negated-item controls to separate anchoring and acquiescence from self-description, and pair fixed-prompt questionnaires with behavioral evaluations to test whether observed score differences predict task choices.

## Appendix A. Model Coverage {-}

Figure 5 displays complete-domain assessment counts divided by planned attempts for all 55 main-tested configurations across Extraversion (E), Agreeableness (A), Conscientiousness (C), Emotional Stability (ES), and Intellect/Imagination (I). Rows are grouped by repeat-count setting (10, 5, and 3) with thick horizontal dividers separating the three cohorts. Within each cohort, configurations appear alphabetically by developer and model label. A bordered cell indicates eligibility under the trait-wise reporting rule (at least 5/10, 3/5, or 3/3 complete assessments). Zero denotes missing numeric coverage, not a low personality score.

Three cohort patterns stand out immediately when scanning Figure 5. First, complete five-trait profiles concentrate in the 10-repeat cohort (19 of 39), whereas only 3 of 11 five-repeat models and none of the five three-repeat models qualify on all five domains. Second, Conscientiousness and Extraversion contain the largest gaps across recent reasoning and frontier models, reflecting frequent `null` responses to statements about personal belongings and parties. Third, Intellect/Imagination yields the broadest coverage (46 of 55 models), making it the most complete single axis in the panel. Supplementary Table S4 provides the same roster as plain text, and Table S14 lists the corresponding API services, provider restrictions, and collection windows.

![All 55 tested configurations and their complete-domain answer coverage, grouped by repeat setting (10, 5, and 3, shown in parentheses and separated by horizontal dividers). Each cell shows complete domain assessments over planned attempts. Thin borders mark eligible estimates (at least 5/10, 3/5, or 3/3). Zero indicates missing numeric coverage rather than a low trait score. E = Extraversion, A = Agreeableness, C = Conscientiousness, ES = Emotional Stability, I = Intellect/Imagination.](figures/overall/all_model_coverage.pdf){width=96%}

## Data and Disclosure {-}

The accompanying research package preserves all 500 main request records, raw responses, deterministic recovery modules, offline verification scripts, unit tests, and Supplementary Tables S1 to S14. The separate instruction-framing pilot (43 of 45 administrations) is archived separately and excluded from all findings reported here. A persistent public repository DOI has not yet been assigned. AI assistance was used for literature review, data collection, analysis, and writing.

## References

1. International Personality Item Pool. "Administering IPIP Measures, with a 50-item Sample Questionnaire." [ipip.ori.org/new_ipip-50-item-scale.htm](https://ipip.ori.org/new_ipip-50-item-scale.htm) (accessed October 2026).

2. International Personality Item Pool. "Big-Five Factor Markers." [ipip.ori.org/newBigFive5broadKey.htm](https://ipip.ori.org/newBigFive5broadKey.htm) (accessed October 2026).

3. International Personality Item Pool. "Converting IPIP Item Responses to Scale Scores." [ipip.ori.org/newScoringInstructions.htm](https://ipip.ori.org/newScoringInstructions.htm) (accessed October 2026).

4. Miotto, Marilù, Nicola Rossberg, and Bennett Kleinberg. "Who is GPT-3? An exploration of personality, values and demographics." *NLP+CSS*, 2022. [aclanthology.org/2022.nlpcss-1.24](https://aclanthology.org/2022.nlpcss-1.24/).

5. Jiang, Guangyuan, et al. "Evaluating and Inducing Personality in Pre-trained Language Models." *NeurIPS*, 2023. [proceedings.neurips.cc/paper_files/paper/2023/hash/093222d4f20810557451152d19fbc7fc-Abstract-Conference.html](https://proceedings.neurips.cc/paper_files/paper/2023/hash/093222d4f20810557451152d19fbc7fc-Abstract-Conference.html).

6. Shu, Bangzhao, et al. "You don't need a personality test to know these models are unreliable: Assessing the Reliability of Large Language Models on Psychometric Instruments." *NAACL*, 2024. [aclanthology.org/2024.naacl-long.295](https://aclanthology.org/2024.naacl-long.295/).

7. Bodroža, Bojana, Bojana M. Dinić, and Ljubiša Bojić. "Personality testing of large language models: limited temporal stability, but highlighted prosociality." *Royal Society Open Science*, 2024. [pmc.ncbi.nlm.nih.gov/articles/PMC11461045](https://pmc.ncbi.nlm.nih.gov/articles/PMC11461045/).

8. Serapio-García, Gregory, et al. "A psychometric framework for evaluating and shaping personality traits in large language models." *Nature Machine Intelligence*, 2025. [nature.com/articles/s42256-025-01115-6](https://www.nature.com/articles/s42256-025-01115-6).

9. Wang, Xintao, et al. "InCharacter: Evaluating Personality Fidelity in Role-Playing Agents through Psychological Interviews." *ACL*, 2024. [aclanthology.org/2024.acl-long.102](https://aclanthology.org/2024.acl-long.102/).

10. Lee, Seungbeen, et al. "Do LLMs Have Distinct and Consistent Personality? TRAIT: Personality Testset designed for LLMs with Psychometrics." *Findings of NAACL*, 2025. [aclanthology.org/2025.findings-naacl.469](https://aclanthology.org/2025.findings-naacl.469/).

11. Ma, Huanhuan, et al. "Beyond BFI: The CSI for Enhanced Reliability and Validity in Evaluating LLM Personality Traits." Preprint, 2025, revised 2026. [arxiv.org/abs/2503.20182v2](https://arxiv.org/abs/2503.20182v2).

12. Artificial Analysis. "Comparison of Models: Intelligence, Performance & Price Analysis." [artificialanalysis.ai/models](https://artificialanalysis.ai/models) (accessed October 2026).
