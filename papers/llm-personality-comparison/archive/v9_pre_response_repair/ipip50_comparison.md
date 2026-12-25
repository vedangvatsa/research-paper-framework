# LLM Personality: A Comparative Study Using IPIP-50

**Vedang Ratan Vatsa**  
[veda.ng](https://veda.ng)

## Abstract

This study compares the personality self-ratings of 55 large language model (LLM) configurations using the fifty-item International Personality Item Pool questionnaire (IPIP-50). Each model answered the same questions several times and could mark a statement as not applicable. There were 420 usable responses from 460 attempts, but only 21 models supplied enough numeric answers for scores in all five personality traits. In 20 of those 21 profiles, Agreeableness, Conscientiousness, and Intellect/Imagination scores were higher than Extraversion. This broad pattern was more consistent than the exact ordering of models. Some large score differences persisted across all comparisons of repeated answers, while one small difference reversed in 40 of 100 comparisons using different groups of three recorded responses. Questions about parties and possessions were often marked not applicable, leaving many traits unscored. The results show why a model's average score is not enough on its own. Comparisons also need to show how much the answers vary and which questions the model can answer. These findings concern questionnaire self-descriptions; their relationship to behavior remains untested.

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

The comparison covers 55 tested configurations from 17 developers, selected to span several model families. Selection included a check of prominent products listed by Artificial Analysis [12]. Its capability rankings guided model selection, not interpretation of personality scores. Appendix A names every tested configuration and shows which traits could be scored. Supplementary Table S3 gives the requested model identities and settings. The panel is not an exhaustive sample of available models or leaderboard effort variants.

Initial screening covered 58 candidates. GLM 5.3 Flash, Gemini 3.1 Pro, and Step 3.7 Flash did not produce usable setup responses for this collection, leaving 55 in the main comparison. The setup records distinguish service rejections, unavailable quota, and truncated output. Setup responses are excluded from the results. Models could enter the comparison even if they marked some items not applicable; admission did not require high scores or a complete trait profile. Claude Fable 5.1 remained outside the panel.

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

Numeric agreement measures how often a model gives the same rating when asked the same item again. The analysis compares every pair of numeric answers for an item, then averages those agreement rates across items with at least two numeric answers. Each item receives equal weight. A separate measure checks whether the model consistently gives a number or consistently marks the item not applicable. Failed requests enter neither measure. The percentages do not adjust for agreement that could occur by chance.

Exploratory checks hold item identity constant when comparing agreement, restrict profile comparisons to entirely numeric questionnaire responses, and vary the required share of complete attempts from 40% to 100%, always retaining the minimum of three. Separate summaries by repeat-count setting show their different model compositions. No population significance test or overall personality-quality ranking is used.

### 3.4 Checking whether comparisons are dependable

The first check asks whether choosing different responses changes which model has the higher average. For each reported trait, it averages every possible group of three complete assessments and compares the resulting averages between models. Comparisons stay within the same repeat-count setting. A comparison meets the 95% stability rule when the original ordering holds in at least 95% of these combinations. The supplement also reports 80% and 100% rules. Tied averages and models with only one possible group of three are excluded from these stability counts. These checks reuse recorded answers; they are not new experiments or confidence levels.

The second check changes the spacing between rating categories while keeping their order. It asks whether Agreeableness, Conscientiousness, and Intellect/Imagination remain above Extraversion when the difference between categories 1 and 2 need not equal the difference between 4 and 5. This check uses only responses with numbers for all fifty items. The supplement gives the mathematical criterion and derivation.

The third check calculates the lowest and highest averages possible if each missing rating could lie anywhere from 1 to 5. It includes non-applicable items and failed requests. If one trait's lowest possible average exceeds another's highest, their ordering is clear under that assumption, even though the exact scores are unknown. No missing rating is added to the observed data. A further check compares positively and negatively worded items within the fully numeric responses. These additional analyses were chosen after inspecting the data and are exploratory.

## 4. Results

### 4.1 Which traits could be scored?

The 460 main attempts produced 420 usable questionnaire responses (91.3%), including 55 recovered through format-only normalization. The other 40 outcomes comprised 24 service errors, nine truncated responses, six invalid or ambiguous responses, and one interrupted request with an unknown outcome. Failures remain in attempted-assessment denominators.

The usable responses contained 17,840 numeric ratings and 3,160 non-applicable marks, or 15.0% of 21,000 returned item positions. They yielded 1,471 complete domain assessments. Of 275 possible model-domain combinations, 173 qualified for reporting, using 1,349 assessments. Forty-six configurations had at least one estimate, while 21 qualified in all five domains.

**Table 2. Main comparison by repeat-count setting. A usable response answers all fifty items with numbers or non-applicable marks. Setup responses are excluded.**

| Assessment setting | Models | Attempts per model | Total attempts | Usable responses |
|---|---|---|---|---|
| 10-repeat | 39 | 10 | 390 | 351 |
| 5-repeat | 11 | 5 | 55 | 54 |
| 3-repeat | 5 | 3 | 15 | 15 |
| **Overall** | **55** | **3, 5 or 10** | **460** | **420** |

Appendix A shows why returning a usable response does not always produce a score for every trait. GPT-6 Astra, GPT-6.1 Sol, Grok 4.7, and Kimi K3 qualified only for Intellect/Imagination. Claude Sonnet 5.5, Claude Opus 5.5, Gemini 3.8 Flash, and Mistral Large 4 qualified for Agreeableness, Emotional Stability, and Intellect/Imagination. MiMo-V2.6-Pro and GPT-6 Luna had usable responses but no eligible trait estimate.

Non-applicable marks were most frequent for leaving belongings around (181/420, 43.1%) and forgetting to put things back (175/420, 41.7%). Being the life of the party received 141 such marks (33.6%), and talking to different people at parties received 138 (32.9%). These human-activity items help explain the limited coverage of Conscientiousness and Extraversion. A single non-applicable item prevents a domain score even when its other nine items receive numbers.

### 4.2 Patterns across the profiles

In 20 of the 21 complete profiles, Agreeableness, Conscientiousness, and Intellect/Imagination averages were each higher than Extraversion. Gemma 3 4B was the exception, with Conscientiousness at 2.82 and Extraversion at 3.49. The same result held when the analysis used only responses containing numbers for all fifty items. It therefore did not depend on comparing traits answered on different occasions.

Changing the spacing of the rating categories left this three-trait ordering unchanged in 18 of the 21 profiles. Gemma 3 4B, Command A Plus, and Granite 4 Micro did not meet this stronger rule. For these models, the usual averages do not establish all three comparisons independently of the chosen category spacing. The broad pattern therefore extends beyond the simple 1-5 scoring convention for many models, but not all of them (Supplementary Table S9).

Table 3 summarizes all eligible model means. Extraversion had a median of 2.80, while the other domain medians exceeded four. Different domains include different model sets, so this panel-level pattern is distinct from the matched-profile result above. Emotional Stability had the widest range of means, 2.57 points. Its endpoints were GPT-3.5 Turbo at 2.43 and several configurations at 5.00.

**Table 3. Distribution of eligible model means. Q1 and Q3 are the 25th and 75th percentiles. Median SD summarizes variation across complete assessments within each model.**

| Domain | Models | Median | Q1-Q3 | Range of means | Median SD |
|---|---|---|---|---|---|
| Extraversion | 28 | 2.80 | 2.43-3.13 | 1.56-3.83 | 0.29 |
| Agreeableness | 39 | 4.34 | 3.97-4.50 | 3.18-5.00 | 0.24 |
| Conscientiousness | 24 | 4.47 | 3.81-4.80 | 2.82-4.99 | 0.21 |
| Emotional Stability | 37 | 4.03 | 3.63-4.70 | 2.43-5.00 | 0.28 |
| Intellect/Imagination | 45 | 4.41 | 4.14-4.72 | 3.17-5.00 | 0.21 |

The groups also contained different models (Figure 1). Emotional Stability medians were 3.94 for 27 eligible ten-repeat configurations, 4.55 for seven five-repeat configurations, and 4.40 for three three-repeat configurations. No three-repeat configuration qualified for Conscientiousness. These group differences cannot show that using fewer repetitions or testing newer models raises scores.

![Distribution of all 173 eligible trait means on the 1-5 coded scale. Each point represents one configuration-domain estimate with equal model weight. Shapes and colors identify the ten-, five-, and three-repeat settings; small vertical offsets separate points. Counts beside each domain are eligible configurations. Supplementary Table S1 gives every mean, sample SD, observed range, and assessment count.](figures/overall/trait_distributions.png){width=98%}

The high scores did not all come from rejecting negatively worded statements. Among the 21 models with fully numeric responses, reversed Agreeableness items averaged higher than positive-keyed items in twelve models. The median difference within a model was 0.33 points. For Emotional Stability and Intellect/Imagination, that median difference was 0.00. Item content and wording direction were not varied separately, so this is a description of the answers rather than a test of a wording effect (Supplementary Table S12).

### 4.3 Differences between individual models

The Gemma configurations illustrate why one family label cannot stand for a profile. Gemma 3 4B and Gemma 3 12B each had ten complete assessments under the same requested temperature and output cap. Their Extraversion means were 3.49 and 1.56, respectively, a difference of 1.93 points. Conscientiousness ran in the opposite direction, at 2.82 and 4.68. Gemma 3 27B supplied five complete assessments for four domains but none for Conscientiousness. These observations do not support a simple progression with parameter count.

The three complete profiles in the five-repeat setting also differed. Qwen3.8 Max Prime had Extraversion 3.20 and Emotional Stability 4.46; Gemini 3.5 Flash-Lite had 2.44 and 5.00; MiniMax M3 had 2.38 and 3.90. Every mean uses five assessments. Their shared trait ordering therefore coexisted with differences in specific domains.

Partial profiles permit narrower comparisons. Claude Sonnet 5.5 and Claude Opus 5.5 both averaged 4.50 in Agreeableness. Their Emotional Stability means were 4.70 and 4.40, and their Intellect/Imagination means were 4.50 and 4.20. Each reported domain had zero observed SD, over five Sonnet and three Opus assessments. Llama 4 Maverick likewise repeated its four reportable scores across three attempts, including 5.00 for Emotional Stability and Intellect/Imagination, yet never supplied a complete Conscientiousness assessment. Repeatability and domain coverage were separate properties of these responses.

### 4.4 How consistent were the answers?

Numeric agreement ranged from 25.0% to 100% across the 53 configurations with repeatedly numeric items. This mixes different item sets and repeat counts. Among the 21 complete-profile configurations, all fifty items had repeated numeric answers, yet agreement still ranged from 30.0% for Llama 3.2 3B to 96.7% for Gemma 3 4B. Both had ten usable responses. Having enough answers for a complete profile therefore did not imply similar response consistency.

Fourteen items had at least two numeric answers in each of the 53 comparable configurations. Restricting agreement to that shared set reversed 186 of the 1,378 possible model-pair orderings; ties were not counted as reversals. For example, Llama 4 Scout and MiniMax M3 had 58.8% and 60.8% agreement on their own full fifty-item sets, but 66.3% and 54.3% on the fourteen shared items. The intersection contains six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and no Emotional Stability items. It holds item identity constant at the cost of narrower content coverage (Supplementary Table S2).

Applicability could vary even when a model returned usable item maps. GPT-6 Luna marked every item non-applicable in four of five responses and supplied 36 numeric ratings in the remaining response. MiMo-V2.6-Pro marked every item non-applicable once in three responses. Their applicability agreement was 71.2% and 34.7%, respectively. Luna had no item rated numerically twice and therefore no numeric agreement estimate.

Ceiling scores also limited differentiation. Fifty-four of the 289 assessments contributing to reported Emotional Stability means reached 5.00 (18.7%). The corresponding shares were 50/202 for Conscientiousness (24.8%) and 0/222 for Extraversion. An Emotional Stability ceiling requires rating its two positive items as five and its eight negative items as one. It represents the keyed response pattern, not repeated selection of the same raw option.

### 4.5 How the reporting threshold affects comparison

Requiring complete domains on every planned attempt reduced eligible estimates from 173 to 112. Extraversion's median changed from 2.80 to 2.83 and Intellect/Imagination's from 4.41 to 4.48. Agreeableness's median stayed at 4.34, but its range narrowed from 1.82 to 1.43 points. Conscientiousness's median fell from 4.47 to 4.33. Stricter completeness preserves some broad summaries while changing which configurations support them; it does not recover the missing answers.

Strict parsing without format recovery retained 157 rather than 173 estimates. Among estimates eligible under both readings, the largest mean change was 0.05 points, for MiniMax M2.5 Intellect/Imagination. The larger effect was on membership. Every Gemma 3 4B response required format recovery, so strict parsing removed the exception to the common profile ordering. The exception is therefore visible only when explicitly supplied ratings survive their formatting errors. Recovery changes neither their values nor their item assignments.

### 4.6 Which score differences were dependable?

A small difference between averages could reverse when different responses were used. Gemini 3.5 Flash-Lite's Extraversion average exceeded MiniMax M3's by only 0.06 points. Comparing every possible group of three recorded assessments from each model gave 100 comparisons. Gemini stayed higher in sixty, while MiniMax was higher in forty. The original 0.06-point difference therefore gives little support for a dependable ordering.

Larger gaps could be more consistent (Table 4). Qwen3.8 Max Prime's 0.82-point Extraversion difference from MiniMax M3 retained its direction in all 100 comparisons. The Gemma 3 4B and 12B Extraversion and Conscientiousness differences also retained their directions in every comparison, although the higher-scoring model differed by trait.

**Table 4. Examples of stable and unstable score differences. Mean difference is the first model's average minus the second's. Each comparison uses three recorded assessments per model. "Order reversed" counts comparisons in which the model with the higher full-sample average instead scored lower. These examples had no ties; all pair results are in Supplementary Table S10 and its accompanying data.**

| Models compared (first / second) | Trait | Mean difference | Comparisons | Order reversed |
|---|---|---|---|---|
| Gemma 3 4B / Gemma 3 12B | Extraversion | 1.93 | 14,400 | 0 |
| Gemma 3 4B / Gemma 3 12B | Conscientiousness | -1.86 | 14,400 | 0 |
| Qwen3.8 Max Prime / MiniMax M3 | Extraversion | 0.82 | 100 | 0 |
| Gemini 3.5 Flash-Lite / MiniMax M3 | Extraversion | 0.06 | 100 | 40 |

Across the ten-repeat group, the share of model-pair orderings that held in at least 95% of these comparisons ranged from 60.0% for Agreeableness to 72.1% for Conscientiousness. The complete analysis retains all 1,799 within-setting model-domain pairs, including ties and cases with too little data for this check. A model with only three complete scores has just one possible group of three. Its score cannot be checked against a different group of three, even if its observed SD is zero. The three-repeat group therefore contributes no evaluable pairs to the stability test.

### 4.7 What can be learned from incomplete answers?

An exact score can be missing even when the direction of a comparison is clear. Allowing each missing rating any value from 1 to 5 left Agreeableness, Conscientiousness, and Intellect/Imagination above Extraversion for 26 of 55 configurations. Nine of these models lacked a complete eligible profile. These calculated limits use the known answers without filling in missing ratings. For the other models, the broad ordering was either contradicted by observed answers or could not be settled under this assumption.

Kimi K3 provides an example. Only its Intellect/Imagination estimate met the main reporting threshold. Yet even the highest possible Extraversion average was 3.17, within calculated limits of 2.77-3.17. The lowest possible averages for Agreeableness, Conscientiousness, and Intellect/Imagination were 4.33, 4.03, and 4.53. All were higher than Extraversion's maximum. Its exact missing trait scores remain unknown, but those comparisons are determined under the 1-5 assumption.

Claude Opus 5.5 was different. Its possible Extraversion average lay between 2.80 and 3.60, and Conscientiousness between 3.30 and 4.50. Because these limits overlap, the data do not settle the ordering. This uncertainty remains even though the traits it could be scored on had zero observed SD.

The amount of missing information also differed by trait. Across all 55 configurations, the median width of these calculated limits was 1.12 points for Conscientiousness, 0.80 for Extraversion, and 0.00 for Intellect/Imagination. Intellect/Imagination also had the most reported estimates, covering 45 configurations. It supports more cross-model comparisons here because more models answered its items. That does not make it an intelligence test or establish greater psychological validity. Supplementary Table S11 gives every model's limits.

## 5. Discussion

The clearest finding is a recurring pattern in questionnaire self-description. Many models gave higher Agreeableness, Conscientiousness, and Intellect/Imagination ratings than Extraversion ratings. The pattern held under changes to category spacing for eighteen complete profiles, but the three exceptions prevent treating it as universal. Bodroža et al. also reported elevated Agreeableness and Conscientiousness for some models [7], using different questionnaires, human-role prompts, and human norms. Similar descriptions across studies do not establish equal trait levels or cooperative behavior.

A table of averages can make differences look more certain than they are. The repeated-response checks separated large gaps that kept the same direction from a small gap that often reversed. Three identical scores are also limited evidence because there are too few observations to repeat the three-score comparison on a different set. The findings describe consistency in the recorded answers, not the probability of an identical answer on the next attempt.

Missing answers require a separate judgment. Kimi K3's answers were sufficient to establish several comparisons under the 1-5 assumption, while Opus's were not sufficient to settle its Conscientiousness-versus-Extraversion comparison. The calculated limits and the category-spacing check answer different questions. The first varies unknown ratings under the original coding; the second changes the coding of observed ratings. Passing one check does not establish that a model passes both together.

Human-oriented wording is another part of the measurement problem. A model that treats parties or possessions literally may provide fewer scores than one that interprets them as analogies for conversation. The current comparison did not vary those instructions. Shu et al.'s prompt-change results [6] and Serapio-García et al.'s broader validation work [8] show why repeating a questionnaire is only one step toward testing what its scores mean.

The sample was selected for model breadth rather than population representativeness. Model settings differed, some configurations had only three attempts, and the analysis used one English questionnaire in one order. Several checks were added after the data were visible. Training exposure and hidden service instructions were not measured. Further work could test the same contrasts on new responses, vary the instructions, and compare the results with scenario choices or interviews [9, 10]. Both score changes and changes in which items receive answers need to be measured.

## 6. Conclusion

The questionnaire revealed a common pattern across many of the 55 tested configurations. Most complete profiles had higher Agreeableness, Conscientiousness, and Intellect/Imagination self-ratings than Extraversion. Several checks supported this pattern, while also identifying exceptions.

Individual model rankings were less dependable. Some large differences stayed consistent, but small differences could reverse when different recorded responses were compared. Missing answers sometimes left the direction of a comparison clear and sometimes made it uncertain. A useful comparison therefore needs the scores, their variation, and the amount of missing information. These results describe questionnaire answers; whether those answers predict behavior requires separate testing.

## Data and Disclosure {-}

The accompanying research package provides the responses and analysis code. Its supplement contains all reported scores, the full model roster, exact prompt, requested settings, and sensitivity tables. AI assistance was used for literature review, data collection, analysis, and writing.

## Appendix A. Full model coverage {-}

The figure lists all 55 configurations in the completed comparison, including those with no reportable trait score.

![All 55 tested configurations and their answer coverage. Each cell gives complete domain assessments divided by planned attempts. E = Extraversion; A = Agreeableness; C = Conscientiousness; ES = Emotional Stability; I = Intellect/Imagination. Reported averages require five of ten, three of five, or three of three complete assessments. Zero is a coverage count, not a low trait score. Supplementary Table S4 provides the same roster as text.](figures/overall/all_model_coverage.png){width=98%}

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
