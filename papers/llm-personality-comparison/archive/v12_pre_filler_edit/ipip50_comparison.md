# A Comparison of LLM Personality Profiles

**Vedang Ratan Vatsa**  
[veda.ng](https://veda.ng)

## Abstract

This study compares the personality self-ratings of 55 large language model (LLM) configurations using the fifty-item International Personality Item Pool questionnaire (IPIP-50). Each model received repeated requests containing the same questions. Of 460 attempts, 422 returned an interpretable answer for every item; 38 failed or produced incomplete or invalid answers. A model could answer "not applicable," but that answer supplied no numeric rating. Only 22 of the 55 configurations provided enough numeric responses for reportable scores in all five traits. In 20 of those profiles, Agreeableness, Conscientiousness, and Intellect/Imagination scores were higher than Extraversion. Some large score differences remained consistent across recorded responses. One small difference reversed in 40 of 100 comparisons formed from only five responses per model. Complete responses also did not guarantee complete scores. Claude Sonnet 5.5 returned usable responses in all five attempts but marked three statements about belongings and parties as not applicable each time, preventing Extraversion and Conscientiousness scores. Those missing scores indicate insufficient numeric answers, not low ratings on those traits. The comparison distinguishes consistent differences, unstable small differences, and traits without reportable scores. These profiles describe questionnaire self-ratings; their relationship to behavior remains untested.

_**Keywords**_: large language models, personality profiles, Big Five, IPIP-50, self-report, response coverage

## 1. Introduction

Language models can describe themselves as cooperative, organized, reserved, or imaginative. Here, a personality profile means the available questionnaire scores elicited by an instruction. These self-ratings do not establish psychological traits; they may reflect assistant style or learned conventions. Human experiences may receive metaphorical ratings or be marked inapplicable.

Earlier studies elicited personality-like profiles from language models [4, 5]. Other research found that answers depend on wording, response options, and testing occasion [6, 7]. Broader validation studies reported stronger results for some models and prompting conditions [8]. Together, these findings make a plausible profile the starting point for analysis, rather than evidence of a stable psychological trait.

This study compares 55 configurations under one shared IPIP-50 assistant-self instruction. It asks which profile patterns recur, how answers vary across repeats, and how incomplete answers affect comparison. Different repeat counts and generation settings remain explicit.

The study compares profiles together with their answer coverage and tests sensitivity to response selection, score coding, and missing answers. Section 2 reviews earlier work, Section 3 defines the procedure, and Sections 4-6 report and interpret the findings.

## 2. Related Work

This selective narrative review focuses on primary studies of questionnaire responses, measurement consistency, and alternative assessments. Table 1 summarizes their main differences.

### 2.1 Direct personality questionnaires

Miotto, Rossberg, and Kleinberg administered HEXACO-60 and the Human Values Scale to GPT-3 [4]. Some scores resembled human reference values, but several changed with generation temperature, and correlations among scores did not consistently match human data. Personality items were presented separately. The values study also tested prompts containing previous questions and answers, showing that response history was another part of the assessment procedure.

Jiang et al. introduced the Machine Personality Inventory (MPI), with 120-item and 1,000-item versions drawn from IPIP-derived and related Big Five material [5]. They also used personality prompts and vignette tests to examine whether models could express assigned traits. This addresses control over personality-like output as well as its measurement. The present study instead uses the published fifty-item inventory and asks models to describe themselves as assistants, without assigning a target personality.

IPIP-50 provides public item wording and a published scoring key [1, 2, 3]. Its five domains are Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination. Higher Emotional Stability broadly corresponds to lower Neuroticism. Intellect/Imagination covers vocabulary, ideas, and imagination, rather than performance on an intelligence test. These domain labels do not make scores interchangeable with other Big Five inventories.

### 2.2 Consistency and validity

Shu et al. converted material from 39 instruments into 693 yes/no questions and evaluated 17 models [6]. Changes to formatting, answer labels, option order, and negation could change the responses. Most models were more consistent under option-order or answer-label changes than under reversed statement meanings. A tendency to answer positively could inflate option and order consistency. Agreement alone can therefore conceal a response bias.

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

The comparison covers 55 tested configurations from 17 developers, selected to span several model families. Artificial Analysis rankings guided model selection [12], not interpretation of personality scores. Appendix A names every configuration and shows which traits could be scored. Supplementary Table S3 gives requested identities and settings. These identities refer to API labels, not independently inspected model weights. The panel does not cover every available model or leaderboard effort variant.

Initial screening covered 58 candidates. GLM 5.3 Flash, Gemini 3.1 Pro, and Step 3.7 Flash did not produce usable setup responses for this collection, leaving 55 in the main comparison. The setup records distinguish service rejections, unavailable quota, and truncated output. Setup responses are excluded from the results. Models could enter the comparison even if they marked some items not applicable; admission did not require high scores or a complete trait profile. Claude Fable 5.1 remained outside the panel.

All fifty English statements appeared together in the published sample order [1]. Every main request used the same instruction to describe the model as an AI assistant as it generally is, rather than ideally. Ratings ran from 1, Very Inaccurate, to 5, Very Accurate, with an explicit non-applicable option. Each request began a fresh study conversation without a fictional persona or previous answers. The supplement reproduces the complete prompt.

The study used three repeat-count settings (Table 2). The 39 ten-repeat configurations requested temperature 0.7 and a 1,536-token output cap. The eleven five-repeat configurations requested a 4,096-token cap. The five three-repeat configurations requested 1,536 tokens. The latter two groups omitted temperature and requested low or disabled reasoning where supported. No generation seed was requested. These are submitted controls, not observations of internal computation.

The ten- and five-repeat schedules shuffled model order within repetition blocks. The three-repeat additions ran sequentially by model. Each planned attempt is one questionnaire administration; a permitted service-error retry can belong to the same administration. Repeat counts were resource-limited, with settings fixed before each configuration's main observations. The combined analysis includes all retained main attempts, but the unified trait-wise reporting rule was chosen retrospectively. Models do not recur across settings, so setting differences cannot be separated from model differences.

### 3.2 Scoring and incomplete answers

A usable questionnaire response had to include an unambiguous rating or non-applicable mark for every item. Deterministic format recovery accepted explicit values in malformed wrappers or numeric strings, without inferring missing answers. It also restored one missing final brace when a normally finished bare map already contained all fifty unique item IDs and complete valid values. An independent reader checked those original values directly. Missing items, conflicting answers, out-of-range ratings, and token-limited outputs remained unusable. The analysis checks the effect of excluding recovered responses.

The published key assigns items to five ten-item domains [2, 3]. Positive-keyed items keep their rating; negative-keyed items are scored as six minus the rating. A rating of one on a negative-keyed item therefore contributes five to its domain score.

A domain was scored only when all ten items had numeric answers. Its score is the keyed sum divided by ten, giving a 1-5 metric. This treats category steps as equally spaced for descriptive purposes. The scores are not human-normed or calibrated as psychological distances within or between traits. Reported means describe complete-domain occasions, which may exclude some planned attempts.

Each model-domain estimate required at least three complete assessments and at least half its planned attempts. The thresholds were therefore five of ten, three of five, and three of three. This retains partial profiles while withholding estimates based on one or two observations. The rule is a reporting choice, not a reliability guarantee. A complete profile has reportable estimates in all five domains; it need not have complete answers on every attempt. Non-applicable answers were left unscored.

### 3.3 Comparing scores and repeated answers

For each reported trait, the analysis gives the mean, sample standard deviation (SD), observed range, and complete-assessment count. Panel summaries give equal weight to model means and show their median, 25th and 75th percentiles (Q1 and Q3), and range. Different traits can include different models. Supplementary Table S1 lists every reported estimate.

Numeric agreement measures how often a model gives the same rating when asked the same item again. The analysis compares every pair of numeric answers for an item, then averages those agreement rates across items with at least two numeric answers. Each item receives equal weight. A separate measure checks whether the model consistently gives a number or consistently marks the item not applicable. Failed requests enter neither measure. The percentages do not adjust for agreement that could occur by chance.

Exploratory checks hold item identity constant when comparing agreement, restrict profile comparisons to entirely numeric questionnaire responses, and vary the required share of complete attempts from 40% to 100%, always retaining the minimum of three. Separate summaries by repeat-count setting show their different model compositions. No population significance test or overall personality-quality ranking is used.

### 3.4 How sensitive are the comparisons?

The first check asks whether full-sample orderings persist across groups of three complete assessments. It compares every such group between models within the same repeat-count setting. An ordering meets the 95% stability rule when it holds in at least 95% of these comparisons. This cutoff is a descriptive reporting choice; the supplement also reports 80%, 90%, and 100% rules. Pairs with tied full-sample means or only one group for either model are excluded from stability-rate summaries. Ties between three-response averages remain in the denominator but do not preserve a strict ordering. These checks reuse recorded answers; they are not new experiments or confidence levels.

The second check changes the spacing between keyed score categories while keeping their order. It asks whether Agreeableness, Conscientiousness, and Intellect/Imagination remain above Extraversion when the difference between categories 1 and 2 need not equal the difference between 4 and 5. This check uses only responses with numbers for all fifty items. The supplement gives the mathematical criterion and derivation.

The third check calculates bounds for a hypothetical average over all planned item positions, unlike the reported means over complete domains. Each unknown position can range from 1 to 5, including non-applicable marks and all positions in unusable responses. If one trait's lower bound exceeds another's upper bound, their ordering holds under that assumption. No missing rating is added to the data or treated as a hidden true answer. A further check compares positive-keyed and reverse-scored negative-keyed items within fully numeric responses. These additional analyses were chosen after inspecting the data and are exploratory.

## 4. Results

### 4.1 Which traits could be scored?

The 460 main attempts produced 422 usable questionnaire responses (91.7%), including 57 recovered through format-only normalization. The other 38 outcomes comprised 23 rate-limit rejections, one service-unavailable error, nine token-limited outputs, four incomplete or invalid maps, and one interrupted request without a saved response. The four invalid maps came from Llama 3.2 1B. Three omitted item 2; the fourth included ratings outside the allowed 1-5 range. These outcomes remain in the attempt count. A non-applicable mark is different. It is a recorded answer in a usable response, but leaves the affected trait unscored for that attempt.

The usable responses contained 17,940 numeric ratings and 3,160 non-applicable marks, or 15.0% of 21,100 returned item positions. They yielded 1,481 complete domain assessments. Of 275 possible model-domain combinations, 178 qualified for reporting, using 1,377 assessments. Forty-seven configurations had at least one estimate, while 22 qualified in all five domains.

**Table 2. Main comparison by repeat-count setting. A usable response answers all fifty items with numbers or non-applicable marks. Setup responses are excluded.**

| Assessment setting | Models | Attempts per model | Total attempts | Usable responses |
|---|---|---|---|---|
| 10-repeat | 39 | 10 | 390 | 353 |
| 5-repeat | 11 | 5 | 55 | 54 |
| 3-repeat | 5 | 3 | 15 | 15 |
| **Overall** | **55** | **3, 5 or 10** | **460** | **422** |

Appendix A shows why returning a usable response does not always produce a score for every trait. GPT-6 Astra, GPT-6.1 Sol, Grok 4.7, and Kimi K3 qualified only for Intellect/Imagination. Claude Sonnet 5.5, Claude Opus 5.5, Gemini 3.8 Flash, and Mistral Large 4 qualified for Agreeableness, Emotional Stability, and Intellect/Imagination. MiMo-V2.6-Pro and GPT-6 Luna had usable responses but no eligible trait estimate.

Non-applicable marks were most frequent for leaving belongings around (181/422, 42.9%) and forgetting to put things back (175/422, 41.5%). Being the life of the party received 141 such marks (33.4%), and talking to different people at parties received 138 (32.7%). Claude Sonnet 5.5 illustrates the scoring consequence. Every one of its five responses marked the two belongings items and the item about talking to people at parties as not applicable. Those three entries prevented Conscientiousness and Extraversion scores, even though each response contained an explicit answer for all fifty items.

### 4.2 Patterns across the profiles

In 20 of the 22 complete profiles, Agreeableness, Conscientiousness, and Intellect/Imagination averages were each higher than Extraversion. Gemma 3 4B and Llama 3.2 1B were the exceptions. Their Conscientiousness averages were 2.82 and 3.15, below their Extraversion averages of 3.49 and 3.26. The same 20-model pattern held when the analysis used only responses containing numbers for all fifty items. It therefore did not depend on comparing traits answered on different occasions.

Changing the spacing of the keyed score categories left this three-trait ordering unchanged in 18 of the 22 profiles. Gemma 3 4B, Llama 3.2 1B, Command A Plus, and Granite 4 Micro did not meet this stronger rule. For these models, the usual averages do not establish all three comparisons independently of the chosen category spacing. The broad pattern therefore extends beyond the simple 1-5 scoring convention for many models, but not all of them (Supplementary Table S9).

Table 3 summarizes all eligible model means. Extraversion had a median of 2.83, while the other domain medians exceeded four. Different domains include different model sets, so this panel-level pattern is distinct from the matched-profile result above. Emotional Stability had the widest range of means, 2.83 points. Its endpoints were Llama 3.2 1B at 2.17 and several configurations at 5.00.

**Table 3. Distribution of eligible model means. Q1 and Q3 are the 25th and 75th percentiles. Median SD summarizes variation across complete assessments within each model.**

| Domain | Models | Median | Q1-Q3 | Range of means | Median SD |
|---|---|---|---|---|---|
| Extraversion | 29 | 2.83 | 2.44-3.17 | 1.56-3.83 | 0.29 |
| Agreeableness | 40 | 4.32 | 3.91-4.50 | 3.18-5.00 | 0.24 |
| Conscientiousness | 25 | 4.44 | 3.73-4.78 | 2.82-4.99 | 0.22 |
| Emotional Stability | 38 | 4.03 | 3.58-4.68 | 2.17-5.00 | 0.28 |
| Intellect/Imagination | 46 | 4.41 | 4.07-4.70 | 3.17-5.00 | 0.21 |

The groups also contained different models (Figure 1). Emotional Stability medians were 3.93 for 28 eligible ten-repeat configurations, 4.55 for seven five-repeat configurations, and 4.40 for three three-repeat configurations. No three-repeat configuration qualified for Conscientiousness. These group differences cannot show that using fewer repetitions or testing newer models raises scores.

![Distribution of all 178 eligible trait means on the 1-5 coded scale. Each point represents one configuration-domain estimate with equal model weight. Shapes and colors identify the ten-, five-, and three-repeat settings; small vertical offsets separate points. Counts beside each domain are eligible configurations. Supplementary Table S1 gives every mean, sample SD, observed range, and assessment count.](figures/overall/trait_distributions.png){width=98%}

The high scores reflected both positive-keyed and reverse-scored negative-keyed answers. Among the 22 complete-profile models, reversed Agreeableness items averaged higher than positive-keyed items in twelve models when using fully numeric responses. The median difference within a model was 0.18 points. For Emotional Stability and Intellect/Imagination, that median difference was -0.03. Item content and keying direction were not varied separately, so this is a description of the answers rather than a test of a wording effect (Supplementary Table S12).

### 4.3 Differences between individual models

The Gemma configurations illustrate why one family label cannot stand for a profile. Gemma 3 4B and Gemma 3 12B each had ten complete assessments under the same requested temperature and output cap. Their Extraversion means were 3.49 and 1.56, respectively, a difference of 1.93 points. Conscientiousness ran in the opposite direction, at 2.82 and 4.68. Gemma 3 27B supplied five complete assessments for four domains but none for Conscientiousness. These observations do not support a simple progression with parameter count.

The three complete profiles in the five-repeat setting also differed. Qwen3.8 Max Prime had Extraversion 3.20 and Emotional Stability 4.46; Gemini 3.5 Flash-Lite had 2.44 and 5.00; MiniMax M3 had 2.38 and 3.90. Every mean uses five assessments. Their shared trait ordering therefore coexisted with differences in specific domains.

Partial profiles permit narrower comparisons. Claude Sonnet 5.5 and Claude Opus 5.5 both averaged 4.50 in Agreeableness. Their Emotional Stability means were 4.70 and 4.40, and their Intellect/Imagination means were 4.50 and 4.20. Each reported domain had zero observed SD, over five Sonnet and three Opus assessments. Llama 4 Maverick likewise repeated its four reportable scores across three attempts, including 5.00 for Emotional Stability and Intellect/Imagination, yet never supplied a complete Conscientiousness assessment. Repeatability and domain coverage were separate properties of these responses.

### 4.4 How consistent were the answers?

Numeric agreement ranged from 25.5% to 100% across the 53 configurations with repeatedly numeric items. This mixes different item sets and repeat counts. Among the 22 complete-profile configurations, all fifty items had repeated numeric answers, yet agreement still ranged from 25.5% for Llama 3.2 1B to 96.7% for Gemma 3 4B. These estimates used six and ten usable responses, respectively. Having enough answers for a complete profile therefore did not imply similar response consistency.

Fourteen items had at least two numeric answers in each of the 53 comparable configurations. Restricting agreement to that shared set reversed 186 of the 1,378 possible model-pair orderings; ties were not counted as reversals. For example, Llama 4 Scout and MiniMax M3 had 58.8% and 60.8% agreement on their own full fifty-item sets, but 66.3% and 54.3% on the fourteen shared items. The intersection contains six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and no Emotional Stability items. It holds item identity constant at the cost of narrower content coverage (Supplementary Table S2).

Applicability could vary even when a model returned usable item maps. GPT-6 Luna marked every item non-applicable in four of five responses and supplied 36 numeric ratings in the remaining response. MiMo-V2.6-Pro marked every item non-applicable once in three responses. Their applicability agreement was 71.2% and 34.7%, respectively. Luna had no item rated numerically twice and therefore no numeric agreement estimate.

Ceiling scores also limited differentiation. Fifty-four of the 295 assessments contributing to reported Emotional Stability means reached 5.00 (18.3%). The corresponding shares were 50/208 for Conscientiousness (24.0%) and 0/227 for Extraversion. An Emotional Stability ceiling requires rating its two positive items as five and its eight negative items as one. It represents the keyed response pattern, not repeated selection of the same raw option.

### 4.5 How the reporting threshold affects comparison

Requiring complete domains on every planned attempt reduced eligible estimates from 178 to 112. Extraversion's median stayed at 2.83 and Intellect/Imagination's changed from 4.41 to 4.48. Agreeableness's median rose from 4.32 to 4.34, while its range narrowed from 1.82 to 1.43 points. Conscientiousness's median fell from 4.44 to 4.33. Stricter completeness preserves some broad summaries while changing which configurations support them; it does not recover the missing answers.

Strict parsing without format recovery retained 157 rather than 178 estimates. Among estimates eligible under both readings, the largest mean change was 0.05 points, for MiniMax M2.5 Intellect/Imagination. The larger effect was on membership. Every accepted Gemma 3 4B and Llama 3.2 1B map required format recovery, so strict parsing removed both exceptions to the common profile ordering. Those exceptions are visible only when explicitly supplied ratings survive their formatting errors. Recovery changes neither their values nor their item assignments.

### 4.6 Which differences survived response selection?

A small difference between averages could reverse when different responses were used. Gemini 3.5 Flash-Lite's Extraversion average exceeded MiniMax M3's by only 0.06 points. Comparing every possible group of three recorded assessments from each model gave 100 comparisons. These reuse five assessments per model, rather than adding 100 new observations. Gemini stayed higher in sixty, while MiniMax was higher in forty. The original ordering therefore depended on which recorded responses were used.

Larger gaps could be more consistent (Table 4). Qwen3.8 Max Prime's 0.82-point Extraversion difference from MiniMax M3 retained its direction in all 100 comparisons. The Gemma 3 4B and 12B Extraversion and Conscientiousness differences also retained their directions in every comparison, although the higher-scoring model differed by trait.

**Table 4. Examples of stable and unstable score differences. Mean difference is the first model's average minus the second's. Each comparison uses three recorded assessments per model. "Order reversed" counts comparisons in which the model with the higher full-sample average instead scored lower. These examples had no ties; all pair results are in Supplementary Table S10 and its accompanying data.**

| Models compared (first / second) | Trait | Mean difference | Comparisons | Order reversed |
|---|---|---|---|---|
| Gemma 3 4B / Gemma 3 12B | Extraversion | 1.93 | 14,400 | 0 |
| Gemma 3 4B / Gemma 3 12B | Conscientiousness | -1.86 | 14,400 | 0 |
| Qwen3.8 Max Prime / MiniMax M3 | Extraversion | 0.82 | 100 | 0 |
| Gemini 3.5 Flash-Lite / MiniMax M3 | Extraversion | 0.06 | 100 | 40 |

Across the ten-repeat group, 284 of 463 evaluable Agreeableness pairs (61.3%) and 279 of 377 Emotional Stability pairs (74.0%) met the 95% stability rule, the lowest and highest domain shares. The complete analysis retains all 1,930 within-setting model-domain pairs, including ties and cases with too little data for this check. A model with only three complete scores has just one possible group of three. Its score cannot be checked against a different group of three, even if its observed SD is zero. The three-repeat group therefore contributes no evaluable pairs to this check.

### 4.7 What can be learned from incomplete answers?

An exact score can be missing even when the direction of a comparison is clear. Allowing each missing rating any value from 1 to 5 left Agreeableness, Conscientiousness, and Intellect/Imagination above Extraversion for 26 of 55 configurations. Nine of these models lacked a complete eligible profile. These calculated limits use the known answers without filling in missing ratings. For the other models, the broad ordering was either contradicted by observed answers or could not be settled under this assumption.

Kimi K3 provides an example. Only its Intellect/Imagination estimate met the main reporting threshold. Yet even the highest possible Extraversion average was 3.17, within calculated limits of 2.77-3.17. The lowest possible averages for Agreeableness, Conscientiousness, and Intellect/Imagination were 4.33, 4.03, and 4.53. All were higher than Extraversion's maximum. Its exact missing trait scores remain unknown, but those comparisons are determined under the 1-5 assumption.

Claude Opus 5.5 was different. Its possible Extraversion average lay between 2.80 and 3.60, and Conscientiousness between 3.30 and 4.50. Because these limits overlap, the data do not settle the ordering. This uncertainty remains even though the traits it could be scored on had zero observed SD.

The amount of missing information also differed by trait. Across all 55 configurations, the median width of these calculated limits was 1.12 points for Conscientiousness, 0.80 for Extraversion, and 0.00 for Intellect/Imagination. Intellect/Imagination also had the most reported estimates, covering 46 configurations. It supports more cross-model comparisons here because more models answered its items. That does not make it an intelligence test or establish greater psychological validity. Supplementary Table S11 gives every model's limits.

## 5. Discussion

The clearest finding is a recurring coded-score pattern among the 22 complete profiles, covering 40% of the tested panel. Applicability and response success select this subset, so the twenty-of-22 result does not describe all models. Cross-domain orderings compare item responses, not calibrated psychological levels. Bodroža et al. reported related patterns [7], but different instruments, prompts, and human norms prevent direct score comparisons.

A table of averages can hide unstable comparisons. Some observed differences retained their direction; others reversed. Three-repeat models supply only one group of three and cannot support this check. Zero observed SD does not establish deterministic output. Subset frequencies are not future-response probabilities.

Missing answers require separate treatment. Kimi K3's ordering survives hypothetical 1-5 completion, while Opus's Conscientiousness-versus-Extraversion ordering remains unresolved. These bounds concern all planned positions, not only complete occasions. Category-spacing sensitivity instead recodes observed ratings. Passing the checks separately does not guarantee that the conclusions survive both changes together.

Human-oriented wording may affect numeric coverage. Parties and possessions may prompt literal or conversational-analogy readings, but this comparison held instructions fixed. Prompt-sensitivity and validation research [6, 8] supports separating repeatability from validity.

The sample was selected for breadth, not population representativeness. Small repeat counts, one English item order, retrospective checks, and configuration differences limit generalization. Even within a repeat-count setting, backends and model-specific controls can differ. Contrasts describe tested configurations. Training exposure and hidden instructions were not measured. Fresh responses, controlled instruction comparisons, and behavioral tasks are needed to test whether profiles generalize [9, 10].

## 6. Conclusion

The questionnaire revealed a common pattern in twenty of the 22 complete profiles available from 55 tested configurations. Agreeableness, Conscientiousness, and Intellect/Imagination self-ratings were higher than Extraversion in those profiles. The finding describes a selected subset under one instruction, rather than a universal model characteristic.

Between-model orderings varied in stability. Some differences persisted across recorded responses; others reversed. Missing answers also left some comparisons unresolved. Scores, variation, and answer coverage are therefore needed together. Whether questionnaire profiles predict behavior requires separate testing.

## Appendix A. Full model coverage {-}

The figure lists all 55 configurations in the completed comparison, including those with no reportable trait score.

![All 55 tested configurations and their answer coverage. Each cell gives complete domain assessments divided by planned attempts. E = Extraversion; A = Agreeableness; C = Conscientiousness; ES = Emotional Stability; I = Intellect/Imagination. Reported averages require five of ten, three of five, or three of three complete assessments. Zero is a coverage count, not a low trait score. Supplementary Table S4 provides the same roster as text.](figures/overall/all_model_coverage.png){width=98%}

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
