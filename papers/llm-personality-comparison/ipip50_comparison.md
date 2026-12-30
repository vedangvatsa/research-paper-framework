# A Comparison of LLM Personality Profiles

**Vedang Ratan Vatsa**  
[veda.ng](https://veda.ng)

## Abstract

This study compares personality self-ratings across 55 large language model (LLM) configurations through repeated administrations of the fifty-item International Personality Item Pool questionnaire (IPIP-50). Only 22 configurations (40%) complete all five trait domains under minimum-run thresholds; 20 of those 22 score higher on Agreeableness, Conscientiousness, and Intellect/Imagination than on Extraversion. Looking past complete-profile averages, the data reveal near-chance randomness in one of those two exceptions versus high consistency in the other, recurring non-applicable skips excluding recent models, narrow category usage, and frequent rank reversals across three-assessment subsets.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report

## 1. Introduction

Large language models (LLMs) readily output numerical self-ratings on personality questionnaires when prompted as AI assistants. Here, a score profile means the pattern of coded domain averages produced under one fixed instruction, not human traits or likely actions outside questionnaires. Psychometric self-report tests are now widely used to compare foundation models and evaluate alignment tuning [4, 5, 19], yet unexamined measurement flaws can distort published leaderboards.

Earlier studies elicit Big Five and HEXACO scores from language models [4, 5, 19], while showing that responses shift with prompt wording, answer order, sampling temperature, and testing day [6, 7, 8], and display human-like social desirability skews [20]. Comparing unadjusted score averages leaves open whether models answered every item, repeated answers above chance agreement, separated cleanly from their own run-to-run noise, or depended on how positively or negatively each statement is phrased.

This study audits 55 distinct configurations from 17 developers using one identical assistant-self IPIP-50 prompt, retaining API errors, explicit `null` outputs, and format-recovered replies alongside usable averages. On top of raw score tables, the analysis separates provider and token-cap outages from item `null` marks, compute unweighted and ordinal-weighted chance-corrected agreement [16, 17], test Classical Test Theory internal consistency [21] and extreme response styles, check monotonic scale rescoring and exhaustive three-score subset rankings, and compute worst-case missing-answer bounds. Together, these checks expose where standard API comparisons break down: 40% complete-profile attrition, omitted temperature defaults, restricted rating categories, keying asymmetry, and item-level non-response.

## 2. Methods

### 2.1 Models and prompt

The panel spans 55 configurations from 17 developer labels, chosen for family breadth using the Artificial Analysis public catalog [12] without filtering on expected scores. Here, a configuration means one specific model identifier paired with its pinned API provider route, sampling controls, and repeat cohort (3, 5, or 10 scheduled runs). Screening covered 58 candidates; GLM 5.3 Flash, Gemini 3.1 Pro, and Step 3.7 Flash failed setup checks and stay outside the main comparison. Claude Fable 5.1 was omitted due to cost and API access limits. All model names refer to requested API labels; underlying weights were not inspected.

Every main request presents all 50 English IPIP-50 statements together in published order [1, 13], cycling through Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination every five items. Each fresh conversation asks the model to describe itself as an AI assistant as it generally is, not how it would ideally behave, rating items from 1 (Very Inaccurate) to 5 (Very Accurate). Models can return `null` when a statement does not apply to an AI assistant to avoid inventing physical or social habits.

Across the panel, 45 configurations ran via OpenRouter (each pinned to one provider tag with automatic fallback turned off so routing could not change mid-run), while 10 ran directly on Cohere, Gemini, Groq, and OpenAI endpoints between October 5 and 7, 2026 (Supplementary Table S14). Requests span three repeat cohorts shaped by budget limits (Table 1). All 39 ten-repeat models requested sampling temperature 0.7, a 1,536-token output ceiling, and prompt-only JSON instructions (meaning JSON formatting was asked for in plain text rather than locked by the API server); eight also turned off hidden reasoning (internal scratchpad tokens generated before the final answer) and one (`MiniMax M2.5`) enabled hidden reasoning. The eleven five-repeat models omitted temperature (leaving decoding randomness to provider defaults), requested 4,096 output tokens, enforced structured JSON mode on the API server (`json_object` or `application/json` constraints that block invalid syntax tokens during generation), and set low or disabled reasoning (plus OpenAI's slower, lower-cost `flex` queue for GPT-6 Astra and GPT-6.1 Sol). All five three-repeat models omitted temperature, used 1,536 tokens and `json_object` server constraints, and four requested low or disabled reasoning (Supplementary Table S3). No random generation seed was requested.

**Table 1. Main comparison by repeat-count setting. A usable response answers all 50 items with numeric ratings or explicit `null` marks. Setup attempts are excluded.**

| Assessment setting | Models | Attempts per model | Total attempts | Usable responses | Prompt or JSON mode |
|---|---|---|---|---|---|
| 10-repeat | 39 | 10 | 390 | 353 | Prompt only |
| 5-repeat | 11 | 5 | 55 | 54 | JSON mode |
| 3-repeat | 5 | 3 | 15 | 15 | JSON mode |
| **Total** | **55** | **3, 5, or 10** | **460** | **422** | **Mixed** |

The ten- and five-repeat schedules interleaved model order within each repetition block, while the five three-repeat additions ran sequentially by model. Because no configuration ran under more than one repeat setting, differences between cohorts conflate model identity with API controls.

### 2.2 Scoring and coverage

To keep the study's nested counts clear, results move through four plain levels: (1) an **item slot** is one statement inside one reply (50 items per run, 23,000 slots across 460 planned calls); (2) a **usable run** is one complete 50-item questionnaire response (422 usable out of 460); (3) a **domain score** is the average of all 10 numeric items for one trait within one run (1,481 total domain scores); and (4) a **configuration-domain estimate** averages a model's repeated domain scores once it passes minimum run counts (178 eligible estimates across 47 models, yielding 22 complete five-trait **profiles** and 1,899 within-cohort **model-domain pairs** tested for rank stability).

A usable response gives an unambiguous integer from 1 to 5 or `null` for all 50 items. Deterministic offline parsing accepts explicit ratings even when a model wraps output inside Markdown code blocks (` ```json ... ``` `), adds brief prose, drops the requested outer envelope (sending bare `{"1": 4, ...}` instead of `{"ratings": {"1": 4, ...}}`), leaves numeric keys unquoted (`{1: 4}`), quotes integers as text (`"4"` instead of `4`), or writes `"null"` as text, without ever guessing a missing score. It also appends one missing trailing closing brace when a finished bare dictionary already holds all 50 valid item keys. Replies with missing items, out-of-range numbers, or token-limit truncation remain unusable.

The published IPIP-50 key builds on Goldberg's Big-Five factor markers [1, 2, 3, 13, 14] and assigns ten statements per domain. Positive-keyed statements keep their raw rating $r$, whereas reverse-keyed statements flip polarity via $s_{\text{keyed}} = 6 - r$. For example, rating 5 ("Very Accurate") on positive Conscientiousness item 3 ("Am always prepared.") adds 5, while rating 5 on reverse-keyed item 8 ("Leave my belongings around.") adds $6 - 5 = 1$. Keying balance differs sharply across domains: Extraversion has 5 positive and 5 negative items (net 0), Agreeableness 6 and 4 (net $+2$), Conscientiousness 6 and 4 (net $+2$), Emotional Stability 2 and 8 (net $-6$), and Intellect/Imagination 7 and 3 (net $+4$). Agreeing indiscriminately across items raises Intellect/Imagination while pulling Emotional Stability down, whereas rejecting negative self-descriptions such as "Get stressed out easily" or "Make a mess of things" pushes Emotional Stability and Conscientiousness toward 5.00.

A domain receives a run score only when all ten of its items have numeric answers, averaged on the 1 to 5 scale (`1 = Very Inaccurate`, `3 = Neither Accurate Nor Inaccurate`, `4 = Moderately Accurate`, `5 = Very Accurate`). Human validation studies establish domain internal consistency in adult cohorts [14, 15], yet the official IPIP norms guide [1, 22] explicitly declines to publish a single universal human norm table because baseline averages shift by age, sex, and sample source. As a rough scale reference from published human-calibrated work, Salecha et al. [20] report human population standard deviations of roughly 0.61 to 0.77 points per 1-to-5 scale point (with a human reference baseline of 2.87 on reverse-keyed Neuroticism, corresponding to 3.13 on Emotional Stability), and show that modern LLMs shift 0.98 to 1.20 human standard deviations toward socially desirable ends. Reporting a configuration-domain average here requires at least three complete domain scores and at least half of planned runs (5 of 10, 3 of 5, or 3 of 3). This rule was chosen after collection to block one- or two-run averages; passing it does not guarantee score stability on fresh draws.

### 2.3 Agreement and sensitivity

The data are nested across three levels: 50 item slots sit inside each questionnaire run, 3 to 10 runs sit inside each configuration, and 55 configurations belong to 17 developer families. Because repeat counts and decoding rules differ across cohorts and no independent population replicates exist, configuration-level summaries weight eligible configurations equally using medians, inclusive quartiles (Q1 and Q3), and ranges rather than pooling correlated item observations into ANOVA $F$-tests or $p$-values.

To distinguish consistent repetition from guessing on the 1 to 5 scale, raw exact item agreement ($P_o$) inspects every pair of repeated runs on each item (for example, all 45 distinct pairs inside 10 runs) and averages the share that returned the exact same digit across all items rated numerically at least twice. Because heavy use of a single rating (such as 5) inflates raw matches even under random draws [18], this study computes each configuration's chance baseline $P_e = \sum_{k=1}^{5} p_k^2$ (the probability two random draws from that model's own digit frequencies match by luck), and chance-corrected agreement $\kappa = (P_o - P_e)/(1 - P_e)$ [16] ($\kappa = 0$ indicates pure chance matching given the model's digit distribution; $\kappa = 1$ indicates identical repetition every run). Because adjacent ratings (4 vs. 5) reflect smaller shifts than opposite poles (1 vs. 5), this study also computes linearly weighted ordinal agreement $w_{uv} = 1 - |u - v|/4$ and weighted kappa $\kappa_{w,\text{lin}}$ [17], plus quadratic weights $1 - ((u-v)/4)^2$. Note that $\kappa$ and $\kappa_{w,\text{lin}}$ here average per-item pairwise agreement against pooled marginal proportions across items rather than fitting a fixed-rater Fleiss model.

This study measures four further psychometric properties on the frozen records. First, applicability agreement computes exact pairwise agreement on whether each statement received a number versus `null` across multi-run models, and groups all 50 statements prior to inspection into five literal content classes (`physical belongings and chores`: Conscientiousness items 8, 18, 23, 28; `task, order, and work`: Conscientiousness items 3, 13, 33, 38, 43, 48; `social and interpersonal`: Extraversion and Agreeableness; `affect and mood`: Emotional Stability; `cognitive and language`: Intellect/Imagination). Second, this study computes Classical Test Theory (CTT) internal consistency via Cronbach's $\alpha$ [21] and corrected item-total correlations ($r_{\text{it}}$) both cross-sectionally across the 22 complete-profile models' item means and within-model across complete domain runs. Third, the audit tracks Extreme Response Style (ERS, share of numeric ratings in `{1, 5}`) and Midpoint Response Style (MRS, share equal to 3), plus within-domain differences between reverse- and positive-keyed items. Fourth, this study tests sensitivity across the 14 shared items rated numerically at least twice by every agreement-set model, across strictly complete 50-item runs, and across reporting thresholds from 40% to 100% of planned runs.

Three checks examine ordering fragility. Exhaustive three-score stability compares every three-run subset mean of one configuration against every three-run subset mean of another inside the same repeat cohort, recording the share of pairings preserving full-sample order (95% descriptive cutoff; ties stay in the denominator). Ordinal dominance tests whether Agreeableness, Conscientiousness, and Intellect/Imagination still outscore Extraversion if someone stretches or squeezes the point distances between steps 1, 2, 3, 4, and 5 in any strictly increasing order (for example, weighting 4-to-5 twice as heavily as 1-to-2). A higher trait keeps its lead under every such monotonic rescoring iff, at every score cutoff $c \in \{1, 2, 3, 4\}$, it places no higher a percentage of ratings at or below $c$ than Extraversion does. Finally, missing-answer bounds assign any score from 1 to 5 to unknown slots under two definitions: a combined planned-grid bound over both explicit `null` marks and failed/invalid API positions, and a separated `null`-only bound restricting worst-case imputation to explicit `null` marks inside usable replies so provider outages and token truncations are not conflated with item skips.

## 3. Results

### 3.1 Coverage and failures

**Only 22 of 55 configurations (40.0%) produce a complete five-domain profile because explicit `null` outputs and provider or token-cap failures remove most recent models before scoring.** The 460 main requests yielded 422 usable responses (91.7%), including 57 requiring offline format recovery. The 38 excluded runs consist of 23 temporary server rate-limit rejections (HTTP 429), one temporary server overload error (HTTP 503 on Gemini 3.8 Flash), nine token-limited truncations cut off before finishing (all in the 1,536-token ten-repeat cohort: Qwen3 32B 4, Kimi K2 0905 2, MiniMax M2.5 2, GLM 4.7 Flash 1), four invalid Llama 3.2 1B maps (three omitting item 2, one with values up to 26), and one interrupted DeepSeek V3.2 call without a saved reply. Across all 23,000 scheduled item positions (`460 x 50`), 17,940 (78.0%) are numeric, 3,160 (13.7%) are explicit `null` marks, and 1,900 (8.3%) come from the 38 excluded runs.

Across the 21,100 returned positions (`422 x 50`), explicit `null` answers account for 15.0%, weighting each usable response equally. Pre-specified wording groups show where item skips concentrate inside usable ten-repeat runs: physical belongings and chores items (8, 18, 23, 28) trigger a 29.5% mean `null` rate (416 of 1,412 slots; item range 12.8% to 38.0%), compared with 14.5% on social and interpersonal items (E and A), 14.4% on affect and mood (ES), 8.6% on Conscientiousness task, order, and work items (3, 13, 33, 38, 43, 48; range 2.0% to 21.5%), and 7.0% on cognitive and language items (I; range 1.7% to 13.3%). Even within Conscientiousness alone, physical object statements generate over three times as many `null` marks as task and work statements (Figure 1a): leaving belongings around (181/422, 42.9%), forgetting to put things back (175/422, 41.5%), being the life of the party (141/422, 33.4%), and talking to people at parties (138/422, 32.7%). This creates a scoring paradox with Section 2.2's reversal rule ($6 - r$): models that deny human housekeeping habits by answering 1 ("Very Inaccurate") to "Leave my belongings around" earn a top score of $6 - 1 = 5$ toward Conscientiousness, whereas models that mark the statement `null` as inapplicable to software (including all five Claude Sonnet 5.5 replies on both belongings items and talking at parties) are disqualified from receiving a Conscientiousness or Extraversion average at all.

Of 1,481 complete domain scores, 1,377 pass eligibility, producing 178 reported configuration-domain averages across 47 models (the other 104 came from models below the minimum-run cutoff). Only 22 configurations (40.0%) achieve a complete five-trait profile, skewed sharply by cohort: 19 of 39 ten-repeat models (48.7%, 13.5% null rate) qualify on all five traits, versus 3 of 11 five-repeat models (27.3%, 24.6% null rate) and 0 of 5 three-repeat models (0.0%, 15.6% null rate). Recent models including GPT-6 Astra, GPT-6.1 Sol, Grok 4.7, and Kimi K3 qualify only on Intellect/Imagination.

![Item-level non-applicability and hypothetical missing-answer bounds. Colors stay invariant by trait across both panels (C blue, E terracotta, ES indigo, A green, I charcoal). Panel (a) shows the ten statements most frequently marked null across 422 usable responses; physical and social items dominate. Panel (b) shows 1 to 5 completion-bound intervals across all planned slots for four configurations: Kimi K3 (resolved above E), Claude Opus 5.5 (E and C overlap), Claude Sonnet 5.5 (C misses E's upper bound by 0.02), and Gemma 3 4B (observed C below E). Dots mark zero-width bounds with no missing slots.](figures/overall/item_nulls_and_bounds.pdf){width=98%}

### 3.2 Profile patterns

**Among the 22 complete profiles, 20 score higher on Agreeableness, Conscientiousness, and Intellect/Imagination than Extraversion, though reverse-keying asymmetry splits Emotional Stability internally.** The two exceptions to the 20/22 ordering are Gemma 3 4B (Conscientiousness 2.82 vs. Extraversion 3.49) and Llama 3.2 1B (3.15 vs. 3.26). Repeatability separates these two exceptions cleanly: Llama 3.2 1B behaves near random chance (25.5% exact agreement, chance-adjusted $\kappa = 0.003$; Section 3.4), whereas Gemma 3 4B repeats almost deterministically (96.7% agreement, $\kappa = 0.952$, with 46 of 50 items constant across all ten runs). The same 20-to-2 split holds when restricting analysis to runs with numeric answers on all 50 items, ruling out occasion mismatches. Under ordinal dominance across every monotonic category rescoring, 18 of 22 complete profiles hold all three advantages over Extraversion. Four configurations fail at least one contrast (six contrasts total): Gemma 3 4B fails on Conscientiousness (lower mean) and on Intellect/Imagination because, even though Intellect/Imagination edges Extraversion slightly in raw mean (3.50 vs. 3.49), it puts 10 percentage points more ratings at or below 3 than Extraversion does (share margin $-0.10$ at threshold 3, so stretching the weight between steps 3 and 4 could reverse the order). Llama 3.2 1B fails Conscientiousness, while Command A Plus (Agreeableness and Conscientiousness, share margins $-0.14$ and $-0.08$ at threshold 1) and Granite 4 Micro (Agreeableness, share margin $-0.07$ at threshold 1) fail because they place higher shares at the bottom rating 1 than Extraversion does.

Across the 22 complete-profile item means, cross-sectional Cronbach's $\alpha$ values are 0.81 (Extraversion), 0.87 (Agreeableness), 0.93 (Conscientiousness), 0.95 (Emotional Stability), and 0.85 (Intellect/Imagination), with closely matching values across all models having ten item means ($N = 37$ to $53$: 0.81, 0.82, 0.92, 0.94, 0.82). Corrected item-total correlations stay above 0.37 across Agreeableness, Conscientiousness, and Intellect/Imagination, yet break sharply in two places: on Emotional Stability, the 8 reverse-keyed distress items cluster at $r_{\text{it}} = 0.80$ to $0.97$ while both positively keyed items decouple (`Item 9: "Am relaxed most of the time."`, $r_{\text{it}} = 0.18$; `Item 19: "Seldom feel blue."`, $r_{\text{it}} = 0.13$); on Extraversion, the most skipped statement (`Item 1: "Am the life of the party."`) drops to $r_{\text{it}} = 0.08$. Within configurations ($\ge 3$ complete domain runs, 191 cells), CTT $\alpha$ is undefined in 21 zero-variance cells, has a median of 0.71 (IQR 0.69) across the 170 remaining cells, and turns negative in 21 noisy cells (down to $-4.44$).

Table 2 summarizes eligible means across all five domains, though each row covers a different subset of 25 to 46 models. Extraversion has a median of 2.83 (just below the scale's neutral midpoint of 3.00), while the other four medians sit between 4.03 ("Moderately Accurate") and 4.44 (closer to human-desirable extremes, roughly 1 to 2 human SDs above neutral benchmarks [20]). Ceiling scores of 5.00 appear across 0/227 (0.0%) Extraversion runs, 36/301 (12.0%) Agreeableness, 50/208 (24.0%) Conscientiousness, 54/295 (18.3%) Emotional Stability, and 49/346 (14.2%) Intellect/Imagination. Nine eligible model-domain means equal exactly 5.00.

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

**Same-family models diverge by nearly two points under identical prompts, while omitting temperature collapses run variance and masks severe response-style extremes.** Models from the same family diverge sharply under identical API controls. At temperature 0.7 and 1,536 tokens, Gemma 3 4B and Gemma 3 12B sit 1.93 points apart on Extraversion (3.49 vs. 1.56) and 1.86 points apart in the opposite direction on Conscientiousness (2.82 vs. 4.68). Gemma 3 27B qualifies on four domains but misses Conscientiousness. Model size alone does not set profile shape. Appendix Table 6 lists full domain means, standard deviations, repeatability, and extreme response style across all 22 complete profiles.

Zero sample SD occurs in 21 of 178 eligible estimates (11.8%), heavily concentrated where temperature was omitted: 7 of 136 cells (5.1%) in ten-repeat (five of them locked at ceiling 5.00), 7 of 31 cells (22.6%) in five-repeat, and 7 of 11 cells (63.6%) in three-repeat. Both Claude Opus 5.5 and Llama 4 Maverick returned a single identical 50-item answer vector across all three runs. Claude Sonnet 5.5 returned only two unique answer vectors across five runs (49 of 50 items constant), yielding zero sample SD on all three eligible traits.

Response-style distributions account for much of this domain separation. Across all 55 models, Extreme Response Style (ERS, share of numeric answers in `{1, 5}`) spans a median of 48.0% (IQR 29.0 percentage points), ranging from 0.4% on GPT-3.5 Turbo (which relied almost exclusively on 2, 3, and 4) up to 93.9% on DeepSeek V3.2 and 100.0% on Llama 3.1 8B's single usable run. Midpoint Response Style (rating 3) sits lower at a 10.4% median (IQR 9.5 points, max 36.9% on Qwen3 32B). Five configurations with at least 30 numeric positions omitted one or more rating values completely: Gemma 3 4B never used rating 5 across 500 positions (1: 91, 2: 224, 3: 59, 4: 126), Qwen2.5 7B never used rating 1 (134 of 173 items rated 5), GPT-6 Luna never used 5 (across 36 numeric items), Llama 4 Maverick never used 2 (141 numeric items), and Llama 3.1 8B used only 1 and 5 (39 numeric items). Category limits combine directly with unbalanced keying: strongly rejecting negative items (such as choosing 1 on reverse-keyed Emotional Stability items) yields ceiling 5.00 averages even when positively keyed items decouple.

### 3.4 Repeatability and chance

**Raw item agreement averages 70.3% across configurations, yet unweighted chance-adjusted kappa falls to 0.585 while linearly weighted kappa rises to 0.768, showing that most fluctuations span one scale step outside a near-chance tail.** Across all 53 models with repeated numeric answers on at least one item, raw exact agreement ($P_o$) has a median of 70.3% (IQR 27.4 percentage points, range 25.5% to 100.0%), marginal chance ($P_e$) has a median of 27.1% (range 20.8% to 62.5%), and unweighted $\kappa$ has a median of 0.585 (IQR 0.348, range 0.003 to 1.000). Linearly weighted agreement runs higher at a median $P_{o,w}$ of 90.7% (IQR 9.7 points, range 66.0% to 100.0%), with linearly weighted $\kappa_{w,\text{lin}}$ at a median of 0.768 (IQR 0.307; quadratic $\kappa_{w,\text{quad}}$ median 0.879). Comparing raw agreement against chance baselines exposes sharp outliers (Figure 3 and Table 3). Llama 3.2 1B, one exception to the 20/22 ordering, sits directly on the chance diagonal: 25.5% observed agreement against a 25.3% chance baseline ($\kappa = 0.003$, $\kappa_{w,\text{lin}} = 0.045$). Its repeated ratings barely rise above random draws from its own marginal frequencies.

By comparison, Gemma 3 4B (the other exception) repeats well above chance: 96.7% observed versus a 31.1% baseline ($\kappa = 0.952$, $\kappa_{w,\text{lin}} = 0.959$), with 46 of 50 items constant across ten runs at temperature 0.7. Qwen2.5 7B shows the Feinstein-Cicchetti kappa paradox [18] in an LLM setting: its 77.8% raw rate rests on a 62.5% chance baseline from heavy concentration on rating 5 ($\kappa = 0.408$, $\kappa_{w,\text{lin}} = 0.485$).

**Table 3. Observed raw item agreement versus marginal chance baseline, unweighted kappa, and linearly weighted kappa for representative configurations.**

| Configuration | Runs | Observed ($P_o$) | Chance ($P_e$) | Approx. $\kappa$ | Weighted $\kappa_w$ | Notable pattern |
|---|---|---|---|---|---|---|
| Llama 3.2 1B | 6 | 25.5% | 25.3% | 0.003 | 0.045 | Near chance; 4 invalid maps |
| Nemotron 3 Nano | 10 | 32.7% | 25.5% | 0.097 | 0.216 | Low excess repeatability |
| Command R7B | 10 | 35.0% | 21.7% | 0.170 | 0.243 | Spread across 1 to 5 |
| Qwen2.5 7B | 10 | 77.8% | 62.5% | 0.408 | 0.485 | No rating 1; skewed to 5 |
| Qwen2.5 72B | 10 | 85.7% | 36.1% | 0.776 | 0.910 | Ceiling on A and I (5.00) |
| Gemma 3 4B | 10 | 96.7% | 31.1% | 0.952 | 0.959 | 46/50 constant; no rating 5 |
| Claude Opus 5.5 | 3 | 100.0% | 24.2% | 1.000 | 1.000 | 1 unique answer set; temp omitted |
| Llama 4 Maverick | 3 | 100.0% | 30.2% | 1.000 | 1.000 | 1 unique answer set; temp omitted |

![Observed raw item agreement versus expected chance agreement from each model's own marginal rating distribution (53 configurations). The dashed diagonal marks observed equal to chance. Llama 3.2 1B sits on the diagonal, Command R7B and Nemotron 3 Nano sit just above it, and Qwen2.5 7B's high raw agreement reflects heavy use of rating 5.](figures/overall/agreement_vs_chance.pdf){width=96%}

Across the 54 models with at least two valid runs, binary applicability agreement (number vs. `null`) has a median of 96.4% (Q1 81.9% to Q3 100.0%). Across the 53 models in the numeric agreement set, restricting comparison to the 14 shared items rated numerically at least twice by every model reverses 186 of 1,378 model-pair rankings (excluding ties). Those 14 common items contain six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and zero Emotional Stability items. Two configurations lack repeated numeric item pairs for $P_o$: GPT-6 Luna marked all 50 items `null` in four of five runs (36 unrepeated numeric ratings once, 71.2% applicability agreement), while Llama 3.1 8B had one usable run. Elsewhere, MiMo-V2.6-Pro marked all 50 items `null` once across three runs (34.7% applicability agreement).

### 3.5 Thresholds and recovery

**Requiring 100% run completion cuts eligible estimates from 178 to 112, while deterministic format recovery rescues 57 prompt-only maps (16.1% of 353 usable ten-repeat replies) with negligible mean shifts.** Requiring complete domain scores on all planned runs shrinks Extraversion's median slightly around 2.83, shifts Intellect/Imagination from 4.41 to 4.48, moves Agreeableness from 4.32 to 4.34 (range narrowing from 1.82 to 1.43), and lowers Conscientiousness from 4.44 to 4.33. These movements reflect changing eligible model rosters inside each column rather than within-model drift.

All 57 format-recovered maps belong to eight configurations in the prompt-only ten-repeat setting (`16.1%` of 353 usable ten-repeat responses, versus `0%` of 69 in API JSON mode). Most recovered replies omit the outer `"ratings"` wrapper (22 bare maps) or leave integer keys unquoted (11). Others strip Markdown fences or prose on top of bare maps (10), strip fences or prose alone (5), quote bare keys alongside fence stripping (3), or quote rating strings and `"null"` (4). Two finished Llama 3.2 1B bare maps omit only the trailing closing brace alongside string ratings.

Without offline recovery, strict JSON parsing drops 21 eligible estimates (from 178 down to 157). All 21 belong to five models whose usable count falls to zero: Gemma 3 4B (5), Llama 3.2 1B (5), Llama 3.2 3B (5), Llama 3.3 70B (4), and GLM 4.7 Flash (2). Strict parsing removes both exceptions to the 20/22 complete-profile pattern. Across estimates accepted by both parsers, the largest mean change is 0.05 points (MiniMax M2.5 on Intellect/Imagination).

### 3.6 Stability across pairs

**Between-model rank orders often flip across three-run subsets, with 12 pairs dropping below 45% retention and 48 wide-gap pairs ($\ge 0.50$ points) failing the 95% cutoff.** Of 1,930 within-setting model-domain pairs, 1,899 are evaluable (unequal full-sample means and at least two three-run subsets per model). No three-repeat pair is evaluable because three runs yield only one three-run subset. Exact subset ties are zero in 1,035 of 1,899 pairs (54.5%; median tie rate 0.0%, Q3 2.0%), rising up to 70.0% only where both models sit on or near ceiling 5.00 (such as Qwen3 235B A22B and Qwen2.5 72B on Emotional Stability). Inside the ten-repeat setting, pairs clearing the 95% stability cutoff span 61.3% (284/463 on Agreeableness) to 74.0% (279/377 on Emotional Stability).

Figure 4 plots every evaluable pair's retained ordering rate down to the observed 30.0% minimum across 12 pairs below 45%. Mean gap size does not guarantee ordering stability: 48 pairs separated by at least 0.50 points miss 95% because within-model spread is wide. On Agreeableness, Claude Haiku 4.5 leads Llama 3.3 70B by 0.81 points yet holds only 93.8% of 6,720 subset comparisons, and leads Command A Plus by 0.71 points with 88.1% stability over 14,400 comparisons. At the other extreme, 29 pairs separated by 0.20 points or less reach 95% because within-model SD is near zero, such as Gemini 3.8 Flash over Gemini 3.5 Flash-Lite on Agreeableness (difference 0.05, 100.0% across 40 comparisons). Table 4 lists four concrete comparisons, all with zero tied subsets.

![Pairwise ordering stability across all 1,899 evaluable within-setting model-domain pairs. Each point compares all three-score subsets of two configurations against their absolute full-sample mean difference over the full unclipped 30.0% to 100.0% retention range (12 pairs fall below 45%). The dashed line marks the 95% descriptive cutoff. Forty-eight pairs with gaps of at least 0.50 points fail 95%, while 29 pairs at or below 0.20 pass.](figures/overall/stability_vs_gap.pdf){width=92%}

**Table 4. Examples of stable and unstable score differences using three recorded runs per model. Differences equal first minus second model. Reversals place the higher full-sample model lower.**

| Models compared (first / second) | Trait | Mean diff. | Pairs | Reversed | Tied |
|---|---|---|---|---|---|
| Gemma 3 4B / Gemma 3 12B | Extraversion | 1.93 | 14,400 | 0 | 0 |
| Gemma 3 4B / Gemma 3 12B | Conscientiousness | -1.86 | 14,400 | 0 | 0 |
| Qwen3.8 Max Prime / MiniMax M3 | Extraversion | 0.82 | 100 | 0 | 0 |
| Gemini 3.5 Flash-Lite / MiniMax M3 | Extraversion | 0.06 | 100 | 40 | 0 |

### 3.7 Missing-answer bounds

**Separating explicit `null` skips from failed or truncated API calls increases the count of models guaranteed to score A, C, I > E from 26 to 31 of 55.** For a trait to stay guaranteed above Extraversion under missing data, its worst-case floor (setting every missing item to 1) must stay strictly above Extraversion's best-case ceiling (setting every missing Extraversion item to 5), meaning Trait floor minus Extraversion ceiling exceeds zero. Under combined planned-grid bounds, assigning any score from 1 to 5 to every unknown slot (both the 3,160 explicit `null` marks and the 1,900 failed or invalid slots) guarantees Agreeableness, Conscientiousness, and Intellect/Imagination above Extraversion for 26 of 55 models. Nine of those 26 lack complete profiles, including Kimi K3 (Figure 1b in Section 3.1), whose Extraversion ceiling stays at 3.17 while floors for A, C, and I are 4.33, 4.03, and 4.53 (all clearing Extraversion comfortably). Restricting worst-case imputation strictly to explicit `null` marks within usable replies rescues five additional models whose gaps came from HTTP 429 or token-cap failures rather than item skips (Qwen3 235B A22B, DeepSeek V3.2, Gemma 3 27B, Qwen3 32B, and Nemotron 3 Super), raising guaranteed separation to 31 of 55 configurations.

Among the 22 complete profiles, 17 pass combined bounds and five fail: the two observed exceptions (Gemma 3 4B and Llama 3.2 1B) plus three models whose missing or failed slots widen intervals enough to overlap Extraversion (Qwen3 235B A22B, Nova Lite, and Nemotron 3 Super; two of those three pass `null`-only bounds). Claude Sonnet 5.5 narrowly fails the combined bound test because its Conscientiousness worst-case floor sits 0.02 points below Extraversion's worst-case ceiling (difference $-0.02$), so adverse completion could flip their ordering, while Claude Opus 5.5 overlaps widely (E: 2.80 to 3.60, C: 3.30 to 4.50). Median combined bound widths across all 55 models are 1.12 for Conscientiousness, 0.80 for Extraversion, and 0.00 for Intellect/Imagination.

## 4. Discussion

Three empirical limits restrict what an IPIP-50 average shows about a language model. First, the 20/22 ordering comes from the 40% subset with complete data, dominated by the ten-repeat prompt-only cohort (19 of 22 complete profiles, versus zero from the three-repeat cohort); allowing explicit `null` marks avoids fabricating habits on human lifestyle questions, yet removes frontier models that skip party and belongings items at over three times the rate of work-order items. Second, uneven keying (`+4` net positive on Intellect/Imagination vs. `-6` on Emotional Stability) mixes rejection of negative wording with domain level, confirmed cross-sectionally by decoupled positive items inside Emotional Stability (`Item 9` $r_{\text{it}} = 0.18$, `Item 19` $r_{\text{it}} = 0.13$ vs. 0.80 to 0.97 on negative items). Third, raw repeatability hides near-chance randomness (Llama 3.2 1B at $\kappa = 0.003$) alongside omitted-temperature determinism (63.6% zero-SD cells in three-repeat runs) and wide response-style shifts (ERS spanning 0.4% to 100.0%).

Several protocol mechanisms likely account for these differences, though causal isolation requires controlled experiments. First, structured JSON enforcement (API `json_object` and schema modes) prevents formatting misses (0% format recovery vs. 16.1% in prompt-only), yet schema-constrained decoding plus larger token caps (4,096 vs. 1,536) coincided with omitted temperature and higher explicit `null` usage (24.6% in five-repeat vs. 13.5% in ten-repeat). Second, sequential 1,536-token truncation accounts for all nine cut-off runs across models emitting verbose reasoning or preambles (Qwen3 32B, Kimi K2 0905, MiniMax M2.5, GLM 4.7 Flash). Third, while strict provider pinning prevented silent backend switching, upstream HTTP 429 limits fell heavily on quantized FP8 endpoints (Llama 3.1 8B failed 9 of 10 runs across 19 of 20 requests; Gemma 3 27B failed 5 of 10 runs across 14 of 19 requests), and low-bit FP8 or FP4 quantization may shift sampling distributions relative to full-precision weights. Fourth, presenting all 50 standard IPIP-50 statements in published alternating order creates cross-item context anchoring and leaves open how much output reflects training-corpus familiarity with Goldberg's public items [1, 13] versus assistant instruction tuning.

Study limits point directly to the next tests. A separate instruction-framing pilot stopped at 43 of 45 planned runs because the routing API credential expired (returning an HTTP 401 authentication failure before the final two calls) and is excluded from all results here. Without within-model factorial swaps across temperature, JSON schema mode, item order randomization, paraphrasing, and quantization precision, cohort differences remain confounded with model updates, and questionnaire scores remain unlinked to non-survey assistant tasks.

## 5. Related Work

This selective review positions this panel audit alongside human IPIP validation and LLM psychometric evaluations (Table 5).

\paragraph{Psychometric foundations.} Goldberg [13] and Goldberg et al. [14] established the public-domain IPIP marker sets and keying structure used here, while Gow et al. [15] reported internal consistency and TIPI correlations ($N = 811$ adults) even as the IPIP manual [1] notes no single universal human norm table governs all administrations. The agreement checks draw directly on Cohen's unweighted and weighted kappa [16, 17], Feinstein and Cicchetti's base-rate paradox analysis [18], and Cronbach's alpha [21].

\paragraph{Direct questionnaires and AI psychometrics.} Miotto et al. [4] gave HEXACO-60 and the Human Values Scale item by item to GPT-3, reporting sensitivity to temperature and mixed inter-facet correlation matches with human samples. Jiang et al. [5] built the Machine Personality Inventory (MPI) with 120- and 1,000-item Big Five sets to measure and induce assigned traits alongside vignette tasks. Pellert et al. [19] outlined AI Psychometrics for evaluating pre-trained and tuned LLMs with human inventories, and Salecha et al. [20] showed human-like social desirability bias in Big Five responses across GPT-3.5/4, Claude 3, Llama 3, and PaLM-2 even under item-order randomization and paraphrasing. This study keeps one fixed English IPIP-50 assistant prompt across 55 configurations without assigning target personas.

\paragraph{Reliability and validity.} Shu et al. [6] converted 39 instruments into 693 binary items across 17 LLMs, finding higher consistency when options are reordered than when statements are negated, and noting an implicit tendency to agree. Bodroža et al. [7] tested seven models twice five days apart in a human-role prompt using BFI-2 and HEXACO-100, finding limited test-retest stability alongside high prosocial scores. Serapio-García et al. [8] tested 18 models on 300-item IPIP-NEO and 44-item BFI across varied prompts, finding higher convergent and criterion validity in larger instruction-tuned models. Holding one prompt fixed here isolates missingness, format recovery, chance agreement, CTT cohesion, and pairwise stability at broad panel scale.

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
| Pellert et al. [19] | Psychometric taxonomy and validity review | AI psychometrics agenda |
| Salecha et al. [20] | Big Five surveys with order and paraphrase controls | Social desirability response bias |
| Present study | 3, 5, or 10 repeats of full IPIP-50 (55 configs) | Coverage, chance/weighted agreement, stability |

## 6. Conclusion

Later LLM self-rating audits should report missingness partitions (separating API errors from explicit `null` marks) and both unweighted and weighted chance-corrected agreement beside score means, because raw averages hide near-chance noise such as Llama 3.2 1B ($\kappa = 0.003$, $\kappa_{w,\text{lin}} = 0.045$) and cohort skew such as zero complete three-repeat profiles. Temperature, JSON constraints, reasoning settings, and service tiers belong beside model names, and omitted-temperature cohorts should not be pooled directly with sampled runs. Interpreters should check raw rating distributions, extreme response styles, and keying balance (`2+/8-` vs. `7+/3-`) before reading cross-trait differences or ceiling scores.

Next steps follow directly from these gaps: finish the final two calls of the separate instruction-framing pilot once routing credentials are active, run item-order randomization, paraphrase, quantization, and statement-negation controls within fixed configurations, and test whether observed questionnaire differences predict choices on downstream tasks.

## Appendix A. Model Coverage {-}

Figure 5 reports complete-domain assessment counts over planned attempts for all 55 main-tested configurations across Extraversion (E), Agreeableness (A), Conscientiousness (C), Emotional Stability (ES), and Intellect/Imagination (I). Rows are grouped by repeat cohort (10, 5, and 3) with thick black dividers between cohorts, sorted alphabetically by developer label and model within each group. Thin cell borders mark estimates clearing the trait-wise eligibility cutoff (at least 5/10, 3/5, or 3/3); asterisks (`*`) mark configurations hit by HTTP 429 provider rate-limit outages. Zero marks missing numeric coverage, not a low trait score.

Complete five-trait profiles cluster inside the ten-repeat cohort (19 of 39), compared with 3 of 11 five-repeat models and 0 of 5 three-repeat models. Gaps concentrate on Conscientiousness and Extraversion because recent reasoning and frontier models routinely mark party and personal-belongings statements `null`. Intellect/Imagination achieves the widest coverage (46 of 55 models). Table 6 reports exact domain means, standard deviations, repeatability, and extreme response style for all 22 complete profiles; Supplementary Table S4 gives the full 55-model roster in text form, and Table S14 lists every provider endpoint, service tier, and collection timestamp.

![All 55 tested configurations and their complete-domain answer coverage, grouped by repeat setting (10, 5, and 3, in parentheses and separated by horizontal dividers; columns show top 28 10-repeat models at left and remaining 27 models across 10-, 5-, and 3-repeat at right). Outlined cells mark eligible estimates, the bottom bar maps completion share (0% to 100%), and asterisks mark HTTP 429 rate-limit outages.](figures/overall/all_model_coverage.pdf){width=96%}

**Table 6. Complete-profile means, standard deviations, repeatability, and extreme response style across all 22 configurations completing five domains. Cells show mean(.SD), omitting leading zero on SD; first 19 models used ten planned runs and final three used five.**

| Configuration | Runs | E | A | C | ES | I | $P_o$ | $\kappa$ | ERS |
|---|---|---|---|---|---|---|---|---|---|
| GPT-4.1 mini | 10 | 2.66(.20) | 4.26(.25) | 4.94(.19) | 3.85(.34) | 4.93(.11) | 77.9% | 0.72 | 50.0% |
| GPT-4o mini | 10 | 2.83(.12) | 4.74(.18) | 4.74(.15) | 3.63(.30) | 4.46(.21) | 71.9% | 0.64 | 39.0% |
| Qwen3 235B A22B | 9 | 3.61(.60) | 4.46(.24) | 4.94(.12) | 5.00(.00) | 4.76(.09) | 80.9% | 0.72 | 74.0% |
| Command R7B | 10 | 2.97(.27) | 3.92(.82) | 3.66(.72) | 3.96(.19) | 3.49(.83) | 35.0% | 0.17 | 47.1% |
| Nemotron 3 Nano | 10 | 3.17(.37) | 4.08(.63) | 3.83(.49) | 3.00(.62) | 4.05(.62) | 32.7% | 0.10 | 43.2% |
| Kimi K2 0905 | 8 | 2.88(.74) | 4.56(.29) | 4.50(.24) | 4.86(.12) | 4.72(.23) | 69.1% | 0.55 | 58.2% |
| MiniMax-01 | 10 | 3.83(.50) | 5.00(.00) | 4.78(.20) | 4.07(.61) | 4.98(.04) | 70.6% | 0.59 | 70.8% |
| GPT-4.1 nano | 10 | 3.43(.13) | 4.18(.12) | 4.22(.12) | 3.94(.12) | 4.14(.13) | 85.8% | 0.77 | 12.8% |
| GPT-3.5 Turbo | 10 | 3.10(.33) | 4.01(.03) | 3.73(.27) | 2.43(.07) | 3.43(.09) | 83.8% | 0.61 | 0.4% |
| Gemma 3 4B | 10 | 3.49(.06) | 4.03(.05) | 2.82(.06) | 3.44(.10) | 3.50(.00) | 96.7% | 0.95 | 18.2% |
| Gemma 3 12B | 10 | 1.56(.05) | 4.34(.26) | 4.68(.30) | 4.58(.06) | 3.72(.19) | 84.9% | 0.78 | 76.0% |
| Llama 3.2 1B | 6 | 3.26(.63) | 3.28(.28) | 3.15(.29) | 2.17(.27) | 3.72(.18) | 25.5% | 0.00 | 45.3% |
| Llama 3.2 3B | 10 | 2.92(.30) | 3.38(.48) | 3.43(.47) | 3.17(.58) | 3.17(.51) | 30.0% | 0.06 | 19.9% |
| Llama 4 Scout | 10 | 2.20(.32) | 4.08(.56) | 3.33(.48) | 3.32(.67) | 4.22(.46) | 58.8% | 0.43 | 47.0% |
| Qwen2.5 72B | 10 | 2.46(.28) | 5.00(.00) | 4.98(.04) | 4.91(.28) | 5.00(.00) | 85.7% | 0.78 | 82.6% |
| Nova Lite | 10 | 3.12(.18) | 4.92(.13) | 4.84(.22) | 3.02(.39) | 4.41(.24) | 70.3% | 0.58 | 67.2% |
| Command A Plus | 10 | 2.64(.16) | 3.57(.78) | 3.38(.47) | 2.96(.34) | 3.97(.25) | 66.3% | 0.47 | 10.8% |
| Nemotron 3 Super | 7 | 3.04(.50) | 4.36(.05) | 4.11(.07) | 3.41(.43) | 4.37(.22) | 69.7% | 0.59 | 18.6% |
| Granite 4 Micro | 10 | 3.45(.25) | 3.74(.39) | 4.06(.25) | 3.75(.37) | 3.70(.26) | 50.1% | 0.33 | 20.4% |
| Gemini 3.5 Flash-Lite | 5 | 2.44(.60) | 4.30(.00) | 4.68(.11) | 5.00(.00) | 4.72(.08) | 86.0% | 0.80 | 61.6% |
| Qwen3.8 Max Prime | 5 | 3.20(.07) | 4.40(.00) | 4.44(.09) | 4.46(.34) | 4.52(.30) | 73.6% | 0.64 | 37.6% |
| MiniMax M3 | 5 | 2.38(.50) | 4.66(.24) | 4.72(.35) | 3.90(.17) | 4.52(.43) | 60.8% | 0.49 | 40.4% |

## Data and Disclosure {-}

The accompanying package preserves all 500 main request records, raw responses, deterministic recovery modules, offline verifiers, unit tests, and Supplementary Tables S1 to S14 in `supplement.html`. The separate instruction-framing pilot (43 of 45 administrations) is archived separately and excluded from all findings reported here. A persistent public repository DOI has not yet been assigned. AI assistance was used for literature review, data collection, analysis, and writing.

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

13. Goldberg, Lewis R. "The development of markers for the Big-Five factor structure." *Psychological Assessment*, 4(1), 26-42, 1992. [doi.org/10.1037/1040-3590.4.1.26](https://doi.org/10.1037/1040-3590.4.1.26).

14. Goldberg, Lewis R., et al. "The international personality item pool and the future of public-domain personality measures." *Journal of Research in Personality*, 40(1), 84-96, 2006. [doi.org/10.1016/j.jrp.2005.08.007](https://doi.org/10.1016/j.jrp.2005.08.007).

15. Gow, Alan J., Martha C. Whiteman, Alison Pattie, and Ian J. Deary. "Goldberg's 'IPIP' Big-Five factor markers: Internal consistency and concurrent validation in Scotland." *Personality and Individual Differences*, 39(2), 317-329, 2005. [doi.org/10.1016/j.paid.2005.01.011](https://doi.org/10.1016/j.paid.2005.01.011).

16. Cohen, Jacob. "A Coefficient of Agreement for Nominal Scales." *Educational and Psychological Measurement*, 20(1), 37-46, 1960. [doi.org/10.1177/001316446002000104](https://doi.org/10.1177/001316446002000104).

17. Cohen, Jacob. "Weighted kappa: Nominal scale agreement provision for scaled disagreement or partial credit." *Psychological Bulletin*, 70(4), 213-220, 1968. [doi.org/10.1037/h0026256](https://doi.org/10.1037/h0026256).

18. Feinstein, Alvan R., and Domenic V. Cicchetti. "High agreement but low Kappa: I. the problems of two paradoxes." *Journal of Clinical Epidemiology*, 43(6), 543-549, 1990. [doi.org/10.1016/0895-4356(90)90158-L](https://doi.org/10.1016/0895-4356(90)90158-L).

19. Pellert, Max, et al. "AI Psychometrics: Assessing the Psychological Profiles of Large Language Models Through Psychometric Inventories." *Perspectives on Psychological Science*, 19(5), 808-826, 2024. [doi.org/10.1177/17456916231214460](https://doi.org/10.1177/17456916231214460).

20. Salecha, Aadesh, et al. "Large language models display human-like social desirability biases in Big Five personality surveys." *PNAS Nexus*, 3(12), pgae533, 2024. [doi.org/10.1093/pnasnexus/pgae533](https://doi.org/10.1093/pnasnexus/pgae533).

21. Cronbach, Lee J. "Coefficient Alpha and the Internal Structure of Tests." *Psychometrika*, 16(3), 297-334, 1951. [doi.org/10.1007/bf02310555](https://doi.org/10.1007/bf02310555).

22. International Personality Item Pool. "Information about Norms and Data Sets." [ipip.ori.org/newNorms.htm](https://ipip.ori.org/newNorms.htm) (accessed December 2026).
