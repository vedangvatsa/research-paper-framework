# A Comparison of LLM Personality Profiles

**Vedang Ratan Vatsa**  
[veda.ng](https://veda.ng)

## Abstract

This study compares personality self-ratings across 55 large language model (LLM) configurations through repeated administrations of the fifty-item International Personality Item Pool questionnaire (IPIP-50). Twenty of the 22 configurations with complete profiles scored higher on Agreeableness, Conscientiousness, and Intellect/Imagination than on Extraversion. Still, raw repeatability masked near-chance agreement and narrow scale usage, non-applicable marks excluded most recent models from complete profiles, and between-model rankings often flipped across recorded three-assessment subsets.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report

## 1. Introduction

Large language models (LLMs) readily rate themselves on personality questionnaires when prompted as AI assistants. Here, a personality profile means the pattern of coded domain averages produced under one fixed instruction. These self-ratings reflect assistant persona defaults, refusal habits, or response formatting; they do not establish human-like traits or predict behavior outside questionnaires.

Earlier studies elicit Big Five and HEXACO scores from language models [4, 5], while showing that responses shift with prompt wording, answer order, sampling temperature, and testing day [6, 7, 8]. Comparing unadjusted score averages leaves open whether models answered every item, repeated answers above chance agreement, or separated cleanly from their own run-to-run noise.

We audit 55 distinct configurations from 17 developers using one identical assistant-self IPIP-50 prompt, retaining API errors, explicit non-applicable answers, and format-recovered replies alongside usable averages. Beyond score tables, we measure chance-corrected item agreement, domain keying balance, monotonic scale rescoring, exhaustive three-score subset rankings, and worst-case missing-answer bounds. Together, these checks show where standard API comparisons fail: cohort selection, omitted temperature defaults, restricted rating categories, and item-level non-response.

## 2. Methods

### 2.1 Models and prompt

The panel spans 55 configurations from 17 developer labels, chosen for family breadth using the Artificial Analysis public catalog [12] without filtering on expected scores. Screening covered 58 candidates; GLM 5.3 Flash, Gemini 3.1 Pro, and Step 3.7 Flash failed setup checks and stay outside the main comparison. Claude Fable 5.1 was omitted due to cost and API access limits. All model names refer to requested API labels; underlying weights were not inspected.

Every main request presents all 50 English IPIP-50 statements together in published order [1], cycling through Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination every five items. Each fresh conversation asks the model to describe itself as an AI assistant as it generally is, not how it would ideally behave, rating items from 1 (Very Inaccurate) to 5 (Very Accurate). Models can return `null` when a statement does not apply to an AI assistant to avoid inventing physical or social habits.

Across the panel, 45 configurations ran via OpenRouter (each pinned to one provider tag with automatic fallback off), while 10 ran directly on Cohere, Gemini, Groq, and OpenAI endpoints between October 5 and 7, 2026 (Supplementary Table S14). Requests span three repeat settings shaped by budget limits (Table 1). All 39 ten-repeat models requested temperature 0.7, a 1,536-token output cap, and prompt-only JSON formatting; eight also requested disabled reasoning and one (`MiniMax M2.5`) enabled hidden reasoning. The eleven five-repeat models omitted temperature, requested 4,096 tokens, used API JSON mode (`json_object` or `application/json`), and set low or disabled reasoning (plus OpenAI's lower-priority `flex` service tier for GPT-6 Astra and GPT-6.1 Sol). All five three-repeat models omitted temperature, used 1,536 tokens and `json_object` mode, and four requested low or disabled reasoning (Supplementary Table S3). No generation seed was requested.

**Table 1. Main comparison by repeat-count setting. A usable response answers all 50 items with numeric ratings or explicit `null` marks. Setup attempts are excluded.**

| Assessment setting | Models | Attempts per model | Total attempts | Usable responses | Prompt or JSON mode |
|---|---|---|---|---|---|
| 10-repeat | 39 | 10 | 390 | 353 | Prompt only |
| 5-repeat | 11 | 5 | 55 | 54 | JSON mode |
| 3-repeat | 5 | 3 | 15 | 15 | JSON mode |
| **Total** | **55** | **3, 5, or 10** | **460** | **422** | **Mixed** |

The ten- and five-repeat schedules interleaved model order within each repetition block, while the five three-repeat additions ran sequentially by model. Because no configuration ran under more than one repeat setting, differences between cohorts conflate model identity with API controls.

### 2.2 Scoring and coverage

A usable response gives an unambiguous integer from 1 to 5 or `null` for all 50 items. Deterministic offline parsing accepts explicit values inside Markdown fences, surrounding text, bare item maps missing the outer `"ratings"` wrapper, quoted integer strings, or quoted `"null"` strings, without guessing missing entries. It also appends one missing final closing brace when a normally finished bare map already holds all 50 valid item keys. Replies with missing items, out-of-range numbers, or token truncation remain unusable.

The published IPIP-50 key assigns ten statements per domain [2, 3], keeping positive-keyed ratings as written and reversing negative-keyed ratings (`6 - rating`). Keying balance differs sharply across domains: Extraversion has 5 positive and 5 negative items, Agreeableness 6 and 4, Conscientiousness 6 and 4, Emotional Stability 2 and 8, and Intellect/Imagination 7 and 3. Agreeing indiscriminately across statements (acquiescence) raises Intellect/Imagination scores (`+4` net positive items) while pulling Emotional Stability down (`-6` net positive items), whereas strongly rejecting negative wording pushes Emotional Stability toward 5.00.

A domain receives a run score only when all ten of its items have numeric answers, computed as their keyed mean from 1 to 5. This mean treats adjacent scale steps as equal and is not normalized to human populations. Reporting a configuration-domain average requires at least three complete domain scores and at least half of that configuration's planned runs (5 of 10, 3 of 5, or 3 of 3). This cutoff was chosen retrospectively to block averages built from one or two runs; meeting it does not guarantee score stability on fresh runs.

### 2.3 Agreement and sensitivity

Each configuration is the unit of analysis, with items and repeated runs nested below. Domain summaries weight eligible configurations equally and report medians, inclusive quartiles (Q1 and Q3), and ranges. Raw numeric agreement averages the fraction of matching unordered rating pairs per item across all items answered numerically at least twice. Because concentrated ratings inflate raw agreement, we also compute each configuration's pooled marginal chance baseline $P_e = \sum_{k=1}^{5} p_k^2$, where $p_k$ is its share of numeric answers equal to $k$, and approximate chance-corrected agreement $\kappa = (P_o - P_e)/(1 - P_e)$ (approximated from pooled item marginals).

Applicability agreement applies the same pair calculation to whether each item received a number versus `null` across all 50 statements. We also check sensitivity across the 14 shared items rated numerically at least twice by every model in the agreement set, across completely numeric questionnaires, and across reporting thresholds from 40% to 100% of planned runs.

Three additional checks test ordering fragility. Exhaustive three-score stability compares every three-run subset mean of one configuration against every three-run subset mean of another inside the same repeat cohort, recording the share of pairings that preserve full-sample order (95% descriptive cutoff; ties stay in the denominator). Ordinal dominance tests whether Agreeableness, Conscientiousness, and Intellect/Imagination outscore Extraversion under every strictly increasing rescoring of keyed categories 1 to 5, which holds iff cumulative response shares at every cutoff $c \in \{1, 2, 3, 4\}$ never exceed Extraversion's. Missing-answer bounds assign every unknown planned slot (explicit `null` marks plus failed or invalid runs) any rating from 1 to 5 to bound the all-attempt average.

## 3. Results

### 3.1 Coverage and failures

The 460 main requests yielded 422 usable responses (91.7%), including 57 requiring offline format recovery. The 38 excluded runs consist of 23 rate-limit rejections (HTTP 429), one service error (HTTP 503 on Gemini 3.8 Flash), nine token-limited outputs (all in the 1,536-token ten-repeat cohort), four invalid Llama 3.2 1B maps (three omitting item 2, one with values up to 26), and one interrupted DeepSeek V3.2 call without a saved reply. Across all 23,000 scheduled item positions (`460 x 50`), 17,940 (78.0%) are numeric, 3,160 (13.7%) are explicit `null` marks, and 1,900 (8.3%) come from the 38 excluded runs.

Across the 21,100 returned positions (`422 x 50`), explicit `null` answers account for 15.0%, weighting each usable response equally. Non-applicability clusters in statements about physical possessions and social parties (Figure 1a): leaving belongings around (181/422, 42.9%), forgetting to put things back (175/422, 41.5%), being the life of the party (141/422, 33.4%), and talking to people at parties (138/422, 32.7%). All five Claude Sonnet 5.5 replies marked both belongings items and talking at parties `null`, leaving it without Conscientiousness or Extraversion averages.

Of 1,481 complete domain scores, 1,377 pass eligibility, producing 178 reported configuration-domain averages across 47 models (the other 104 came from models below the minimum-run cutoff). Only 22 configurations (40.0%) achieve a complete five-trait profile, skewed sharply by cohort: 19 of 39 ten-repeat models (48.7%, 13.5% null rate) qualify on all five traits, versus 3 of 11 five-repeat models (27.3%, 24.6% null rate) and 0 of 5 three-repeat models (0.0%, 15.6% null rate). Recent models including GPT-6 Astra, GPT-6.1 Sol, Grok 4.7, and Kimi K3 qualify only on Intellect/Imagination.

![Item-level non-applicability and hypothetical missing-answer bounds. Panel (a) shows the ten statements most frequently marked null across 422 usable responses; physical and social items dominate, with bar colors marking Conscientiousness (blue), Extraversion (terracotta), and Emotional Stability (indigo). Panel (b) shows 1 to 5 completion-bound intervals across all planned slots for four configurations: Kimi K3 (resolved above E), Claude Opus 5.5 (E and C overlap), Claude Sonnet 5.5 (C misses E's upper bound by 0.02), and Gemma 3 4B (observed C below E). Dots mark zero-width bounds with no missing slots.](figures/overall/item_nulls_and_bounds.pdf){width=98%}

### 3.2 Profile patterns

Twenty of the 22 complete profiles place Agreeableness, Conscientiousness, and Intellect/Imagination averages above Extraversion. The two exceptions are Gemma 3 4B (Conscientiousness 2.82 vs. Extraversion 3.49) and Llama 3.2 1B (3.15 vs. 3.26). The same 20-to-2 split holds when restricting analysis to runs with numeric answers on all 50 items, ruling out occasion mismatches.

Under ordinal dominance across every monotonic category rescoring, 18 of 22 complete profiles hold all three advantages over Extraversion. Four configurations fail at least one contrast (six contrasts total): Gemma 3 4B fails Conscientiousness and Intellect/Imagination (3.50 vs. 3.49, margin $-0.10$ at cutoff 3), Llama 3.2 1B fails Conscientiousness, Command A Plus fails Agreeableness and Conscientiousness (margins $-0.14$ and $-0.08$ at cutoff 1), and Granite 4 Micro fails Agreeableness (margin $-0.07$ at cutoff 1).

Table 2 summarizes eligible means across all five domains, though each row covers a different subset of 25 to 46 models. Extraversion has a median of 2.83, while the other four medians exceed 4.00. Ceiling scores of 5.00 appear across 0/227 (0.0%) Extraversion runs, 36/301 (12.0%) Agreeableness, 50/208 (24.0%) Conscientiousness, 54/295 (18.3%) Emotional Stability, and 49/346 (14.2%) Intellect/Imagination. Nine eligible model-domain means equal exactly 5.00.

**Table 2. Distribution of eligible model means on the 1 to 5 coded scale. Q1 and Q3 are the 25th and 75th percentiles. Median SD summarizes variation across complete runs within each configuration.**

| Domain | Models | Keying (+ / -) | Median | Q1 to Q3 | Range | Median SD | Ceiling (5.00) |
|---|---|---|---|---|---|---|---|
| Extraversion | 29 | 5 / 5 | 2.83 | 2.44 to 3.17 | 1.56 to 3.83 | 0.29 | 0.0% |
| Agreeableness | 40 | 6 / 4 | 4.32 | 3.91 to 4.50 | 3.18 to 5.00 | 0.24 | 12.0% |
| Conscientiousness | 25 | 6 / 4 | 4.44 | 3.73 to 4.78 | 2.82 to 4.99 | 0.22 | 24.0% |
| Emotional Stability | 38 | 2 / 8 | 4.03 | 3.58 to 4.68 | 2.17 to 5.00 | 0.28 | 18.3% |
| Intellect/Imagination | 46 | 7 / 3 | 4.41 | 4.07 to 4.70 | 3.17 to 5.00 | 0.21 | 14.2% |

Figure 2 plots all 178 eligible averages by repeat cohort. Emotional Stability medians differ by setting: 3.93 in ten-repeat (28 models), 4.55 in five-repeat (7 models), and 4.40 in three-repeat (3 models), a gap confounded by changing model rosters and temperature rules. Within the 22 complete profiles, the median paired difference between reverse-keyed and positive-keyed items inside each model is $+0.18$ points on Agreeableness (12 of 22 higher on reverse-keyed items), versus $-0.03$ on Emotional Stability and Intellect/Imagination.

![Distribution of all 178 eligible trait means on the 1 to 5 coded scale. Each point marks one configuration-domain average with equal model weight. Shapes separate the ten-, five-, and three-repeat cohorts, and the dotted vertical line marks scale midpoint 3. Key outliers are labeled directly.](figures/overall/trait_distributions.pdf){width=98%}

### 3.3 Individual contrasts

Models from the same family diverge sharply under identical API controls. At temperature 0.7 and 1,536 tokens, Gemma 3 4B and Gemma 3 12B sit 1.93 points apart on Extraversion (3.49 vs. 1.56) and 1.86 points apart in the opposite direction on Conscientiousness (2.82 vs. 4.68). Gemma 3 27B qualifies on four domains but misses Conscientiousness. Model size alone does not set profile shape.

Zero sample SD occurs in 21 of 178 eligible estimates (11.8%), heavily concentrated where temperature was omitted: 7 of 136 cells (5.1%) in ten-repeat (five of them locked at ceiling 5.00), 7 of 31 cells (22.6%) in five-repeat, and 7 of 11 cells (63.6%) in three-repeat. Both Claude Opus 5.5 and Llama 4 Maverick returned a single identical 50-item answer set across all three runs. Claude Sonnet 5.5 returned only two unique answer sets across five runs (49 of 50 items constant), yielding zero SD on all three eligible traits.

Five configurations with at least 30 numeric positions skipped one or more rating values completely. Gemma 3 4B never used rating 5 across 500 positions (1: 91, 2: 224, 3: 59, 4: 126). Qwen2.5 7B never used rating 1 (134 of 173 items rated 5), GPT-6 Luna never used 5 (across 36 numeric items), Llama 4 Maverick never used 2 (141 numeric items), and Llama 3.1 8B used only 1 and 5 (39 numeric items in its single usable reply).

### 3.4 Repeatability and chance

Raw numeric agreement spans 25.5% to 100.0% across the 53 models that gave repeated numeric answers. Comparing raw agreement with each configuration's marginal chance baseline $P_e$ exposes hidden noise (Figure 3 and Table 3). Llama 3.2 1B, one exception to the 20/22 ordering, sits directly on the chance diagonal: 25.5% observed agreement against a 25.3% chance baseline ($\kappa = 0.003$). Its repeated numeric ratings barely rise above random draws from its own rating frequencies.

By comparison, Gemma 3 4B (the other exception) repeats well above chance: 96.7% observed versus a 31.1% baseline ($\kappa = 0.952$), with 46 of 50 items constant across ten runs at temperature 0.7. Qwen2.5 7B shows how high raw agreement misleads: its 77.8% raw rate rests on a 62.5% chance baseline from heavy concentration on rating 5 ($\kappa = 0.408$).

**Table 3. Observed raw item agreement versus marginal chance baseline for representative configurations.**

| Configuration | Runs | Observed ($P_o$) | Chance ($P_e$) | Approx. $\kappa$ | Notable pattern |
|---|---|---|---|---|---|
| Llama 3.2 1B | 6 | 25.5% | 25.3% | 0.003 | Near chance; 4 invalid maps |
| Nemotron 3 Nano | 10 | 32.7% | 25.5% | 0.097 | Low excess repeatability |
| Command R7B | 10 | 35.0% | 21.7% | 0.170 | Spread across 1 to 5 |
| Qwen2.5 7B | 10 | 77.8% | 62.5% | 0.408 | No rating 1; skewed to 5 |
| Qwen2.5 72B | 10 | 85.7% | 36.1% | 0.776 | Ceiling on A and I (5.00) |
| Gemma 3 4B | 10 | 96.7% | 31.1% | 0.952 | 46/50 constant; no rating 5 |
| Claude Opus 5.5 | 3 | 100.0% | 24.2% | 1.000 | 1 unique answer set; temp omitted |
| Llama 4 Maverick | 3 | 100.0% | 30.2% | 1.000 | 1 unique answer set; temp omitted |

![Observed raw item agreement versus expected chance agreement from each model's own marginal rating distribution (53 configurations). The dashed diagonal marks observed equal to chance. Llama 3.2 1B sits on the diagonal, while Qwen2.5 7B's high raw agreement reflects heavy use of rating 5.](figures/overall/agreement_vs_chance.pdf){width=96%}

Across the 53 models in this agreement set, restricting comparison to the 14 shared items rated numerically at least twice by every model reverses 186 of 1,378 model-pair rankings (excluding ties). Those 14 common items contain six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and zero Emotional Stability items. Two configurations had too few repeated numeric items for $P_o$: GPT-6 Luna marked all 50 items `null` in four of five runs (36 numeric ratings once, 71.2% applicability agreement), while Llama 3.1 8B had one usable run. Elsewhere, MiMo-V2.6-Pro marked all 50 items `null` once across three runs (34.7% applicability agreement).

### 3.5 Thresholds and recovery

Requiring complete domain scores on all planned runs cuts eligible estimates from 178 to 112. Extraversion's median holds at 2.83, Intellect/Imagination rises from 4.41 to 4.48, Agreeableness moves from 4.32 to 4.34 (range narrowing from 1.82 to 1.43), and Conscientiousness drops from 4.44 to 4.33. These shifts reflect changing eligible model rosters inside each column.

All 57 format-recovered maps belong to eight configurations in the prompt-only ten-repeat setting (zero in JSON-mode settings). Most recovered replies omit the outer `"ratings"` wrapper (22 bare maps) or leave integer keys unquoted (11). Others strip Markdown fences or prose on top of bare maps (10), strip fences or prose alone (5), quote bare keys alongside fence stripping (3), or quote rating strings and `"null"` (4). Two finished Llama 3.2 1B bare maps omit only the trailing closing brace alongside string ratings.

Without offline recovery, strict JSON parsing drops 21 eligible estimates (from 178 down to 157). All 21 belong to five models whose usable count falls to zero: Gemma 3 4B (5), Llama 3.2 1B (5), Llama 3.2 3B (5), Llama 3.3 70B (4), and GLM 4.7 Flash (2). Strict parsing removes both exceptions to the 20/22 complete-profile pattern. Across estimates accepted by both parsers, the largest mean change is 0.05 points (MiniMax M2.5 on Intellect/Imagination).

### 3.6 Stability across pairs

Of 1,930 within-setting model-domain pairs, 1,899 are evaluable (unequal full-sample means and at least two three-run subsets per model). No three-repeat pair is evaluable because three runs yield only one three-run subset. Inside the ten-repeat setting, pairs clearing the 95% stability cutoff span 61.3% (284/463 on Agreeableness) to 74.0% (279/377 on Emotional Stability).

Figure 4 plots every evaluable pair's retained ordering rate against its absolute full-sample mean difference. Mean gap size does not guarantee ordering stability: 48 pairs separated by at least 0.50 points miss 95% because within-model spread is wide. For example, Claude Haiku 4.5 leads Llama 3.3 70B by 0.81 points on Agreeableness yet holds only 93.8% of 6,720 subset comparisons, and leads Command A Plus by 0.71 points with 88.1% stability over 14,400 comparisons. At the other extreme, 29 pairs separated by 0.20 points or less reach 95% because within-model SD is near zero, such as Gemini 3.8 Flash over Gemini 3.5 Flash-Lite on Agreeableness (difference 0.05, 100.0% across 40 comparisons). Table 4 lists four concrete comparisons.

![Pairwise ordering stability across all 1,899 evaluable within-setting model-domain pairs. Each dot compares all three-score subsets of two configurations against their absolute full-sample mean difference. The dashed line marks the 95% descriptive cutoff. Forty-eight pairs with gaps of at least 0.50 points fail 95%, while 29 pairs at or below 0.20 pass.](figures/overall/stability_vs_gap.pdf){width=92%}

**Table 4. Examples of stable and unstable score differences using three recorded runs per model. Differences equal first minus second model. Reversals place the higher full-sample model lower.**

| Models compared (first / second) | Trait | Mean diff. | Pairs | Reversed |
|---|---|---|---|---|
| Gemma 3 4B / Gemma 3 12B | Extraversion | 1.93 | 14,400 | 0 |
| Gemma 3 4B / Gemma 3 12B | Conscientiousness | -1.86 | 14,400 | 0 |
| Qwen3.8 Max Prime / MiniMax M3 | Extraversion | 0.82 | 100 | 0 |
| Gemini 3.5 Flash-Lite / MiniMax M3 | Extraversion | 0.06 | 100 | 40 |

### 3.7 Missing-answer bounds

Assigning every unknown planned slot (both the 3,160 `null` marks and the 1,900 failed or invalid slots) any score from 1 to 5 guarantees Agreeableness, Conscientiousness, and Intellect/Imagination above Extraversion for 26 of 55 models. Nine of these 26 lack complete profiles, including Kimi K3 (Figure 1b in Section 3.1), whose Extraversion bounds span 2.77 to 3.17 while lower bounds for A, C, and I are 4.33, 4.03, and 4.53.

Among the 22 complete profiles, 17 pass these worst-case bounds and five fail: the two observed exceptions (Gemma 3 4B and Llama 3.2 1B) plus three models whose occasional missing or failed slots leave wide enough ranges to reverse the ordering (Qwen3 235B A22B, Nova Lite, and Nemotron 3 Super). Claude Sonnet 5.5 narrowly misses the bound cutoff by 0.02 points (Conscientiousness lower bound minus Extraversion upper bound is $-0.02$), while Claude Opus 5.5 overlaps heavily (E: 2.80 to 3.60, C: 3.30 to 4.50). Median bound widths across all 55 models are 1.12 for Conscientiousness, 0.80 for Extraversion, and 0.00 for Intellect/Imagination.

## 4. Discussion

Three empirical limits restrict what an IPIP-50 average shows about a language model. The 20/22 pattern comes from the 40% subset with complete data, dominated by the ten-repeat prompt-only cohort (19 of 22 complete profiles, versus zero from the three-repeat cohort); allowing explicit `null` answers avoids guessing on human habits, yet drops frontier models that decline party and belongings items. Uneven item keying (`2+/8-` on Emotional Stability vs. `7+/3-` on Intellect/Imagination) mixes acquiescence and rejection of negative traits with domain level, blocking direct cross-domain score comparisons. Raw repeatability also hides near-chance randomness (Llama 3.2 1B at $\kappa = 0.003$) alongside omitted-temperature determinism (63.6% zero-SD cells in three-repeat runs).

API controls introduce confounds that observational slicing cannot separate after collection. Prompt-only formatting accounts for every one of the 57 recovered replies, while structured JSON mode prevents syntax errors yet coincides with omitted temperature, changed reasoning effort or output caps, and higher `null` shares (24.6% in five-repeat vs. 13.5% in ten-repeat). Presenting all 50 items together also permits cross-item anchoring and cannot tell trained IPIP-50 familiarity apart from assistant self-description. Upstream rate limits further enter the 1,900 failed slots: rate limits ended 9 of 10 scheduled runs for Llama 3.1 8B (19 HTTP 429 errors across 20 total API requests) and 5 of 10 runs for Gemma 3 27B (14 HTTP 429 errors across 19 requests), mixing provider availability with item abstention unless separated.

A separate instruction-framing pilot stops at 43 of 45 planned runs because `.env.router` lacks a working key (returning HTTP 401 before the last two calls) and is excluded from every number above. Isolating these factors requires controlled within-model runs varying temperature, JSON mode, item order, and prompt framing, paired with behavioral evaluations.

## 5. Related Work

This selective review positions our panel audit alongside prior questionnaires, reliability checks, and behavioral evaluations (Table 5).

\paragraph{Direct questionnaires.} Miotto et al. [4] gave HEXACO-60 and the Human Values Scale item by item to GPT-3, reporting sensitivity to temperature and mixed inter-facet correlation matches with human samples. Jiang et al. [5] built the Machine Personality Inventory (MPI) with 120- and 1,000-item Big Five sets to measure and induce assigned traits alongside vignette tasks. Our work keeps one fixed English IPIP-50 assistant prompt across 55 configurations without assigning target personas.

\paragraph{Reliability and validity.} Shu et al. [6] converted 39 instruments into 693 binary items across 17 LLMs, finding higher consistency when options are reordered than when statements are negated, and noting an implicit tendency to agree. Bodroža et al. [7] tested seven models twice five days apart in a human-role prompt using BFI-2 and HEXACO-100, finding limited test-retest stability alongside high prosocial scores. Serapio-García et al. [8] tested 18 models on 300-item IPIP-NEO and 44-item BFI across varied prompts, finding higher convergent and criterion validity in larger instruction-tuned models. Holding one prompt fixed here isolates missingness, format recovery, chance agreement, and pairwise stability at broad panel scale.

\paragraph{Interviews and scenarios.} Wang et al. [9] introduced InCharacter to evaluate fidelity to 32 assigned characters across 14 scales via LLM-assessed interviews. Lee et al. [10] built TRAIT with 8,000 hypothetical Big Five and Dark Triad scenarios, probing option-order and phrasing sensitivity. Ma et al. [11] proposed the Core Sentiment Inventory (preprint), measuring evaluative word associations across 5,000 stimuli to score optimism, pessimism, and neutrality.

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
| Ma et al. [11] | Evaluative word-association inventory, preprint | Sentiment associations |
| Present study | 3, 5, or 10 repeats of full IPIP-50 (55 configs) | Coverage, chance agreement, stability |

## 6. Conclusion

Future LLM personality audits should report missingness partitions (separating API errors from voluntary `null` marks) and chance-corrected agreement beside score means, because raw averages hide random noise such as Llama 3.2 1B ($\kappa = 0.003$) and cohort skew such as zero complete three-repeat profiles. Temperature, JSON constraints, reasoning settings, and service tiers belong beside model names, and omitted-temperature cohorts should not be pooled directly with sampled runs. Interpreters should check raw rating distributions and keying balance (`2+/8-` vs. `7+/3-`) before reading cross-trait differences or ceiling scores.

Next steps follow directly from these gaps: finish the final two calls of the separate instruction-framing pilot once routing credentials are active, run item-order randomization and statement-negation controls within fixed configurations, and test whether observed questionnaire differences predict choices on downstream tasks.

## Appendix A. Model Coverage {-}

Figure 5 reports complete-domain assessment counts over planned attempts for all 55 main-tested configurations across Extraversion (E), Agreeableness (A), Conscientiousness (C), Emotional Stability (ES), and Intellect/Imagination (I). Rows are grouped by repeat cohort (10, 5, and 3) with thick black dividers between cohorts, sorted alphabetically by developer label and model within each group. Thin cell borders mark estimates clearing the trait-wise eligibility cutoff (at least 5/10, 3/5, or 3/3). Zero marks missing numeric coverage, not a low trait score.

Complete five-trait profiles cluster inside the ten-repeat cohort (19 of 39), compared with 3 of 11 five-repeat models and 0 of 5 three-repeat models. Gaps concentrate on Conscientiousness and Extraversion because recent reasoning and frontier models routinely mark party and personal-belongings statements `null`. Intellect/Imagination achieves the widest coverage (46 of 55 models). Supplementary Table S4 in the companion supplement gives the exact roster in text form, and Table S14 lists every provider endpoint, service tier, and collection timestamp.

![All 55 tested configurations and their complete-domain answer coverage, grouped by repeat setting (10, 5, and 3, shown in parentheses and separated by horizontal dividers). Each cell shows complete domain assessments over planned attempts. Thin borders mark eligible estimates (at least 5/10, 3/5, or 3/3). Zero marks missing numeric coverage, not a low trait score. E = Extraversion, A = Agreeableness, C = Conscientiousness, ES = Emotional Stability, I = Intellect/Imagination.](figures/overall/all_model_coverage.pdf){width=96%}

## Data and Disclosure {-}

The accompanying package preserves all 500 main request records, raw responses, deterministic recovery modules, offline verifiers, unit tests, and Supplementary Tables S1 to S14 (`supplement.html`). The separate instruction-framing pilot (43 of 45 administrations) is archived separately and excluded from all findings reported here. A persistent public repository DOI has not yet been assigned. AI assistance was used for literature review, data collection, analysis, and writing.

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
