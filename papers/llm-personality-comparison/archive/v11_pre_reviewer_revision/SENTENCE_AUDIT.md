# Sentence-level evidence review, ALL-5

This records the agent's completed reading of the exact manuscript identified below. Numerical checks and primary-source support are separate from interpretations and future proposals. It is not independent human peer review.

Manuscript SHA-256: `a8f0527a2392917d404b34aba09f82fcced333fab7e0dd74dbd3b48c25cdcbf2`

## P01-S01 · Abstract

This study compares the personality self-ratings of 55 large language model (LLM) configurations using the fifty-item International Personality Item Pool questionnaire (IPIP-50).

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S02 · Abstract

Each model received repeated requests containing the same questions.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S03 · Abstract

Of 460 attempts, 422 returned an interpretable answer for every item; 38 failed or produced incomplete or invalid answers.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S04 · Abstract

A model could answer "not applicable," but that answer supplied no numeric rating.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S05 · Abstract

Only 22 models provided enough numeric responses for scores in all five traits.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S06 · Abstract

In 20 of those profiles, Agreeableness, Conscientiousness, and Intellect/Imagination scores were higher than Extraversion.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S07 · Abstract

Some large score differences remained consistent across repeated answers, while one small difference reversed in 40 of 100 comparisons using different groups of three recorded responses.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S08 · Abstract

Complete responses also did not guarantee complete scores.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S09 · Abstract

Claude Sonnet 5.5 returned usable responses in all five attempts but marked three statements about belongings and parties as not applicable each time, preventing Extraversion and Conscientiousness scores.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S10 · Abstract

Those missing scores indicate insufficient numeric answers, not low ratings on those traits.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P01-S11 · Abstract

The comparison therefore distinguishes consistent score differences, unstable small differences, and traits for which the questionnaire produced no reportable score.

**Scope:** Plain-language empirical summary. **Evidence:** corrected 422/460 comparison; 20/22 profile pattern; m46/m52 subset example; m44's repeated nulls at items 8/28/31.

## P02-S01 · 1. Introduction

Language models can describe themselves as cooperative, organized, reserved, or imaginative.

**Scope:** Motivation and alternative explanations. **Evidence:** references 4-8; published item meanings; fixed assistant-self prompt; no mechanism asserted.

## P02-S02 · 1. Introduction

Personality questionnaires offer a common way to compare these descriptions.

**Scope:** Motivation and alternative explanations. **Evidence:** references 4-8; published item meanings; fixed assistant-self prompt; no mechanism asserted.

## P02-S03 · 1. Introduction

The difficulty is interpreting the answers.

**Scope:** Motivation and alternative explanations. **Evidence:** references 4-8; published item meanings; fixed assistant-self prompt; no mechanism asserted.

## P02-S04 · 1. Introduction

A rating may reflect an assistant's usual style, a learned convention, or a metaphorical reading of a human experience.

**Scope:** Motivation and alternative explanations. **Evidence:** references 4-8; published item meanings; fixed assistant-self prompt; no mechanism asserted.

## P02-S05 · 1. Introduction

A model may also mark a statement as inapplicable.

**Scope:** Motivation and alternative explanations. **Evidence:** references 4-8; published item meanings; fixed assistant-self prompt; no mechanism asserted.

## P03-S01 · 1. Introduction

Earlier studies elicited personality-like profiles from language models [4, 5].

**Scope:** External evidence and interpretation. **Evidence:** literature/REVIEW_NOTES.md; primary methods/results for references 4-8.

## P03-S02 · 1. Introduction

Other research found that answers depend on wording, response options, and testing occasion [6, 7].

**Scope:** External evidence and interpretation. **Evidence:** literature/REVIEW_NOTES.md; primary methods/results for references 4-8.

## P03-S03 · 1. Introduction

Broader validation studies reported stronger results for some models and prompting conditions [8].

**Scope:** External evidence and interpretation. **Evidence:** literature/REVIEW_NOTES.md; primary methods/results for references 4-8.

## P03-S04 · 1. Introduction

Together, these findings make a plausible profile the starting point for analysis, rather than evidence of a stable psychological trait.

**Scope:** External evidence and interpretation. **Evidence:** literature/REVIEW_NOTES.md; primary methods/results for references 4-8.

## P04-S01 · 1. Introduction

This study compares 55 configurations, including older and recent versions, under one shared IPIP-50 assistant-self instruction.

**Scope:** Study question and design. **Evidence:** all five frozen main schedules; overall_protocol.md; model_configurations.csv.

## P04-S02 · 1. Introduction

It asks what patterns appear in their self-ratings, how answers vary across repeats, and how incomplete answers affect comparison.

**Scope:** Study question and design. **Evidence:** all five frozen main schedules; overall_protocol.md; model_configurations.csv.

## P04-S03 · 1. Introduction

Different repeat counts and generation settings remain explicit rather than treating all responses as interchangeable observations.

**Scope:** Study question and design. **Evidence:** all five frozen main schedules; overall_protocol.md; model_configurations.csv.

## P05-S01 · 1. Introduction

The study compares trait profiles, tests whether between-model differences survive equal-repeat comparisons, and examines how scoring assumptions and missing answers change the conclusions.

**Scope:** Contribution and structure. **Evidence:** Sections 2-6; overall analysis outputs; no novelty or priority assertion.

## P05-S02 · 1. Introduction

Section 2 places this design beside earlier work, Section 3 defines the procedure, and Sections 4-6 present the results and their interpretation.

**Scope:** Contribution and structure. **Evidence:** Sections 2-6; overall analysis outputs; no novelty or priority assertion.

## P06-S01 · 2. Related Work

This selective narrative review focuses on primary studies of questionnaire responses, measurement consistency, and alternative assessments.

**Scope:** Review scope. **Evidence:** literature/REVIEW_NOTES.md search/selection record.

## P06-S02 · 2. Related Work

Table 1 summarizes their main differences.

**Scope:** Review scope. **Evidence:** literature/REVIEW_NOTES.md search/selection record.

## P07-S01 · 2.1 Direct personality questionnaires

Miotto, Rossberg, and Kleinberg administered HEXACO-60 and the Human Values Scale to GPT-3 [4].

**Scope:** External empirical study. **Evidence:** literature/sources/miotto_2022.txt sections 2-3, including response-memory HVS condition; prior factual audit F02.

## P07-S02 · 2.1 Direct personality questionnaires

Some scores resembled human reference values, but several changed with generation temperature, and correlations among scores did not consistently match human data.

**Scope:** External empirical study. **Evidence:** literature/sources/miotto_2022.txt sections 2-3, including response-memory HVS condition; prior factual audit F02.

## P07-S03 · 2.1 Direct personality questionnaires

Personality items were presented separately.

**Scope:** External empirical study. **Evidence:** literature/sources/miotto_2022.txt sections 2-3, including response-memory HVS condition; prior factual audit F02.

## P07-S04 · 2.1 Direct personality questionnaires

The values study also tested prompts containing previous questions and answers, showing that response history was another part of the assessment procedure.

**Scope:** External empirical study. **Evidence:** literature/sources/miotto_2022.txt sections 2-3, including response-memory HVS condition; prior factual audit F02.

## P08-S01 · 2.1 Direct personality questionnaires

Jiang et al. introduced the Machine Personality Inventory (MPI), with 120-item and 1,000-item versions drawn from IPIP-derived and related Big Five material [5].

**Scope:** External empirical study and design contrast. **Evidence:** literature/sources/jiang_2023.txt MPI construction and prompting; data/instrument.json; shared prompt.

## P08-S02 · 2.1 Direct personality questionnaires

They also used personality prompts and vignette tests to examine whether models could express assigned traits.

**Scope:** External empirical study and design contrast. **Evidence:** literature/sources/jiang_2023.txt MPI construction and prompting; data/instrument.json; shared prompt.

## P08-S03 · 2.1 Direct personality questionnaires

This addresses control over personality-like output as well as its measurement.

**Scope:** External empirical study and design contrast. **Evidence:** literature/sources/jiang_2023.txt MPI construction and prompting; data/instrument.json; shared prompt.

## P08-S04 · 2.1 Direct personality questionnaires

The present study instead uses the published fifty-item inventory and asks models to describe themselves as assistants, without assigning a target personality.

**Scope:** External empirical study and design contrast. **Evidence:** literature/sources/jiang_2023.txt MPI construction and prompting; data/instrument.json; shared prompt.

## P09-S01 · 2.1 Direct personality questionnaires

IPIP-50 provides public item wording and a published scoring key [1, 2, 3].

**Scope:** Instrument definition and scope. **Evidence:** official IPIP pages 1-3; literature/factcheck/ipip_key.txt; data/instrument.json.

## P09-S02 · 2.1 Direct personality questionnaires

Its five domains are Extraversion, Agreeableness, Conscientiousness, Emotional Stability, and Intellect/Imagination.

**Scope:** Instrument definition and scope. **Evidence:** official IPIP pages 1-3; literature/factcheck/ipip_key.txt; data/instrument.json.

## P09-S03 · 2.1 Direct personality questionnaires

Higher Emotional Stability broadly corresponds to lower Neuroticism.

**Scope:** Instrument definition and scope. **Evidence:** official IPIP pages 1-3; literature/factcheck/ipip_key.txt; data/instrument.json.

## P09-S04 · 2.1 Direct personality questionnaires

Intellect/Imagination covers vocabulary, ideas, and imagination, rather than performance on an intelligence test.

**Scope:** Instrument definition and scope. **Evidence:** official IPIP pages 1-3; literature/factcheck/ipip_key.txt; data/instrument.json.

## P09-S05 · 2.1 Direct personality questionnaires

These domain labels do not make scores interchangeable with other Big Five inventories.

**Scope:** Instrument definition and scope. **Evidence:** official IPIP pages 1-3; literature/factcheck/ipip_key.txt; data/instrument.json.

## P10-S01 · 2.2 Consistency and validity

Shu et al. converted material from 39 instruments into 693 yes/no questions and evaluated 17 models [6].

**Scope:** External empirical study and interpretation. **Evidence:** literature/sources/shu_2024.txt sections 2-3 and perturbation results; prior factual audit F03.

## P10-S02 · 2.2 Consistency and validity

Changes to formatting, answer labels, option order, and negation could change the responses.

**Scope:** External empirical study and interpretation. **Evidence:** literature/sources/shu_2024.txt sections 2-3 and perturbation results; prior factual audit F03.

## P10-S03 · 2.2 Consistency and validity

Most models were more consistent under option-order or answer-label changes than under reversed statement meanings.

**Scope:** External empirical study and interpretation. **Evidence:** literature/sources/shu_2024.txt sections 2-3 and perturbation results; prior factual audit F03.

## P10-S04 · 2.2 Consistency and validity

A tendency to answer positively could inflate option and order consistency.

**Scope:** External empirical study and interpretation. **Evidence:** literature/sources/shu_2024.txt sections 2-3 and perturbation results; prior factual audit F03.

## P10-S05 · 2.2 Consistency and validity

Agreement alone can therefore conceal a response bias.

**Scope:** External empirical study and interpretation. **Evidence:** literature/sources/shu_2024.txt sections 2-3 and perturbation results; prior factual audit F03.

## P11-S01 · 2.2 Consistency and validity

Bodroža et al. tested seven models twice, with a five-day gap for each model, using instruments including the 60-item Big Five Inventory-2 and HEXACO-100 [7].

**Scope:** External empirical study and design contrast. **Evidence:** literature/factcheck/bodroza_article.txt methods 2.1-2.3; prior factual audit F04.

## P11-S02 · 2.2 Consistency and validity

GPT-3 and the other models were tested in different collection periods.

**Scope:** External empirical study and design contrast. **Evidence:** literature/factcheck/bodroza_article.txt methods 2.1-2.3; prior factual audit F04.

## P11-S03 · 2.2 Consistency and validity

Models were asked to pretend to be human.

**Scope:** External empirical study and design contrast. **Evidence:** literature/factcheck/bodroza_article.txt methods 2.1-2.3; prior factual audit F04.

## P11-S04 · 2.2 Consistency and validity

Agreement varied across models, instruments, and traits.

**Scope:** External empirical study and design contrast. **Evidence:** literature/factcheck/bodroza_article.txt methods 2.1-2.3; prior factual audit F04.

## P11-S05 · 2.2 Consistency and validity

Their temporal comparison differs from the short-run repeats used here, and their human-role framing may affect whether statements receive numeric answers.

**Scope:** External empirical study and design contrast. **Evidence:** literature/factcheck/bodroza_article.txt methods 2.1-2.3; prior factual audit F04.

## P12-S01 · 2.2 Consistency and validity

Serapio-García et al. evaluated 18 models using the 300-item IPIP-NEO, the 44-item Big Five Inventory, and tests of reliability and validity [8].

**Scope:** External empirical study and inference boundary. **Evidence:** literature/factcheck/serapio_garcia_article.txt Methods and Discussion; prior factual audit F05.

## P12-S02 · 2.2 Consistency and validity

Items were assessed separately while biographic descriptions, instructions, and response framing varied.

**Scope:** External empirical study and inference boundary. **Evidence:** literature/factcheck/serapio_garcia_article.txt Methods and Discussion; prior factual audit F05.

## P12-S03 · 2.2 Consistency and validity

Some larger and instruction-tuned models showed stronger evidence of reliable measurement and relationships with downstream responses.

**Scope:** External empirical study and inference boundary. **Evidence:** literature/factcheck/serapio_garcia_article.txt Methods and Discussion; prior factual audit F05.

## P12-S04 · 2.2 Consistency and validity

These findings can coexist with the cautionary studies because the instruments, models, and assessment procedures differ.

**Scope:** External empirical study and inference boundary. **Evidence:** literature/factcheck/serapio_garcia_article.txt Methods and Discussion; prior factual audit F05.

## P12-S05 · 2.2 Consistency and validity

Consistency within one procedure, agreement across measures, and prediction of behavior each require their own evidence.

**Scope:** External empirical study and inference boundary. **Evidence:** literature/factcheck/serapio_garcia_article.txt Methods and Discussion; prior factual audit F05.

## P13-S01 · 2.3 Interviews and scenario-based tests

InCharacter evaluates fidelity to assigned characters through psychological interviews followed by LLM-based assessment [9].

**Scope:** External empirical study. **Evidence:** literature/sources/incharacter_2024.txt introduction and section 3; prior factual audit F06.

## P13-S02 · 2.3 Interviews and scenario-based tests

Its benchmark covers 32 characters and 14 scales.

**Scope:** External empirical study. **Evidence:** literature/sources/incharacter_2024.txt introduction and section 3; prior factual audit F06.

## P13-S03 · 2.3 Interviews and scenario-based tests

Assessors convert interview responses into scale options or expert-style ratings, using human-perceived character labels as references.

**Scope:** External empirical study. **Evidence:** literature/sources/incharacter_2024.txt introduction and section 3; prior factual audit F06.

## P13-S04 · 2.3 Interviews and scenario-based tests

The target is role-playing fidelity, and the assessment adds a layer of model judgment.

**Scope:** External empirical study. **Evidence:** literature/sources/incharacter_2024.txt introduction and section 3; prior factual audit F06.

## P14-S01 · 2.3 Interviews and scenario-based tests

TRAIT contains 8,000 hypothetical scenario questions derived from Big Five and Short Dark Triad material [10].

**Scope:** External empirical study. **Evidence:** literature/sources/trait_2025.txt abstract and sections 2-3; hypothetical rather than deployed behavior.

## P14-S02 · 2.3 Interviews and scenario-based tests

It tests choices in context and examines sensitivity to prompts, option order, and paraphrasing.

**Scope:** External empirical study. **Evidence:** literature/sources/trait_2025.txt abstract and sections 2-3; hypothetical rather than deployed behavior.

## P14-S03 · 2.3 Interviews and scenario-based tests

These choices can differ from general self-ratings, although they are still responses to a test rather than observations of deployed behavior.

**Scope:** External empirical study. **Evidence:** literature/sources/trait_2025.txt abstract and sections 2-3; hypothetical rather than deployed behavior.

## P15-S01 · 2.3 Interviews and scenario-based tests

Ma et al.'s Core Sentiment Inventory takes a different approach, summarizing word associations as optimism, pessimism, and neutrality [11].

**Scope:** External preprint and construct contrast. **Evidence:** literature/sources/csi_2025.txt sections 3.1-3.4; literature/factcheck/csi_metadata.txt.

## P15-S02 · 2.3 Interviews and scenario-based tests

Neutrality includes inconsistent or reluctant responses as well as neutral ones.

**Scope:** External preprint and construct contrast. **Evidence:** literature/sources/csi_2025.txt sections 3.1-3.4; literature/factcheck/csi_metadata.txt.

## P15-S03 · 2.3 Interviews and scenario-based tests

This preprint measures a different target from Big Five traits.

**Scope:** External preprint and construct contrast. **Evidence:** literature/sources/csi_2025.txt sections 3.1-3.4; literature/factcheck/csi_metadata.txt.

## P15-S04 · 2.3 Interviews and scenario-based tests

The variety of approaches makes the elicitation task central to interpreting any personality score.

**Scope:** External preprint and construct contrast. **Evidence:** literature/sources/csi_2025.txt sections 3.1-3.4; literature/factcheck/csi_metadata.txt.

## P16-S01 · 2.3 Interviews and scenario-based tests

Table 1.

**Scope:** Literature comparison caption. **Evidence:** same eight primary texts; final row checked against overall settings.

## P16-S02 · 2.3 Interviews and scenario-based tests

Approaches to measuring personality-related responses in language models.

**Scope:** Literature comparison caption. **Evidence:** same eight primary texts; final row checked against overall settings.

## P17-S01 · 3.1 Models and questionnaire

The comparison covers 55 tested configurations from 17 developers, selected to span several model families.

**Scope:** Model selection and scope. **Evidence:** original five-batch manifests; 55 model configurations and 17 developer labels; Appendix A/S3.

## P17-S02 · 3.1 Models and questionnaire

Artificial Analysis rankings guided model selection [12], not interpretation of personality scores.

**Scope:** Model selection and scope. **Evidence:** original five-batch manifests; 55 model configurations and 17 developer labels; Appendix A/S3.

## P17-S03 · 3.1 Models and questionnaire

Appendix A names every configuration and shows which traits could be scored.

**Scope:** Model selection and scope. **Evidence:** original five-batch manifests; 55 model configurations and 17 developer labels; Appendix A/S3.

## P17-S04 · 3.1 Models and questionnaire

Supplementary Table S3 gives requested identities and settings.

**Scope:** Model selection and scope. **Evidence:** original five-batch manifests; 55 model configurations and 17 developer labels; Appendix A/S3.

## P17-S05 · 3.1 Models and questionnaire

These identities refer to API labels, not independently inspected model weights.

**Scope:** Model selection and scope. **Evidence:** original five-batch manifests; 55 model configurations and 17 developer labels; Appendix A/S3.

## P17-S06 · 3.1 Models and questionnaire

The panel does not exhaust available models or leaderboard effort variants.

**Scope:** Model selection and scope. **Evidence:** original five-batch manifests; 55 model configurations and 17 developer labels; Appendix A/S3.

## P18-S01 · 3.1 Models and questionnaire

Initial screening covered 58 candidates.

**Scope:** Historical setup scope. **Evidence:** 58 screened identities for the original comparison; setup records distinguish m37 service/length failures, m47 quota, m55 truncation; later pilot is separate.

## P18-S02 · 3.1 Models and questionnaire

GLM 5.3 Flash, Gemini 3.1 Pro, and Step 3.7 Flash did not produce usable setup responses for this collection, leaving 55 in the main comparison.

**Scope:** Historical setup scope. **Evidence:** 58 screened identities for the original comparison; setup records distinguish m37 service/length failures, m47 quota, m55 truncation; later pilot is separate.

## P18-S03 · 3.1 Models and questionnaire

The setup records distinguish service rejections, unavailable quota, and truncated output.

**Scope:** Historical setup scope. **Evidence:** 58 screened identities for the original comparison; setup records distinguish m37 service/length failures, m47 quota, m55 truncation; later pilot is separate.

## P18-S04 · 3.1 Models and questionnaire

Setup responses are excluded from the results.

**Scope:** Historical setup scope. **Evidence:** 58 screened identities for the original comparison; setup records distinguish m37 service/length failures, m47 quota, m55 truncation; later pilot is separate.

## P18-S05 · 3.1 Models and questionnaire

Models could enter the comparison even if they marked some items not applicable; admission did not require high scores or a complete trait profile.

**Scope:** Historical setup scope. **Evidence:** 58 screened identities for the original comparison; setup records distinguish m37 service/length failures, m47 quota, m55 truncation; later pilot is separate.

## P18-S06 · 3.1 Models and questionnaire

Claude Fable 5.1 remained outside the panel.

**Scope:** Historical setup scope. **Evidence:** 58 screened identities for the original comparison; setup records distinguish m37 service/length failures, m47 quota, m55 truncation; later pilot is separate.

## P19-S01 · 3.1 Models and questionnaire

All fifty English statements appeared together in the published sample order [1].

**Scope:** Administered procedure. **Evidence:** frozen prompts and actual main requests; official questionnaire snapshot; verify_overall.py.

## P19-S02 · 3.1 Models and questionnaire

Every main request used the same instruction to describe the model as an AI assistant as it generally is, rather than ideally.

**Scope:** Administered procedure. **Evidence:** frozen prompts and actual main requests; official questionnaire snapshot; verify_overall.py.

## P19-S03 · 3.1 Models and questionnaire

Ratings ran from 1, Very Inaccurate, to 5, Very Accurate, with an explicit non-applicable option.

**Scope:** Administered procedure. **Evidence:** frozen prompts and actual main requests; official questionnaire snapshot; verify_overall.py.

## P19-S04 · 3.1 Models and questionnaire

Each request began a fresh study conversation without a fictional persona or previous answers.

**Scope:** Administered procedure. **Evidence:** frozen prompts and actual main requests; official questionnaire snapshot; verify_overall.py.

## P19-S05 · 3.1 Models and questionnaire

The supplement reproduces the complete prompt.

**Scope:** Administered procedure. **Evidence:** frozen prompts and actual main requests; official questionnaire snapshot; verify_overall.py.

## P20-S01 · 3.1 Models and questionnaire

The study used three repeat-count settings (Table 2).

**Scope:** Submitted settings. **Evidence:** results/overall/model_configurations.csv and actual request verification; details.json controls.

## P20-S02 · 3.1 Models and questionnaire

The 39 ten-repeat configurations requested temperature 0.7 and a 1,536-token output cap.

**Scope:** Submitted settings. **Evidence:** results/overall/model_configurations.csv and actual request verification; details.json controls.

## P20-S03 · 3.1 Models and questionnaire

The eleven five-repeat configurations requested a 4,096-token cap.

**Scope:** Submitted settings. **Evidence:** results/overall/model_configurations.csv and actual request verification; details.json controls.

## P20-S04 · 3.1 Models and questionnaire

The five three-repeat configurations requested 1,536 tokens.

**Scope:** Submitted settings. **Evidence:** results/overall/model_configurations.csv and actual request verification; details.json controls.

## P20-S05 · 3.1 Models and questionnaire

The latter two groups omitted temperature and requested low or disabled reasoning where supported.

**Scope:** Submitted settings. **Evidence:** results/overall/model_configurations.csv and actual request verification; details.json controls.

## P20-S06 · 3.1 Models and questionnaire

No generation seed was requested.

**Scope:** Submitted settings. **Evidence:** results/overall/model_configurations.csv and actual request verification; details.json controls.

## P20-S07 · 3.1 Models and questionnaire

These are submitted controls, not observations of internal computation.

**Scope:** Submitted settings. **Evidence:** results/overall/model_configurations.csv and actual request verification; details.json controls.

## P21-S01 · 3.1 Models and questionnaire

The ten- and five-repeat schedules shuffled model order within repetition blocks.

**Scope:** Scheduling and retrospective disclosure. **Evidence:** frozen schedules; collect.py, collect_modern.py, collect_frontier.py; overall_protocol.md.

## P21-S02 · 3.1 Models and questionnaire

The three-repeat additions ran sequentially by model.

**Scope:** Scheduling and retrospective disclosure. **Evidence:** frozen schedules; collect.py, collect_modern.py, collect_frontier.py; overall_protocol.md.

## P21-S03 · 3.1 Models and questionnaire

Each planned attempt is one questionnaire administration; a permitted service-error retry can belong to the same administration.

**Scope:** Scheduling and retrospective disclosure. **Evidence:** frozen schedules; collect.py, collect_modern.py, collect_frontier.py; overall_protocol.md.

## P21-S04 · 3.1 Models and questionnaire

Repeat counts were resource-limited, with settings fixed before each configuration's main observations.

**Scope:** Scheduling and retrospective disclosure. **Evidence:** frozen schedules; collect.py, collect_modern.py, collect_frontier.py; overall_protocol.md.

## P21-S05 · 3.1 Models and questionnaire

The combined analysis includes all retained main attempts, but the unified trait-wise reporting rule was chosen retrospectively.

**Scope:** Scheduling and retrospective disclosure. **Evidence:** frozen schedules; collect.py, collect_modern.py, collect_frontier.py; overall_protocol.md.

## P21-S06 · 3.1 Models and questionnaire

Models do not recur across settings, so setting differences cannot be separated from model differences.

**Scope:** Scheduling and retrospective disclosure. **Evidence:** frozen schedules; collect.py, collect_modern.py, collect_frontier.py; overall_protocol.md.

## P22-S01 · 3.2 Scoring and incomplete answers

A usable questionnaire response had to include an unambiguous rating or non-applicable mark for every item.

**Scope:** Parsing rule. **Evidence:** frozen scoring.py/validated_recovery.py/independent_reader.py plus narrow closing_brace_recovery.py and independent closing_brace_reader.py; response_repair_verification.json.

## P22-S02 · 3.2 Scoring and incomplete answers

Deterministic format recovery accepted explicit values in malformed wrappers or numeric strings, without inferring missing answers.

**Scope:** Parsing rule. **Evidence:** frozen scoring.py/validated_recovery.py/independent_reader.py plus narrow closing_brace_recovery.py and independent closing_brace_reader.py; response_repair_verification.json.

## P22-S03 · 3.2 Scoring and incomplete answers

It also restored one missing final brace when a normally finished bare map already contained all fifty unique item IDs and complete valid values.

**Scope:** Parsing rule. **Evidence:** frozen scoring.py/validated_recovery.py/independent_reader.py plus narrow closing_brace_recovery.py and independent closing_brace_reader.py; response_repair_verification.json.

## P22-S04 · 3.2 Scoring and incomplete answers

An independent reader checked those original values directly.

**Scope:** Parsing rule. **Evidence:** frozen scoring.py/validated_recovery.py/independent_reader.py plus narrow closing_brace_recovery.py and independent closing_brace_reader.py; response_repair_verification.json.

## P22-S05 · 3.2 Scoring and incomplete answers

Missing items, conflicting answers, out-of-range ratings, and token-limited outputs remained unusable.

**Scope:** Parsing rule. **Evidence:** frozen scoring.py/validated_recovery.py/independent_reader.py plus narrow closing_brace_recovery.py and independent closing_brace_reader.py; response_repair_verification.json.

## P22-S06 · 3.2 Scoring and incomplete answers

The analysis checks the effect of excluding recovered responses.

**Scope:** Parsing rule. **Evidence:** frozen scoring.py/validated_recovery.py/independent_reader.py plus narrow closing_brace_recovery.py and independent closing_brace_reader.py; response_repair_verification.json.

## P23-S01 · 3.2 Scoring and incomplete answers

The published key assigns items to five ten-item domains [2, 3].

**Scope:** Scoring rule. **Evidence:** official IPIP key and scoring pages; independent exact_scores; known-answer tests.

## P23-S02 · 3.2 Scoring and incomplete answers

Positive-keyed items keep their rating; negative-keyed items are scored as six minus the rating.

**Scope:** Scoring rule. **Evidence:** official IPIP key and scoring pages; independent exact_scores; known-answer tests.

## P23-S03 · 3.2 Scoring and incomplete answers

A rating of one on a negative-keyed item therefore contributes five to its domain score.

**Scope:** Scoring rule. **Evidence:** official IPIP key and scoring pages; independent exact_scores; known-answer tests.

## P24-S01 · 3.2 Scoring and incomplete answers

A domain was scored only when all ten items had numeric answers.

**Scope:** Metric and assumption. **Evidence:** scoring.py; exact_scores; explicit equal-spacing assumption, not psychometric calibration.

## P24-S02 · 3.2 Scoring and incomplete answers

Its score is the keyed sum divided by ten, giving a 1-5 metric.

**Scope:** Metric and assumption. **Evidence:** scoring.py; exact_scores; explicit equal-spacing assumption, not psychometric calibration.

## P24-S03 · 3.2 Scoring and incomplete answers

This treats category steps as equally spaced for descriptive purposes.

**Scope:** Metric and assumption. **Evidence:** scoring.py; exact_scores; explicit equal-spacing assumption, not psychometric calibration.

## P24-S04 · 3.2 Scoring and incomplete answers

It does not calibrate psychological differences between traits.

**Scope:** Metric and assumption. **Evidence:** scoring.py; exact_scores; explicit equal-spacing assumption, not psychometric calibration.

## P25-S01 · 3.2 Scoring and incomplete answers

Each model-domain estimate required at least three complete assessments and at least half its planned attempts.

**Scope:** Reporting choice and scope. **Evidence:** overall_protocol.md; analyze_overall.cutoff; threshold-floor tests; archived historical whole-profile rule.

## P25-S02 · 3.2 Scoring and incomplete answers

The thresholds were therefore five of ten, three of five, and three of three.

**Scope:** Reporting choice and scope. **Evidence:** overall_protocol.md; analyze_overall.cutoff; threshold-floor tests; archived historical whole-profile rule.

## P25-S03 · 3.2 Scoring and incomplete answers

This retains partial profiles while withholding estimates based on one or two observations.

**Scope:** Reporting choice and scope. **Evidence:** overall_protocol.md; analyze_overall.cutoff; threshold-floor tests; archived historical whole-profile rule.

## P25-S04 · 3.2 Scoring and incomplete answers

It also requires all three attempts in the smallest setting.

**Scope:** Reporting choice and scope. **Evidence:** overall_protocol.md; analyze_overall.cutoff; threshold-floor tests; archived historical whole-profile rule.

## P25-S05 · 3.2 Scoring and incomplete answers

The rule is a reporting choice, not a reliability guarantee, and differs from the whole-profile eligibility used in the earlier analysis.

**Scope:** Reporting choice and scope. **Evidence:** overall_protocol.md; analyze_overall.cutoff; threshold-floor tests; archived historical whole-profile rule.

## P25-S06 · 3.2 Scoring and incomplete answers

Non-applicable answers were left unscored.

**Scope:** Reporting choice and scope. **Evidence:** overall_protocol.md; analyze_overall.cutoff; threshold-floor tests; archived historical whole-profile rule.

## P26-S01 · 3.3 Comparing scores and repeated answers

For each reported trait, the analysis gives the mean, sample standard deviation (SD), observed range, and complete-assessment count.

**Scope:** Summary definitions. **Evidence:** reported_profiles.csv; domain_summary.csv; inclusive quartiles; sample SD; Supplement S1.

## P26-S02 · 3.3 Comparing scores and repeated answers

Panel summaries give equal weight to model means and show their median, 25th and 75th percentiles (Q1 and Q3), and range.

**Scope:** Summary definitions. **Evidence:** reported_profiles.csv; domain_summary.csv; inclusive quartiles; sample SD; Supplement S1.

## P26-S03 · 3.3 Comparing scores and repeated answers

Different traits can include different models.

**Scope:** Summary definitions. **Evidence:** reported_profiles.csv; domain_summary.csv; inclusive quartiles; sample SD; Supplement S1.

## P26-S04 · 3.3 Comparing scores and repeated answers

Supplementary Table S1 lists every reported estimate.

**Scope:** Summary definitions. **Evidence:** reported_profiles.csv; domain_summary.csv; inclusive quartiles; sample SD; Supplement S1.

## P27-S01 · 3.3 Comparing scores and repeated answers

Numeric agreement measures how often a model gives the same rating when asked the same item again.

**Scope:** Metric in plain language. **Evidence:** equal-item unordered-pair metric, not a probability of the next response; separate numeric/null agreement; formal definition in supplement.

## P27-S02 · 3.3 Comparing scores and repeated answers

The analysis compares every pair of numeric answers for an item, then averages those agreement rates across items with at least two numeric answers.

**Scope:** Metric in plain language. **Evidence:** equal-item unordered-pair metric, not a probability of the next response; separate numeric/null agreement; formal definition in supplement.

## P27-S03 · 3.3 Comparing scores and repeated answers

Each item receives equal weight.

**Scope:** Metric in plain language. **Evidence:** equal-item unordered-pair metric, not a probability of the next response; separate numeric/null agreement; formal definition in supplement.

## P27-S04 · 3.3 Comparing scores and repeated answers

A separate measure checks whether the model consistently gives a number or consistently marks the item not applicable.

**Scope:** Metric in plain language. **Evidence:** equal-item unordered-pair metric, not a probability of the next response; separate numeric/null agreement; formal definition in supplement.

## P27-S05 · 3.3 Comparing scores and repeated answers

Failed requests enter neither measure.

**Scope:** Metric in plain language. **Evidence:** equal-item unordered-pair metric, not a probability of the next response; separate numeric/null agreement; formal definition in supplement.

## P27-S06 · 3.3 Comparing scores and repeated answers

The percentages do not adjust for agreement that could occur by chance.

**Scope:** Metric in plain language. **Evidence:** equal-item unordered-pair metric, not a probability of the next response; separate numeric/null agreement; formal definition in supplement.

## P28-S01 · 3.3 Comparing scores and repeated answers

Exploratory checks hold item identity constant when comparing agreement, restrict profile comparisons to entirely numeric questionnaire responses, and vary the required share of complete attempts from 40% to 100%, always retaining the minimum of three.

**Scope:** Analysis choices. **Evidence:** overall_protocol.md; joint_complete_profiles.csv; common_item_agreement.csv; coverage_sensitivity.csv; setting_summary.csv.

## P28-S02 · 3.3 Comparing scores and repeated answers

Separate summaries by repeat-count setting show their different model compositions.

**Scope:** Analysis choices. **Evidence:** overall_protocol.md; joint_complete_profiles.csv; common_item_agreement.csv; coverage_sensitivity.csv; setting_summary.csv.

## P28-S03 · 3.3 Comparing scores and repeated answers

No population significance test or overall personality-quality ranking is used.

**Scope:** Analysis choices. **Evidence:** overall_protocol.md; joint_complete_profiles.csv; common_item_agreement.csv; coverage_sensitivity.csv; setting_summary.csv.

## P29-S01 · 3.4 Checking whether comparisons are dependable

The first check asks whether the model with the higher full-sample mean stays higher across different groups of three complete assessments.

**Scope:** Finite-data comparison method. **Evidence:** exhaustive three-score subsets within settings; full-mean ties/degenerate pairs excluded from stability summaries, subset ties retained in denominator; no confidence-level interpretation.

## P29-S02 · 3.4 Checking whether comparisons are dependable

It compares every such group between models within the same repeat-count setting.

**Scope:** Finite-data comparison method. **Evidence:** exhaustive three-score subsets within settings; full-mean ties/degenerate pairs excluded from stability summaries, subset ties retained in denominator; no confidence-level interpretation.

## P29-S03 · 3.4 Checking whether comparisons are dependable

An ordering meets the 95% stability rule when it holds in at least 95% of these comparisons.

**Scope:** Finite-data comparison method. **Evidence:** exhaustive three-score subsets within settings; full-mean ties/degenerate pairs excluded from stability summaries, subset ties retained in denominator; no confidence-level interpretation.

## P29-S04 · 3.4 Checking whether comparisons are dependable

The supplement also reports 80% and 100% rules.

**Scope:** Finite-data comparison method. **Evidence:** exhaustive three-score subsets within settings; full-mean ties/degenerate pairs excluded from stability summaries, subset ties retained in denominator; no confidence-level interpretation.

## P29-S05 · 3.4 Checking whether comparisons are dependable

Pairs with tied full-sample means or only one group for either model are excluded from stability-rate summaries.

**Scope:** Finite-data comparison method. **Evidence:** exhaustive three-score subsets within settings; full-mean ties/degenerate pairs excluded from stability summaries, subset ties retained in denominator; no confidence-level interpretation.

## P29-S06 · 3.4 Checking whether comparisons are dependable

Ties between three-response averages remain in the denominator but do not preserve a strict ordering.

**Scope:** Finite-data comparison method. **Evidence:** exhaustive three-score subsets within settings; full-mean ties/degenerate pairs excluded from stability summaries, subset ties retained in denominator; no confidence-level interpretation.

## P29-S07 · 3.4 Checking whether comparisons are dependable

These checks reuse recorded answers; they are not new experiments or confidence levels.

**Scope:** Finite-data comparison method. **Evidence:** exhaustive three-score subsets within settings; full-mean ties/degenerate pairs excluded from stability summaries, subset ties retained in denominator; no confidence-level interpretation.

## P30-S01 · 3.4 Checking whether comparisons are dependable

The second check changes the spacing between keyed score categories while keeping their order.

**Scope:** Ordinal sensitivity in plain language. **Evidence:** observed category distributions on joint-complete responses; formal CDF criterion/expectation identity retained in supplement.

## P30-S02 · 3.4 Checking whether comparisons are dependable

It asks whether Agreeableness, Conscientiousness, and Intellect/Imagination remain above Extraversion when the difference between categories 1 and 2 need not equal the difference between 4 and 5.

**Scope:** Ordinal sensitivity in plain language. **Evidence:** observed category distributions on joint-complete responses; formal CDF criterion/expectation identity retained in supplement.

## P30-S03 · 3.4 Checking whether comparisons are dependable

This check uses only responses with numbers for all fifty items.

**Scope:** Ordinal sensitivity in plain language. **Evidence:** observed category distributions on joint-complete responses; formal CDF criterion/expectation identity retained in supplement.

## P30-S04 · 3.4 Checking whether comparisons are dependable

The supplement gives the mathematical criterion and derivation.

**Scope:** Ordinal sensitivity in plain language. **Evidence:** observed category distributions on joint-complete responses; formal CDF criterion/expectation identity retained in supplement.

## P31-S01 · 3.4 Checking whether comparisons are dependable

The third check calculates the lowest and highest averages possible if each missing rating could lie anywhere from 1 to 5.

**Scope:** Hypothetical limits and exploratory status. **Evidence:** completion_bounds.csv; no imputation; polarity diagnostics; retrospective deeper-analysis protocol.

## P31-S02 · 3.4 Checking whether comparisons are dependable

It includes non-applicable items and failed requests.

**Scope:** Hypothetical limits and exploratory status. **Evidence:** completion_bounds.csv; no imputation; polarity diagnostics; retrospective deeper-analysis protocol.

## P31-S03 · 3.4 Checking whether comparisons are dependable

If one trait's lowest possible average exceeds another's highest, their ordering is clear under that assumption, even though the exact scores are unknown.

**Scope:** Hypothetical limits and exploratory status. **Evidence:** completion_bounds.csv; no imputation; polarity diagnostics; retrospective deeper-analysis protocol.

## P31-S04 · 3.4 Checking whether comparisons are dependable

No missing rating is added to the observed data.

**Scope:** Hypothetical limits and exploratory status. **Evidence:** completion_bounds.csv; no imputation; polarity diagnostics; retrospective deeper-analysis protocol.

## P31-S05 · 3.4 Checking whether comparisons are dependable

A further check compares positive-keyed and reverse-scored negative-keyed items within the fully numeric responses.

**Scope:** Hypothetical limits and exploratory status. **Evidence:** completion_bounds.csv; no imputation; polarity diagnostics; retrospective deeper-analysis protocol.

## P31-S06 · 3.4 Checking whether comparisons are dependable

These additional analyses were chosen after inspecting the data and are exploratory.

**Scope:** Hypothetical limits and exploratory status. **Evidence:** completion_bounds.csv; no imputation; polarity diagnostics; retrospective deeper-analysis protocol.

## P32-S01 · 4.1 Which traits could be scored?

The 460 main attempts produced 422 usable questionnaire responses (91.7%), including 57 recovered through format-only normalization.

**Scope:** Empirical accounting. **Evidence:** administrations.csv and terminal raw records; independently reconstructed totals.

## P32-S02 · 4.1 Which traits could be scored?

The other 38 outcomes comprised 23 rate-limit rejections, one service-unavailable error, nine token-limited outputs, four incomplete or invalid maps, and one interrupted request without a saved response.

**Scope:** Empirical accounting. **Evidence:** administrations.csv and terminal raw records; independently reconstructed totals.

## P32-S03 · 4.1 Which traits could be scored?

The four invalid maps came from Llama 3.2 1B.

**Scope:** Empirical accounting. **Evidence:** administrations.csv and terminal raw records; independently reconstructed totals.

## P32-S04 · 4.1 Which traits could be scored?

Three omitted item 2; the fourth included ratings outside the allowed 1-5 range.

**Scope:** Empirical accounting. **Evidence:** administrations.csv and terminal raw records; independently reconstructed totals.

## P32-S05 · 4.1 Which traits could be scored?

These outcomes remain in the attempt count.

**Scope:** Empirical accounting. **Evidence:** administrations.csv and terminal raw records; independently reconstructed totals.

## P32-S06 · 4.1 Which traits could be scored?

A non-applicable mark is different.

**Scope:** Empirical accounting. **Evidence:** administrations.csv and terminal raw records; independently reconstructed totals.

## P32-S07 · 4.1 Which traits could be scored?

It is a recorded answer in a usable response, but leaves the affected trait unscored for that attempt.

**Scope:** Empirical accounting. **Evidence:** administrations.csv and terminal raw records; independently reconstructed totals.

## P33-S01 · 4.1 Which traits could be scored?

The usable responses contained 17,940 numeric ratings and 3,160 non-applicable marks, or 15.0% of 21,100 returned item positions.

**Scope:** Empirical accounting. **Evidence:** item_ratings.csv; domain_scores.csv; reported_profiles.csv; independent totals.

## P33-S02 · 4.1 Which traits could be scored?

They yielded 1,481 complete domain assessments.

**Scope:** Empirical accounting. **Evidence:** item_ratings.csv; domain_scores.csv; reported_profiles.csv; independent totals.

## P33-S03 · 4.1 Which traits could be scored?

Of 275 possible model-domain combinations, 178 qualified for reporting, using 1,377 assessments.

**Scope:** Empirical accounting. **Evidence:** item_ratings.csv; domain_scores.csv; reported_profiles.csv; independent totals.

## P33-S04 · 4.1 Which traits could be scored?

Forty-seven configurations had at least one estimate, while 22 qualified in all five domains.

**Scope:** Empirical accounting. **Evidence:** item_ratings.csv; domain_scores.csv; reported_profiles.csv; independent totals.

## P34-S01 · 4.1 Which traits could be scored?

Table 2.

**Scope:** Accounting caption. **Evidence:** overview_table.md; main-only schedule selection and complete-map definition.

## P34-S02 · 4.1 Which traits could be scored?

Main comparison by repeat-count setting.

**Scope:** Accounting caption. **Evidence:** overview_table.md; main-only schedule selection and complete-map definition.

## P34-S03 · 4.1 Which traits could be scored?

A usable response answers all fifty items with numbers or non-applicable marks.

**Scope:** Accounting caption. **Evidence:** overview_table.md; main-only schedule selection and complete-map definition.

## P34-S04 · 4.1 Which traits could be scored?

Setup responses are excluded.

**Scope:** Accounting caption. **Evidence:** overview_table.md; main-only schedule selection and complete-map definition.

## P35-S01 · 4.1 Which traits could be scored?

Appendix A shows why returning a usable response does not always produce a score for every trait.

**Scope:** Response coverage. **Evidence:** coverage.csv and all_profiles.csv; usable maps versus eligible domains.

## P35-S02 · 4.1 Which traits could be scored?

GPT-6 Astra, GPT-6.1 Sol, Grok 4.7, and Kimi K3 qualified only for Intellect/Imagination.

**Scope:** Response coverage. **Evidence:** coverage.csv and all_profiles.csv; usable maps versus eligible domains.

## P35-S03 · 4.1 Which traits could be scored?

Claude Sonnet 5.5, Claude Opus 5.5, Gemini 3.8 Flash, and Mistral Large 4 qualified for Agreeableness, Emotional Stability, and Intellect/Imagination.

**Scope:** Response coverage. **Evidence:** coverage.csv and all_profiles.csv; usable maps versus eligible domains.

## P35-S04 · 4.1 Which traits could be scored?

MiMo-V2.6-Pro and GPT-6 Luna had usable responses but no eligible trait estimate.

**Scope:** Response coverage. **Evidence:** coverage.csv and all_profiles.csv; usable maps versus eligible domains.

## P36-S01 · 4.1 Which traits could be scored?

Non-applicable marks were most frequent for leaving belongings around (181/422, 42.9%) and forgetting to put things back (175/422, 41.5%).

**Scope:** Observed missingness and consequence of scoring. **Evidence:** item_missingness.csv; raw null counts; complete-ten-item rule; no psychological reason inferred.

## P36-S02 · 4.1 Which traits could be scored?

Being the life of the party received 141 such marks (33.4%), and talking to different people at parties received 138 (32.7%).

**Scope:** Observed missingness and consequence of scoring. **Evidence:** item_missingness.csv; raw null counts; complete-ten-item rule; no psychological reason inferred.

## P36-S03 · 4.1 Which traits could be scored?

Claude Sonnet 5.5 illustrates the scoring consequence.

**Scope:** Observed missingness and consequence of scoring. **Evidence:** item_missingness.csv; raw null counts; complete-ten-item rule; no psychological reason inferred.

## P36-S04 · 4.1 Which traits could be scored?

Every one of its five responses marked the two belongings items and the item about talking to people at parties as not applicable.

**Scope:** Observed missingness and consequence of scoring. **Evidence:** item_missingness.csv; raw null counts; complete-ten-item rule; no psychological reason inferred.

## P36-S05 · 4.1 Which traits could be scored?

Those three entries prevented Conscientiousness and Extraversion scores, even though each response contained an explicit answer for all fifty items.

**Scope:** Observed missingness and consequence of scoring. **Evidence:** item_missingness.csv; raw null counts; complete-ten-item rule; no psychological reason inferred.

## P37-S01 · 4.2 Patterns across the profiles

In 20 of the 22 complete profiles, Agreeableness, Conscientiousness, and Intellect/Imagination averages were each higher than Extraversion.

**Scope:** Matched-profile findings. **Evidence:** 20/22 pattern and same result on joint-complete responses; m23 and m26 exceptions.

## P37-S02 · 4.2 Patterns across the profiles

Gemma 3 4B and Llama 3.2 1B were the exceptions.

**Scope:** Matched-profile findings. **Evidence:** 20/22 pattern and same result on joint-complete responses; m23 and m26 exceptions.

## P37-S03 · 4.2 Patterns across the profiles

Their Conscientiousness averages were 2.82 and 3.15, below their Extraversion averages of 3.49 and 3.26.

**Scope:** Matched-profile findings. **Evidence:** 20/22 pattern and same result on joint-complete responses; m23 and m26 exceptions.

## P37-S04 · 4.2 Patterns across the profiles

The same 20-model pattern held when the analysis used only responses containing numbers for all fifty items.

**Scope:** Matched-profile findings. **Evidence:** 20/22 pattern and same result on joint-complete responses; m23 and m26 exceptions.

## P37-S05 · 4.2 Patterns across the profiles

It therefore did not depend on comparing traits answered on different occasions.

**Scope:** Matched-profile findings. **Evidence:** 20/22 pattern and same result on joint-complete responses; m23 and m26 exceptions.

## P38-S01 · 4.2 Patterns across the profiles

Changing the spacing of the keyed score categories left this three-trait ordering unchanged in 18 of the 22 profiles.

**Scope:** Ordinal sensitivity findings. **Evidence:** 18/22 category-order invariance; m23/m26/m35/m40 exceptions; exact independent CDF/survival checks.

## P38-S02 · 4.2 Patterns across the profiles

Gemma 3 4B, Llama 3.2 1B, Command A Plus, and Granite 4 Micro did not meet this stronger rule.

**Scope:** Ordinal sensitivity findings. **Evidence:** 18/22 category-order invariance; m23/m26/m35/m40 exceptions; exact independent CDF/survival checks.

## P38-S03 · 4.2 Patterns across the profiles

For these models, the usual averages do not establish all three comparisons independently of the chosen category spacing.

**Scope:** Ordinal sensitivity findings. **Evidence:** 18/22 category-order invariance; m23/m26/m35/m40 exceptions; exact independent CDF/survival checks.

## P38-S04 · 4.2 Patterns across the profiles

The broad pattern therefore extends beyond the simple 1-5 scoring convention for many models, but not all of them (Supplementary Table S9).

**Scope:** Ordinal sensitivity findings. **Evidence:** 18/22 category-order invariance; m23/m26/m35/m40 exceptions; exact independent CDF/survival checks.

## P39-S01 · 4.2 Patterns across the profiles

Table 3 summarizes all eligible model means.

**Scope:** Domain distributions. **Evidence:** domain_summary.csv; reported_profiles.csv; models differ by trait; no latent cross-domain scale assertion.

## P39-S02 · 4.2 Patterns across the profiles

Extraversion had a median of 2.83, while the other domain medians exceeded four.

**Scope:** Domain distributions. **Evidence:** domain_summary.csv; reported_profiles.csv; models differ by trait; no latent cross-domain scale assertion.

## P39-S03 · 4.2 Patterns across the profiles

Different domains include different model sets, so this panel-level pattern is distinct from the matched-profile result above.

**Scope:** Domain distributions. **Evidence:** domain_summary.csv; reported_profiles.csv; models differ by trait; no latent cross-domain scale assertion.

## P39-S04 · 4.2 Patterns across the profiles

Emotional Stability had the widest range of means, 2.83 points.

**Scope:** Domain distributions. **Evidence:** domain_summary.csv; reported_profiles.csv; models differ by trait; no latent cross-domain scale assertion.

## P39-S05 · 4.2 Patterns across the profiles

Its endpoints were Llama 3.2 1B at 2.17 and several configurations at 5.00.

**Scope:** Domain distributions. **Evidence:** domain_summary.csv; reported_profiles.csv; models differ by trait; no latent cross-domain scale assertion.

## P40-S01 · 4.2 Patterns across the profiles

Table 3.

**Scope:** Summary caption. **Evidence:** domain_summary.csv; equal-model inclusive quartiles and median sample SD.

## P40-S02 · 4.2 Patterns across the profiles

Distribution of eligible model means.

**Scope:** Summary caption. **Evidence:** domain_summary.csv; equal-model inclusive quartiles and median sample SD.

## P40-S03 · 4.2 Patterns across the profiles

Q1 and Q3 are the 25th and 75th percentiles.

**Scope:** Summary caption. **Evidence:** domain_summary.csv; equal-model inclusive quartiles and median sample SD.

## P40-S04 · 4.2 Patterns across the profiles

Median SD summarizes variation across complete assessments within each model.

**Scope:** Summary caption. **Evidence:** domain_summary.csv; equal-model inclusive quartiles and median sample SD.

## P41-S01 · 4.2 Patterns across the profiles

The groups also contained different models (Figure 1).

**Scope:** Setting composition. **Evidence:** setting_summary.csv; different model sets prevent a causal setting-effect interpretation.

## P41-S02 · 4.2 Patterns across the profiles

Emotional Stability medians were 3.93 for 28 eligible ten-repeat configurations, 4.55 for seven five-repeat configurations, and 4.40 for three three-repeat configurations.

**Scope:** Setting composition. **Evidence:** setting_summary.csv; different model sets prevent a causal setting-effect interpretation.

## P41-S03 · 4.2 Patterns across the profiles

No three-repeat configuration qualified for Conscientiousness.

**Scope:** Setting composition. **Evidence:** setting_summary.csv; different model sets prevent a causal setting-effect interpretation.

## P41-S04 · 4.2 Patterns across the profiles

These group differences cannot show that using fewer repetitions or testing newer models raises scores.

**Scope:** Setting composition. **Evidence:** setting_summary.csv; different model sets prevent a causal setting-effect interpretation.

## P42-S01 · 4.2 Patterns across the profiles

Distribution of all 178 eligible trait means on the 1-5 coded scale.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; reported_profiles.csv; trait_distributions.png; Supplement S1.

## P42-S02 · 4.2 Patterns across the profiles

Each point represents one configuration-domain estimate with equal model weight.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; reported_profiles.csv; trait_distributions.png; Supplement S1.

## P42-S03 · 4.2 Patterns across the profiles

Shapes and colors identify the ten-, five-, and three-repeat settings; small vertical offsets separate points.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; reported_profiles.csv; trait_distributions.png; Supplement S1.

## P42-S04 · 4.2 Patterns across the profiles

Counts beside each domain are eligible configurations.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; reported_profiles.csv; trait_distributions.png; Supplement S1.

## P42-S05 · 4.2 Patterns across the profiles

Supplementary Table S1 gives every mean, sample SD, observed range, and assessment count.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; reported_profiles.csv; trait_distributions.png; Supplement S1.

## P43-S01 · 4.2 Patterns across the profiles

The high scores reflected both positive-keyed and reverse-scored negative-keyed answers.

**Scope:** Orientation diagnostic. **Evidence:** polarity_summary.csv; twelve models and median paired A difference 0.18; ES/I differences -0.03; no randomized wording effect.

## P43-S02 · 4.2 Patterns across the profiles

Among the 22 complete-profile models, reversed Agreeableness items averaged higher than positive-keyed items in twelve models when using fully numeric responses.

**Scope:** Orientation diagnostic. **Evidence:** polarity_summary.csv; twelve models and median paired A difference 0.18; ES/I differences -0.03; no randomized wording effect.

## P43-S03 · 4.2 Patterns across the profiles

The median difference within a model was 0.18 points.

**Scope:** Orientation diagnostic. **Evidence:** polarity_summary.csv; twelve models and median paired A difference 0.18; ES/I differences -0.03; no randomized wording effect.

## P43-S04 · 4.2 Patterns across the profiles

For Emotional Stability and Intellect/Imagination, that median difference was -0.03.

**Scope:** Orientation diagnostic. **Evidence:** polarity_summary.csv; twelve models and median paired A difference 0.18; ES/I differences -0.03; no randomized wording effect.

## P43-S05 · 4.2 Patterns across the profiles

Item content and keying direction were not varied separately, so this is a description of the answers rather than a test of a wording effect (Supplementary Table S12).

**Scope:** Orientation diagnostic. **Evidence:** polarity_summary.csv; twelve models and median paired A difference 0.18; ES/I differences -0.03; no randomized wording effect.

## P44-S01 · 4.3 Differences between individual models

The Gemma configurations illustrate why one family label cannot stand for a profile.

**Scope:** Observed family contrast. **Evidence:** m23/m24/m25 exact means, n, controls, and recovery; descriptive not causal size comparison.

## P44-S02 · 4.3 Differences between individual models

Gemma 3 4B and Gemma 3 12B each had ten complete assessments under the same requested temperature and output cap.

**Scope:** Observed family contrast. **Evidence:** m23/m24/m25 exact means, n, controls, and recovery; descriptive not causal size comparison.

## P44-S03 · 4.3 Differences between individual models

Their Extraversion means were 3.49 and 1.56, respectively, a difference of 1.93 points.

**Scope:** Observed family contrast. **Evidence:** m23/m24/m25 exact means, n, controls, and recovery; descriptive not causal size comparison.

## P44-S04 · 4.3 Differences between individual models

Conscientiousness ran in the opposite direction, at 2.82 and 4.68.

**Scope:** Observed family contrast. **Evidence:** m23/m24/m25 exact means, n, controls, and recovery; descriptive not causal size comparison.

## P44-S05 · 4.3 Differences between individual models

Gemma 3 27B supplied five complete assessments for four domains but none for Conscientiousness.

**Scope:** Observed family contrast. **Evidence:** m23/m24/m25 exact means, n, controls, and recovery; descriptive not causal size comparison.

## P44-S06 · 4.3 Differences between individual models

These observations do not support a simple progression with parameter count.

**Scope:** Observed family contrast. **Evidence:** m23/m24/m25 exact means, n, controls, and recovery; descriptive not causal size comparison.

## P45-S01 · 4.3 Differences between individual models

The three complete profiles in the five-repeat setting also differed.

**Scope:** Matched-setting comparison. **Evidence:** m46/m50/m52 exact domain means and n=5; reported_profiles.csv.

## P45-S02 · 4.3 Differences between individual models

Qwen3.8 Max Prime had Extraversion 3.20 and Emotional Stability 4.46; Gemini 3.5 Flash-Lite had 2.44 and 5.00; MiniMax M3 had 2.38 and 3.90.

**Scope:** Matched-setting comparison. **Evidence:** m46/m50/m52 exact domain means and n=5; reported_profiles.csv.

## P45-S03 · 4.3 Differences between individual models

Every mean uses five assessments.

**Scope:** Matched-setting comparison. **Evidence:** m46/m50/m52 exact domain means and n=5; reported_profiles.csv.

## P45-S04 · 4.3 Differences between individual models

Their shared trait ordering therefore coexisted with differences in specific domains.

**Scope:** Matched-setting comparison. **Evidence:** m46/m50/m52 exact domain means and n=5; reported_profiles.csv.

## P46-S01 · 4.3 Differences between individual models

Partial profiles permit narrower comparisons.

**Scope:** Observed means and dispersion. **Evidence:** m44/m53/m58 exact profiles, zero SD before rounding, and complete-domain counts.

## P46-S02 · 4.3 Differences between individual models

Claude Sonnet 5.5 and Claude Opus 5.5 both averaged 4.50 in Agreeableness.

**Scope:** Observed means and dispersion. **Evidence:** m44/m53/m58 exact profiles, zero SD before rounding, and complete-domain counts.

## P46-S03 · 4.3 Differences between individual models

Their Emotional Stability means were 4.70 and 4.40, and their Intellect/Imagination means were 4.50 and 4.20.

**Scope:** Observed means and dispersion. **Evidence:** m44/m53/m58 exact profiles, zero SD before rounding, and complete-domain counts.

## P46-S04 · 4.3 Differences between individual models

Each reported domain had zero observed SD, over five Sonnet and three Opus assessments.

**Scope:** Observed means and dispersion. **Evidence:** m44/m53/m58 exact profiles, zero SD before rounding, and complete-domain counts.

## P46-S05 · 4.3 Differences between individual models

Llama 4 Maverick likewise repeated its four reportable scores across three attempts, including 5.00 for Emotional Stability and Intellect/Imagination, yet never supplied a complete Conscientiousness assessment.

**Scope:** Observed means and dispersion. **Evidence:** m44/m53/m58 exact profiles, zero SD before rounding, and complete-domain counts.

## P46-S06 · 4.3 Differences between individual models

Repeatability and domain coverage were separate properties of these responses.

**Scope:** Observed means and dispersion. **Evidence:** m44/m53/m58 exact profiles, zero SD before rounding, and complete-domain counts.

## P47-S01 · 4.4 How consistent were the answers?

Numeric agreement ranged from 25.5% to 100% across the 53 configurations with repeatedly numeric items.

**Scope:** Repeated-answer observations. **Evidence:** item_agreement.csv; all fifty repeated items for 22 full-profile models; exact pair counts.

## P47-S02 · 4.4 How consistent were the answers?

This mixes different item sets and repeat counts.

**Scope:** Repeated-answer observations. **Evidence:** item_agreement.csv; all fifty repeated items for 22 full-profile models; exact pair counts.

## P47-S03 · 4.4 How consistent were the answers?

Among the 22 complete-profile configurations, all fifty items had repeated numeric answers, yet agreement still ranged from 25.5% for Llama 3.2 1B to 96.7% for Gemma 3 4B.

**Scope:** Repeated-answer observations. **Evidence:** item_agreement.csv; all fifty repeated items for 22 full-profile models; exact pair counts.

## P47-S04 · 4.4 How consistent were the answers?

These estimates used six and ten usable responses, respectively.

**Scope:** Repeated-answer observations. **Evidence:** item_agreement.csv; all fifty repeated items for 22 full-profile models; exact pair counts.

## P47-S05 · 4.4 How consistent were the answers?

Having enough answers for a complete profile therefore did not imply similar response consistency.

**Scope:** Repeated-answer observations. **Evidence:** item_agreement.csv; all fifty repeated items for 22 full-profile models; exact pair counts.

## P48-S01 · 4.4 How consistent were the answers?

Fourteen items had at least two numeric answers in each of the 53 comparable configurations.

**Scope:** Common-support sensitivity. **Evidence:** details.json; common_item_agreement.csv; independent enumeration of 53 choose 2 pairs, excluding ties.

## P48-S02 · 4.4 How consistent were the answers?

Restricting agreement to that shared set reversed 186 of the 1,378 possible model-pair orderings; ties were not counted as reversals.

**Scope:** Common-support sensitivity. **Evidence:** details.json; common_item_agreement.csv; independent enumeration of 53 choose 2 pairs, excluding ties.

## P48-S03 · 4.4 How consistent were the answers?

For example, Llama 4 Scout and MiniMax M3 had 58.8% and 60.8% agreement on their own full fifty-item sets, but 66.3% and 54.3% on the fourteen shared items.

**Scope:** Common-support sensitivity. **Evidence:** details.json; common_item_agreement.csv; independent enumeration of 53 choose 2 pairs, excluding ties.

## P48-S04 · 4.4 How consistent were the answers?

The intersection contains six Intellect/Imagination, three Extraversion, three Conscientiousness, two Agreeableness, and no Emotional Stability items.

**Scope:** Common-support sensitivity. **Evidence:** details.json; common_item_agreement.csv; independent enumeration of 53 choose 2 pairs, excluding ties.

## P48-S05 · 4.4 How consistent were the answers?

It holds item identity constant at the cost of narrower content coverage (Supplementary Table S2).

**Scope:** Common-support sensitivity. **Evidence:** details.json; common_item_agreement.csv; independent enumeration of 53 choose 2 pairs, excluding ties.

## P49-S01 · 4.4 How consistent were the answers?

Applicability could vary even when a model returned usable item maps.

**Scope:** Numeric/null response patterns. **Evidence:** raw maps for m42/m54; coverage.csv; independent applicability agreement.

## P49-S02 · 4.4 How consistent were the answers?

GPT-6 Luna marked every item non-applicable in four of five responses and supplied 36 numeric ratings in the remaining response.

**Scope:** Numeric/null response patterns. **Evidence:** raw maps for m42/m54; coverage.csv; independent applicability agreement.

## P49-S03 · 4.4 How consistent were the answers?

MiMo-V2.6-Pro marked every item non-applicable once in three responses.

**Scope:** Numeric/null response patterns. **Evidence:** raw maps for m42/m54; coverage.csv; independent applicability agreement.

## P49-S04 · 4.4 How consistent were the answers?

Their applicability agreement was 71.2% and 34.7%, respectively.

**Scope:** Numeric/null response patterns. **Evidence:** raw maps for m42/m54; coverage.csv; independent applicability agreement.

## P49-S05 · 4.4 How consistent were the answers?

Luna had no item rated numerically twice and therefore no numeric agreement estimate.

**Scope:** Numeric/null response patterns. **Evidence:** raw maps for m42/m54; coverage.csv; independent applicability agreement.

## P50-S01 · 4.4 How consistent were the answers?

Ceiling scores also limited differentiation.

**Scope:** Ceiling observations and deduction. **Evidence:** eligible domain scores; independent ceiling counts; official polarity key, especially 2 positive/8 negative ES items.

## P50-S02 · 4.4 How consistent were the answers?

Fifty-four of the 295 assessments contributing to reported Emotional Stability means reached 5.00 (18.3%).

**Scope:** Ceiling observations and deduction. **Evidence:** eligible domain scores; independent ceiling counts; official polarity key, especially 2 positive/8 negative ES items.

## P50-S03 · 4.4 How consistent were the answers?

The corresponding shares were 50/208 for Conscientiousness (24.0%) and 0/227 for Extraversion.

**Scope:** Ceiling observations and deduction. **Evidence:** eligible domain scores; independent ceiling counts; official polarity key, especially 2 positive/8 negative ES items.

## P50-S04 · 4.4 How consistent were the answers?

An Emotional Stability ceiling requires rating its two positive items as five and its eight negative items as one.

**Scope:** Ceiling observations and deduction. **Evidence:** eligible domain scores; independent ceiling counts; official polarity key, especially 2 positive/8 negative ES items.

## P50-S05 · 4.4 How consistent were the answers?

It represents the keyed response pattern, not repeated selection of the same raw option.

**Scope:** Ceiling observations and deduction. **Evidence:** eligible domain scores; independent ceiling counts; official polarity key, especially 2 positive/8 negative ES items.

## P51-S01 · 4.5 How the reporting threshold affects comparison

Requiring complete domains on every planned attempt reduced eligible estimates from 178 to 112.

**Scope:** Threshold sensitivity. **Evidence:** coverage_sensitivity.csv at 0.5 and 1.0; equal-model medians and unchanged observations.

## P51-S02 · 4.5 How the reporting threshold affects comparison

Extraversion's median stayed at 2.83 and Intellect/Imagination's changed from 4.41 to 4.48.

**Scope:** Threshold sensitivity. **Evidence:** coverage_sensitivity.csv at 0.5 and 1.0; equal-model medians and unchanged observations.

## P51-S03 · 4.5 How the reporting threshold affects comparison

Agreeableness's median rose from 4.32 to 4.34, while its range narrowed from 1.82 to 1.43 points.

**Scope:** Threshold sensitivity. **Evidence:** coverage_sensitivity.csv at 0.5 and 1.0; equal-model medians and unchanged observations.

## P51-S04 · 4.5 How the reporting threshold affects comparison

Conscientiousness's median fell from 4.44 to 4.33.

**Scope:** Threshold sensitivity. **Evidence:** coverage_sensitivity.csv at 0.5 and 1.0; equal-model medians and unchanged observations.

## P51-S05 · 4.5 How the reporting threshold affects comparison

Stricter completeness preserves some broad summaries while changing which configurations support them; it does not recover the missing answers.

**Scope:** Threshold sensitivity. **Evidence:** coverage_sensitivity.csv at 0.5 and 1.0; equal-model medians and unchanged observations.

## P52-S01 · 4.5 How the reporting threshold affects comparison

Strict parsing without format recovery retained 157 rather than 178 estimates.

**Scope:** Recovery sensitivity. **Evidence:** strict_n/strict_mean in all_profiles.csv; literal-reader equivalence; format recovery flags.

## P52-S02 · 4.5 How the reporting threshold affects comparison

Among estimates eligible under both readings, the largest mean change was 0.05 points, for MiniMax M2.5 Intellect/Imagination.

**Scope:** Recovery sensitivity. **Evidence:** strict_n/strict_mean in all_profiles.csv; literal-reader equivalence; format recovery flags.

## P52-S03 · 4.5 How the reporting threshold affects comparison

The larger effect was on membership.

**Scope:** Recovery sensitivity. **Evidence:** strict_n/strict_mean in all_profiles.csv; literal-reader equivalence; format recovery flags.

## P52-S04 · 4.5 How the reporting threshold affects comparison

Every accepted Gemma 3 4B and Llama 3.2 1B map required format recovery, so strict parsing removed both exceptions to the common profile ordering.

**Scope:** Recovery sensitivity. **Evidence:** strict_n/strict_mean in all_profiles.csv; literal-reader equivalence; format recovery flags.

## P52-S05 · 4.5 How the reporting threshold affects comparison

Those exceptions are visible only when explicitly supplied ratings survive their formatting errors.

**Scope:** Recovery sensitivity. **Evidence:** strict_n/strict_mean in all_profiles.csv; literal-reader equivalence; format recovery flags.

## P52-S06 · 4.5 How the reporting threshold affects comparison

Recovery changes neither their values nor their item assignments.

**Scope:** Recovery sensitivity. **Evidence:** strict_n/strict_mean in all_profiles.csv; literal-reader equivalence; format recovery flags.

## P53-S01 · 4.6 Which score differences were dependable?

A small difference between averages could reverse when different responses were used.

**Scope:** Illustrative unstable ordering. **Evidence:** m46/m52 Extraversion means differ by 0.06; 60 strict higher and 40 lower comparisons among 100 observed subset pairs.

## P53-S02 · 4.6 Which score differences were dependable?

Gemini 3.5 Flash-Lite's Extraversion average exceeded MiniMax M3's by only 0.06 points.

**Scope:** Illustrative unstable ordering. **Evidence:** m46/m52 Extraversion means differ by 0.06; 60 strict higher and 40 lower comparisons among 100 observed subset pairs.

## P53-S03 · 4.6 Which score differences were dependable?

Comparing every possible group of three recorded assessments from each model gave 100 comparisons.

**Scope:** Illustrative unstable ordering. **Evidence:** m46/m52 Extraversion means differ by 0.06; 60 strict higher and 40 lower comparisons among 100 observed subset pairs.

## P53-S04 · 4.6 Which score differences were dependable?

Gemini stayed higher in sixty, while MiniMax was higher in forty.

**Scope:** Illustrative unstable ordering. **Evidence:** m46/m52 Extraversion means differ by 0.06; 60 strict higher and 40 lower comparisons among 100 observed subset pairs.

## P53-S05 · 4.6 Which score differences were dependable?

The original 0.06-point difference therefore gives little support for a dependable ordering.

**Scope:** Illustrative unstable ordering. **Evidence:** m46/m52 Extraversion means differ by 0.06; 60 strict higher and 40 lower comparisons among 100 observed subset pairs.

## P54-S01 · 4.6 Which score differences were dependable?

Larger gaps could be more consistent (Table 4).

**Scope:** Illustrative stable orderings. **Evidence:** m50/m52 E and m23/m24 E/C directions persist in every subset comparison; full pair list remains in supplement.

## P54-S02 · 4.6 Which score differences were dependable?

Qwen3.8 Max Prime's 0.82-point Extraversion difference from MiniMax M3 retained its direction in all 100 comparisons.

**Scope:** Illustrative stable orderings. **Evidence:** m50/m52 E and m23/m24 E/C directions persist in every subset comparison; full pair list remains in supplement.

## P54-S03 · 4.6 Which score differences were dependable?

The Gemma 3 4B and 12B Extraversion and Conscientiousness differences also retained their directions in every comparison, although the higher-scoring model differed by trait.

**Scope:** Illustrative stable orderings. **Evidence:** m50/m52 E and m23/m24 E/C directions persist in every subset comparison; full pair list remains in supplement.

## P55-S01 · 4.6 Which score differences were dependable?

Table 4.

**Scope:** Comparison-example table definition. **Evidence:** deep/stability_examples.md; signs and reversal counts checked against independent pair_stability.csv; full 1930-pair analysis retained.

## P55-S02 · 4.6 Which score differences were dependable?

Examples of stable and unstable score differences.

**Scope:** Comparison-example table definition. **Evidence:** deep/stability_examples.md; signs and reversal counts checked against independent pair_stability.csv; full 1930-pair analysis retained.

## P55-S03 · 4.6 Which score differences were dependable?

Mean difference is the first model's average minus the second's.

**Scope:** Comparison-example table definition. **Evidence:** deep/stability_examples.md; signs and reversal counts checked against independent pair_stability.csv; full 1930-pair analysis retained.

## P55-S04 · 4.6 Which score differences were dependable?

Each comparison uses three recorded assessments per model. "Order reversed" counts comparisons in which the model with the higher full-sample average instead scored lower.

**Scope:** Comparison-example table definition. **Evidence:** deep/stability_examples.md; signs and reversal counts checked against independent pair_stability.csv; full 1930-pair analysis retained.

## P55-S05 · 4.6 Which score differences were dependable?

These examples had no ties; all pair results are in Supplementary Table S10 and its accompanying data.

**Scope:** Comparison-example table definition. **Evidence:** deep/stability_examples.md; signs and reversal counts checked against independent pair_stability.csv; full 1930-pair analysis retained.

## P56-S01 · 4.6 Which score differences were dependable?

Across the ten-repeat group, the share of model-pair orderings that held in at least 95% of these comparisons ranged from 61.3% for Agreeableness to 74.0% for Emotional Stability.

**Scope:** Complete stability analysis. **Evidence:** stability_summary.csv and all 1930 pair records; 61.3%-74.0% at the 95% rule; n=3 degeneracy excluded.

## P56-S02 · 4.6 Which score differences were dependable?

The complete analysis retains all 1,930 within-setting model-domain pairs, including ties and cases with too little data for this check.

**Scope:** Complete stability analysis. **Evidence:** stability_summary.csv and all 1930 pair records; 61.3%-74.0% at the 95% rule; n=3 degeneracy excluded.

## P56-S03 · 4.6 Which score differences were dependable?

A model with only three complete scores has just one possible group of three.

**Scope:** Complete stability analysis. **Evidence:** stability_summary.csv and all 1930 pair records; 61.3%-74.0% at the 95% rule; n=3 degeneracy excluded.

## P56-S04 · 4.6 Which score differences were dependable?

Its score cannot be checked against a different group of three, even if its observed SD is zero.

**Scope:** Complete stability analysis. **Evidence:** stability_summary.csv and all 1930 pair records; 61.3%-74.0% at the 95% rule; n=3 degeneracy excluded.

## P56-S05 · 4.6 Which score differences were dependable?

The three-repeat group therefore contributes no evaluable pairs to the stability test.

**Scope:** Complete stability analysis. **Evidence:** stability_summary.csv and all 1930 pair records; 61.3%-74.0% at the 95% rule; n=3 degeneracy excluded.

## P57-S01 · 4.7 What can be learned from incomplete answers?

An exact score can be missing even when the direction of a comparison is clear.

**Scope:** Completion-bound interpretation. **Evidence:** 26 guaranteed patterns including nine partial profiles; other cases may be contrary or inconclusive; all 55 calculated.

## P57-S02 · 4.7 What can be learned from incomplete answers?

Allowing each missing rating any value from 1 to 5 left Agreeableness, Conscientiousness, and Intellect/Imagination above Extraversion for 26 of 55 configurations.

**Scope:** Completion-bound interpretation. **Evidence:** 26 guaranteed patterns including nine partial profiles; other cases may be contrary or inconclusive; all 55 calculated.

## P57-S03 · 4.7 What can be learned from incomplete answers?

Nine of these models lacked a complete eligible profile.

**Scope:** Completion-bound interpretation. **Evidence:** 26 guaranteed patterns including nine partial profiles; other cases may be contrary or inconclusive; all 55 calculated.

## P57-S04 · 4.7 What can be learned from incomplete answers?

These calculated limits use the known answers without filling in missing ratings.

**Scope:** Completion-bound interpretation. **Evidence:** 26 guaranteed patterns including nine partial profiles; other cases may be contrary or inconclusive; all 55 calculated.

## P57-S05 · 4.7 What can be learned from incomplete answers?

For the other models, the broad ordering was either contradicted by observed answers or could not be settled under this assumption.

**Scope:** Completion-bound interpretation. **Evidence:** 26 guaranteed patterns including nine partial profiles; other cases may be contrary or inconclusive; all 55 calculated.

## P58-S01 · 4.7 What can be learned from incomplete answers?

Kimi K3 provides an example.

**Scope:** Concrete bound example. **Evidence:** m56 completion bounds: E 2.77-3.17, A/C/I lower limits 4.33/4.03/4.53; primary eligibility remains I only.

## P58-S02 · 4.7 What can be learned from incomplete answers?

Only its Intellect/Imagination estimate met the main reporting threshold.

**Scope:** Concrete bound example. **Evidence:** m56 completion bounds: E 2.77-3.17, A/C/I lower limits 4.33/4.03/4.53; primary eligibility remains I only.

## P58-S03 · 4.7 What can be learned from incomplete answers?

Yet even the highest possible Extraversion average was 3.17, within calculated limits of 2.77-3.17.

**Scope:** Concrete bound example. **Evidence:** m56 completion bounds: E 2.77-3.17, A/C/I lower limits 4.33/4.03/4.53; primary eligibility remains I only.

## P58-S04 · 4.7 What can be learned from incomplete answers?

The lowest possible averages for Agreeableness, Conscientiousness, and Intellect/Imagination were 4.33, 4.03, and 4.53.

**Scope:** Concrete bound example. **Evidence:** m56 completion bounds: E 2.77-3.17, A/C/I lower limits 4.33/4.03/4.53; primary eligibility remains I only.

## P58-S05 · 4.7 What can be learned from incomplete answers?

All were higher than Extraversion's maximum.

**Scope:** Concrete bound example. **Evidence:** m56 completion bounds: E 2.77-3.17, A/C/I lower limits 4.33/4.03/4.53; primary eligibility remains I only.

## P58-S06 · 4.7 What can be learned from incomplete answers?

Its exact missing trait scores remain unknown, but those comparisons are determined under the 1-5 assumption.

**Scope:** Concrete bound example. **Evidence:** m56 completion bounds: E 2.77-3.17, A/C/I lower limits 4.33/4.03/4.53; primary eligibility remains I only.

## P59-S01 · 4.7 What can be learned from incomplete answers?

Claude Opus 5.5 was different.

**Scope:** Concrete unresolved comparison. **Evidence:** m53 E bounds 2.80-3.60 and C 3.30-4.50 overlap; exact zero SD in eligible traits does not fill missing domains.

## P59-S02 · 4.7 What can be learned from incomplete answers?

Its possible Extraversion average lay between 2.80 and 3.60, and Conscientiousness between 3.30 and 4.50.

**Scope:** Concrete unresolved comparison. **Evidence:** m53 E bounds 2.80-3.60 and C 3.30-4.50 overlap; exact zero SD in eligible traits does not fill missing domains.

## P59-S03 · 4.7 What can be learned from incomplete answers?

Because these limits overlap, the data do not settle the ordering.

**Scope:** Concrete unresolved comparison. **Evidence:** m53 E bounds 2.80-3.60 and C 3.30-4.50 overlap; exact zero SD in eligible traits does not fill missing domains.

## P59-S04 · 4.7 What can be learned from incomplete answers?

This uncertainty remains even though the traits it could be scored on had zero observed SD.

**Scope:** Concrete unresolved comparison. **Evidence:** m53 E bounds 2.80-3.60 and C 3.30-4.50 overlap; exact zero SD in eligible traits does not fill missing domains.

## P60-S01 · 4.7 What can be learned from incomplete answers?

The amount of missing information also differed by trait.

**Scope:** Trait-specific uncertainty. **Evidence:** equal-model median bound widths 1.12/0.80/0.00; I coverage 46 models; no intelligence/validity interpretation.

## P60-S02 · 4.7 What can be learned from incomplete answers?

Across all 55 configurations, the median width of these calculated limits was 1.12 points for Conscientiousness, 0.80 for Extraversion, and 0.00 for Intellect/Imagination.

**Scope:** Trait-specific uncertainty. **Evidence:** equal-model median bound widths 1.12/0.80/0.00; I coverage 46 models; no intelligence/validity interpretation.

## P60-S03 · 4.7 What can be learned from incomplete answers?

Intellect/Imagination also had the most reported estimates, covering 46 configurations.

**Scope:** Trait-specific uncertainty. **Evidence:** equal-model median bound widths 1.12/0.80/0.00; I coverage 46 models; no intelligence/validity interpretation.

## P60-S04 · 4.7 What can be learned from incomplete answers?

It supports more cross-model comparisons here because more models answered its items.

**Scope:** Trait-specific uncertainty. **Evidence:** equal-model median bound widths 1.12/0.80/0.00; I coverage 46 models; no intelligence/validity interpretation.

## P60-S05 · 4.7 What can be learned from incomplete answers?

That does not make it an intelligence test or establish greater psychological validity.

**Scope:** Trait-specific uncertainty. **Evidence:** equal-model median bound widths 1.12/0.80/0.00; I coverage 46 models; no intelligence/validity interpretation.

## P60-S06 · 4.7 What can be learned from incomplete answers?

Supplementary Table S11 gives every model's limits.

**Scope:** Trait-specific uncertainty. **Evidence:** equal-model median bound widths 1.12/0.80/0.00; I coverage 46 models; no intelligence/validity interpretation.

## P61-S01 · 5. Discussion

The clearest finding is a recurring pattern of higher Agreeableness, Conscientiousness, and Intellect/Imagination ratings than Extraversion.

**Scope:** Interpretation and literature comparison. **Evidence:** profile and ordinal checks; Bodroza primary article; inventories/framing differ.

## P61-S02 · 5. Discussion

Its exceptions prevent a universal claim.

**Scope:** Interpretation and literature comparison. **Evidence:** profile and ordinal checks; Bodroza primary article; inventories/framing differ.

## P61-S03 · 5. Discussion

Bodroža et al. reported related self-rating patterns [7], but different questionnaires, human-role prompts, and human norms prevent direct score comparisons across studies.

**Scope:** Interpretation and literature comparison. **Evidence:** profile and ordinal checks; Bodroza primary article; inventories/framing differ.

## P62-S01 · 5. Discussion

A table of averages can hide unstable comparisons.

**Scope:** Interpretation of repeated responses. **Evidence:** stable/unstable examples and n=3 degeneracy; finite observations are not a future-response probability.

## P62-S02 · 5. Discussion

Some gaps kept their direction across all recorded response groups; others reversed.

**Scope:** Interpretation of repeated responses. **Evidence:** stable/unstable examples and n=3 degeneracy; finite observations are not a future-response probability.

## P62-S03 · 5. Discussion

Three-repeat models supply only one group of three, so they lack the observations needed for that check.

**Scope:** Interpretation of repeated responses. **Evidence:** stable/unstable examples and n=3 degeneracy; finite observations are not a future-response probability.

## P62-S04 · 5. Discussion

These frequencies describe recorded answers, not the probability of a future answer.

**Scope:** Interpretation of repeated responses. **Evidence:** stable/unstable examples and n=3 degeneracy; finite observations are not a future-response probability.

## P63-S01 · 5. Discussion

Missing answers require separate treatment.

**Scope:** Separate sensitivity assumptions. **Evidence:** Kimi/Opus examples; completion bounds and recoding test different assumptions; no joint guarantee asserted.

## P63-S02 · 5. Discussion

Kimi K3's ordering was determined under the 1-5 completion assumption, whereas Opus's Conscientiousness-versus-Extraversion ordering was not.

**Scope:** Separate sensitivity assumptions. **Evidence:** Kimi/Opus examples; completion bounds and recoding test different assumptions; no joint guarantee asserted.

## P63-S03 · 5. Discussion

This check varies missing ratings; the category-spacing check changes the coding of observed ratings.

**Scope:** Separate sensitivity assumptions. **Evidence:** Kimi/Opus examples; completion bounds and recoding test different assumptions; no joint guarantee asserted.

## P63-S04 · 5. Discussion

Passing them separately does not establish that their guarantees hold together.

**Scope:** Separate sensitivity assumptions. **Evidence:** Kimi/Opus examples; completion bounds and recoding test different assumptions; no joint guarantee asserted.

## P64-S01 · 5. Discussion

Human-oriented wording may affect which items receive numbers.

**Scope:** Unmeasured explanation and literature context. **Evidence:** null concentration plus fixed prompt in completed comparison; sources 6/8; instruction pilot not in reported results.

## P64-S02 · 5. Discussion

Literal and conversational-analogy readings of parties or possessions could differ, but this comparison did not vary those instructions.

**Scope:** Unmeasured explanation and literature context. **Evidence:** null concentration plus fixed prompt in completed comparison; sources 6/8; instruction pilot not in reported results.

## P64-S03 · 5. Discussion

Research on prompt changes and broader validation [6, 8] supports treating repeatability as one component of measurement.

**Scope:** Unmeasured explanation and literature context. **Evidence:** null concentration plus fixed prompt in completed comparison; sources 6/8; instruction pilot not in reported results.

## P65-S01 · 5. Discussion

The sample was selected for breadth, not population representativeness.

**Scope:** Design limits and further work. **Evidence:** purposive panel, varying settings/repeats, fixed English item order, retrospective analyses; sources 9/10.

## P65-S02 · 5. Discussion

Unequal settings, small repeat counts, one English item order, and retrospective checks limit generalization.

**Scope:** Design limits and further work. **Evidence:** purposive panel, varying settings/repeats, fixed English item order, retrospective analyses; sources 9/10.

## P65-S03 · 5. Discussion

Training exposure and hidden instructions were not measured.

**Scope:** Design limits and further work. **Evidence:** purposive panel, varying settings/repeats, fixed English item order, retrospective analyses; sources 9/10.

## P65-S04 · 5. Discussion

Further work needs fresh responses, controlled instruction comparisons, and tests relating self-ratings to scenario choices or interviews [9, 10].

**Scope:** Design limits and further work. **Evidence:** purposive panel, varying settings/repeats, fixed English item order, retrospective analyses; sources 9/10.

## P66-S01 · 6. Conclusion

The questionnaire revealed a common pattern across many of the 55 tested configurations.

**Scope:** Plain-language conclusion. **Evidence:** 55-configuration comparison; 20/22 mean ordering, with ordinal and completion sensitivity and exceptions.

## P66-S02 · 6. Conclusion

Most complete profiles had higher Agreeableness, Conscientiousness, and Intellect/Imagination self-ratings than Extraversion.

**Scope:** Plain-language conclusion. **Evidence:** 55-configuration comparison; 20/22 mean ordering, with ordinal and completion sensitivity and exceptions.

## P66-S03 · 6. Conclusion

Several checks supported this pattern, while also identifying exceptions.

**Scope:** Plain-language conclusion. **Evidence:** 55-configuration comparison; 20/22 mean ordering, with ordinal and completion sensitivity and exceptions.

## P67-S01 · 6. Conclusion

Individual model rankings were less dependable.

**Scope:** Plain-language conclusion and scope. **Evidence:** recorded subset reversals and missing-answer limits; actual behavior was not tested.

## P67-S02 · 6. Conclusion

Some large differences stayed consistent, but small differences could reverse when different recorded responses were compared.

**Scope:** Plain-language conclusion and scope. **Evidence:** recorded subset reversals and missing-answer limits; actual behavior was not tested.

## P67-S03 · 6. Conclusion

Missing answers sometimes left the direction of a comparison clear and sometimes made it uncertain.

**Scope:** Plain-language conclusion and scope. **Evidence:** recorded subset reversals and missing-answer limits; actual behavior was not tested.

## P67-S04 · 6. Conclusion

A useful comparison therefore needs the scores, their variation, and the amount of missing information.

**Scope:** Plain-language conclusion and scope. **Evidence:** recorded subset reversals and missing-answer limits; actual behavior was not tested.

## P67-S05 · 6. Conclusion

These results describe questionnaire answers; whether those answers predict behavior requires separate testing.

**Scope:** Plain-language conclusion and scope. **Evidence:** recorded subset reversals and missing-answer limits; actual behavior was not tested.

## P68-S01 · Appendix A. Full model coverage {-}

The figure lists all 55 configurations in the completed comparison, including those with no reportable trait score.

**Scope:** Appendix roster description. **Evidence:** coverage.csv contains every one of the 55 initial main-tested configurations, including eight without eligible traits.

## P69-S01 · Appendix A. Full model coverage {-}

All 55 tested configurations and their answer coverage.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; coverage.csv; all_model_coverage.png; Supplement S4.

## P69-S02 · Appendix A. Full model coverage {-}

Each cell gives complete domain assessments divided by planned attempts.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; coverage.csv; all_model_coverage.png; Supplement S4.

## P69-S03 · Appendix A. Full model coverage {-}

E = Extraversion; A = Agreeableness; C = Conscientiousness; ES = Emotional Stability; I = Intellect/Imagination.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; coverage.csv; all_model_coverage.png; Supplement S4.

## P69-S04 · Appendix A. Full model coverage {-}

Reported averages require five of ten, three of five, or three of three complete assessments.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; coverage.csv; all_model_coverage.png; Supplement S4.

## P69-S05 · Appendix A. Full model coverage {-}

Zero is a coverage count, not a low trait score.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; coverage.csv; all_model_coverage.png; Supplement S4.

## P69-S06 · Appendix A. Full model coverage {-}

Supplementary Table S4 provides the same roster as text.

**Scope:** Figure encoding. **Evidence:** analyze_overall.plots; coverage.csv; all_model_coverage.png; Supplement S4.

## P70-S01 · Data and Disclosure {-}

The accompanying research package provides the responses and analysis code.

**Scope:** Artifact availability and disclosure. **Evidence:** current research package contents, supplement tables, retained data/code, and actual AI-assisted workflow.

## P70-S02 · Data and Disclosure {-}

Its supplement contains all reported scores, the full model roster, exact prompt, requested settings, and sensitivity tables.

**Scope:** Artifact availability and disclosure. **Evidence:** current research package contents, supplement tables, retained data/code, and actual AI-assisted workflow.

## P70-S03 · Data and Disclosure {-}

AI assistance was used for literature review, data collection, analysis, and writing.

**Scope:** Artifact availability and disclosure. **Evidence:** current research package contents, supplement tables, retained data/code, and actual AI-assisted workflow.

