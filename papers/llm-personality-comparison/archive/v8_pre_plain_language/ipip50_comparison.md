# LLM Personality: A Comparative Study Using IPIP-50

**Vedang Ratan Vatsa**
[vedangvats@gmail.com](mailto:vedangvats@gmail.com)

## Abstract

This study compares how 55 large language model (LLM) configurations from 17 developers answer the fifty-item International Personality Item Pool questionnaire (IPIP-50). Every configuration received all fifty items under the same assistant-self instruction, with three, five, or ten attempts. The 460 attempts produced 420 usable responses. A retrospective completeness rule yielded 173 trait estimates across 46 configurations and 21 complete profiles. Agreeableness, Conscientiousness, and Intellect/Imagination means exceeded Extraversion in 20 complete profiles. The same ordering survived every strictly increasing recoding of observed keyed response categories in 18 profiles. Fine-grained model rankings were less stable. Within the ten-repeat setting, only 60.0%-72.1% of evaluable pairwise orders, depending on domain, persisted in at least 95% of all equal-three-assessment subset comparisons. These are finite-data sensitivity frequencies, not confidence levels. Hypothetical bounds that allow every missing response any value from one to five preserved the broad ordering in 26 configurations, including nine without complete profiles. Item-level analysis also showed that favorable scores were not uniformly explained by reversed negative statements. Together, the results support a recurring pattern of questionnaire self-description more clearly than a detailed ranking of models. They identify which contrasts survive response variation, scoring assumptions, and incomplete answers, while leaving their relationship to behavior untested.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report, response coverage

## 1. Introduction

Language models can describe themselves as cooperative, organized, reserved, or imaginative. Personality questionnaires offer a common way to compare these descriptions. The difficulty is interpreting the answers. A rating may reflect an assistant's usual style, a learned convention, or a metaphorical reading of a human experience. A model may also mark a statement as inapplicable.

Earlier studies elicited personality-like profiles from language models [4, 5]. Other research found that answers depend on wording, response options, and testing occasion [6, 7]. Broader validation studies reported stronger results for some models and prompting conditions [8]. Together, these findings make a plausible profile the starting point for analysis, rather than evidence of a stable psychological trait.

This study compares 55 configurations, including older and recent versions, under one shared IPIP-50 assistant-self instruction. It asks what patterns appear in their self-ratings, how answers vary across repeats, and how incomplete answers affect comparison. Different repeat counts and generation settings remain explicit rather than treating all responses as interchangeable observations.

The study compares trait profiles, tests whether between-model differences survive equal-repeat comparisons, and examines how scoring assumptions and missing answers change the conclusions. Section 2 places this design beside earlier work, Section 3 defines the procedure, and Sections 4-6 present the results and their interpretation.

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

### 3.4 Testing the strength of the conclusions

Equal-repeat analysis enumerates every subset of three complete scores for each eligible model-domain pair. It compares every pair of these subsets between models within the same repeat-count setting. An ordering is stable at the 95% cutoff if at least 95% of those comparisons preserve the direction of the full-sample mean difference. Results at 80% and 100% show sensitivity to that cutoff. Tied full-sample means and pairs where either model has only one possible subset are excluded from stability-rate denominators. Subsets reuse observations, so their frequencies are neither independent replication rates nor confidence levels.

An ordinal check asks whether the common profile ordering depends on treating adjacent categories as equally spaced. For the 21 complete-profile models, it uses only entirely numeric questionnaire occasions and compares each trait's keyed-category distribution with Extraversion. Let $F_T(k)$ be the observed proportion of trait $T$ responses at or below category $k$. If $F_T(k) \leq F_E(k)$ at all four cuts, with at least one strict inequality, then $T$ has a higher average under every strictly increasing recoding $g$ of the keyed categories. This follows from $\overline{g(T)}-\overline{g(E)}=\sum_{k=1}^{4}[g(k+1)-g(k)][F_E(k)-F_T(k)]$. The property concerns observed response categories, not calibrated psychological distances.

Missing-answer bounds use every planned item position, including non-applicable marks and failed requests. For a domain with known keyed sum $S$, $u$ unobserved ratings, and $R$ planned attempts, any numerical completion lies between $(S+u)/(10R)$ and $(S+5u)/(10R)$. A trait exceeds Extraversion under every such completion only if its lower bound exceeds Extraversion's upper bound. This is a sensitivity calculation, not imputation or a claim that non-applicable experiences have numerical answers. Positive- and reversed negative-keyed item means are also compared within the joint-complete responses, giving each model equal weight. These analyses were chosen after inspecting the data and are exploratory.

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

The ordinal check retained all three directions in 18 of the 21 profiles. Command A Plus and Granite 4 Micro joined Gemma 3 4B as exceptions to this stronger requirement. Their ordinary mean orderings conceal crossing category distributions, so a different increasing spacing of the categories can change at least one comparison. Eighteen profiles support the broad ordering beyond the particular 1-5 spacing, but the pattern remains non-universal (Supplementary Table S9).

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

Favorable scores did not arise uniformly from reversed negative statements. In the 21 joint-complete profiles, reversed Agreeableness items averaged higher than positive-keyed items in twelve models, with a median within-model difference of 0.33 points. For Emotional Stability and Intellect/Imagination, the median paired difference was 0.00. These results weaken a single polarity-based explanation of the profile pattern. Item content and wording orientation were not experimentally separated (Supplementary Table S12).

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

### 4.6 Which model differences survive equal-repeat comparison?

Table 4 tests the ordering of model means using three complete assessments per model. In the ten-repeat setting, 60.0% of evaluable Agreeableness orders and 72.1% of Conscientiousness orders persisted in at least 95% of subset comparisons. The other domains lay between those values. Requiring preservation in every subset comparison retained fewer orders in each domain. Even within one requested temperature and output cap, a detailed ranking depends partly on which responses are observed.

**Table 4. Equal-three-assessment ordering stability within the ten-repeat setting. Evaluable pairs have unequal full-sample means and more than one subset for each model. Entries count model pairs whose original direction persists in at least the stated share of all observed subset-pair comparisons. The cutoffs are sensitivity criteria, not confidence levels.**

| Domain | Eligible models | Evaluable pairs | Stable at 80% | Stable at 95% | Stable at 100% |
|---|---|---|---|---|---|
| Extraversion | 23 | 253 | 203 | 167 | 120 |
| Agreeableness | 30 | 433 | 339 | 260 | 205 |
| Conscientiousness | 20 | 190 | 160 | 137 | 120 |
| Emotional Stability | 27 | 350 | 298 | 252 | 186 |
| Intellect/Imagination | 31 | 465 | 386 | 321 | 222 |

Named contrasts show the difference between a stable separation and a fragile ordering. Gemma 3 4B versus Gemma 3 12B preserved both the 1.93-point Extraversion direction and the opposite 1.86-point Conscientiousness direction in all 14,400 subset pairs. In the five-repeat setting, Qwen3.8 Max Prime's 0.82-point Extraversion advantage over MiniMax M3 persisted in all 100 comparisons. Gemini 3.5 Flash-Lite's 0.06-point advantage over MiniMax M3 persisted in only 60 of 100; the other forty reversed it. The small mean difference does not support a dependable ordering within these recorded responses.

Across all settings, the analysis retained all 1,799 within-setting model-domain pair comparisons, including ties and non-evaluable cases (Supplementary Table S10 and its accompanying data). Configurations with only three complete scores have a single three-score subset. Even zero observed SD cannot establish subset stability in that case, so the three-repeat group contributes no evaluable pairs to this test. More observations or a held-out repeat study are needed to assess their stability beyond the recorded three responses.

### 4.7 What incomplete answers still establish

The bounds separate uncertain magnitudes from uncertain directions. On the stated 1-5 coding, all three A/C/I-above-E directions held under every hypothetical numerical completion for 26 of 55 configurations. Nine of those lacked a complete eligible profile. The bounds therefore extend the direction comparison beyond the fully scored subset without assigning ratings to its missing items. The remaining configurations do not support that complete ordering from these bounds; this includes both contrary observed evidence and unresolved comparisons.

Kimi K3 illustrates the distinction. Only its Intellect/Imagination estimate met the main reporting threshold, but its Extraversion completion interval was 2.77-3.17. The lower bounds for Agreeableness, Conscientiousness, and Intellect/Imagination were 4.33, 4.03, and 4.53. All exceeded Extraversion's upper bound. By contrast, Claude Opus 5.5 had an Extraversion interval of 2.80-3.60 and a Conscientiousness interval of 3.30-4.50. Those intervals overlap, so its complete profile ordering remains unresolved even though its reported traits had zero observed SD.

Coverage limits differed by domain. Across all 55 configurations, the median interval width was 1.12 points for Conscientiousness and 0.80 for Extraversion, compared with 0.00 for Intellect/Imagination. Intellect/Imagination also had the broadest main-score coverage, 45 configurations. It permits more cross-model comparisons in this dataset, but broader answerability does not establish greater psychological validity or intelligence. Supplementary Table S11 gives every configuration's bounds.

## 5. Discussion

The strongest result is a recurring direction of self-description, not a detailed personality ranking. The A/C/I-above-E pattern survives removal of the equal-spacing assumption in 18 complete profiles, while the Gemma, Command A Plus, and Granite cases show its limits. Bodroža et al. also reported elevated Agreeableness and Conscientiousness for some models [7], but used human-role prompts and human norms. The resemblance concerns questionnaire descriptions; the present ordinal check does not equate trait levels across instruments or establish cooperative behavior.

Fine distinctions need stronger evidence than a mean table supplies. The equal-repeat analysis separates contrasts that never reversed in the recorded subsets from a 0.06-point contrast that reversed in forty of 100 comparisons. A high average profile and an exact ordering of neighboring models are different claims. The tested data support the former more broadly. Even invariant subset orderings remain conditional on observed responses rather than guarantees about future calls.

Incomplete profiles contain different kinds of uncertainty. Kimi K3's missing answers leave the broad ordering determined under bounded numerical completion, while Opus's missing domains leave part of that ordering unresolved. The 26-model bounds result shows that the pattern is not confined to the 21 completely scored models. It relies on the 1-5 completion assumption, whereas the 18-model ordinal result relaxes category spacing only on observed joint-complete answers. These are separate sensitivity questions. Neither supplies the missing experiences or validates a latent personality.

Item content is central to interpretation. Belongings and party statements reduce coverage, and the orientation analysis does not support one uniform reverse-keying explanation. Models that read human activities literally can become less scoreable than models that answer metaphorically. Intellect/Imagination provides the widest comparison coverage here, but that advantage concerns answerability rather than task capability. Shu et al.'s perturbation results [6] and Serapio-García et al.'s broader framework [8] support treating fixed-prompt repeatability as one part of measurement, not its final validation.

The panel is purposive, generation settings are confounded with model identity, and the smallest setting has only three attempts. The analyses use one English questionnaire, one item order, and short-run responses; they were extended after the data were visible. Training exposure and hidden service instructions were not measured. A useful next study could test preselected stable and unstable contrasts on held-out repeats, then vary wording and assistant-versus-human-role framing. Scenario choices or interviews [9, 10] could assess whether the directions extend beyond self-description, with coverage tracked alongside agreement.

## 6. Conclusion

Across 55 configurations and 460 attempts, IPIP-50 yielded 173 trait estimates and 21 complete profiles. The broad A/C/I-above-E direction survived arbitrary increasing recoding in 18 complete profiles and bounded numerical completion in 26 configurations under the original coding. These results support a recurring response pattern while identifying its exceptions and assumptions.

Detailed rankings received weaker support. Some large contrasts survived every observed equal-repeat comparison, while small differences reversed often. Incomplete profiles could still constrain directions, but not always magnitudes or a full ordering. The useful conclusion is therefore conditional and specific. Report the comparisons that survive response variation and stated sensitivity checks, retain inconclusive cases, and test whether those patterns predict behavior before interpreting them as personality traits.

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
