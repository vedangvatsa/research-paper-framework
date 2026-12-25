# Complete-profile revision review

## What changed

The main table and figure now contain eighteen full five-domain summaries from ten developers, with **zero missing cells**. Each of the ninety cells has at least five complete domain observations, a mean, and a sample SD. Genuine missing answers were not converted into numbers.

Coverage expanded from twenty main-tested models to thirty-nine across fifteen developers. Forty candidates were screened; one extension candidate failed its final setup access check. Across both rounds, 390 main administrations yielded 351 valid rating maps after deterministic format recovery. Fifty-five recovered maps preserve explicitly supplied answers; all 296 originally strict-valid maps retain exactly the same values.

This is a disclosed post-results revision. The old draft, table, and verification remain in `archive/v1/`. Both frozen collection records remain unchanged. The current panel conditions on response coverage and does not represent the profiles of the 22 excluded candidates.

## Executed checks

| Check | Evidence |
|---|---|
| Software tests | Thirty-two tests pass across collection/scoring, format recovery, concurrent budgets, and the independent audit, including deliberate data-corruption fixtures |
| Recovery boundaries | Fixtures reject duplicate IDs, multiple answer alternatives, missing IDs, booleans, fractional/out-of-range values, and truncated output; no response text is executed |
| Value preservation | All 296 strict-valid maps compare equal item by item under revised parsing |
| Independent scoring | All 1,274 complete domain-administration scores recomputed using an independent raw-answer reader, a separately transcribed key, and exact rational arithmetic; all fifty items and polarities also match a fresh official-source extraction |
| Model summaries | All 195 model-domain cells checked; all ninety displayed cells have valid mean/SD and n at least five |
| Inclusion decisions | Eighteen retained models exactly satisfy the same coverage rule; the full forty-candidate roster and exclusion list are exported |
| Cohort integrity | Both manifests and frozen code/protocol/instrument hashes verified; exactly 200 plus 190 scheduled main records |
| Current table | Manuscript table exactly matches the generated table; no missing-value labels or empty numeric cells |
| Original reproducibility | Archived first-round audit still reproduces its 565 domain scores and 100 profile cells |
| Manuscript consistency | Abstract remains below 250 words; every reference is cited; screened candidates, attempted administrations, returned answers, and retained profiles are distinguished |
| Style scan | One contextual flag, a colon in the exact title of reference 5; retained as required for an accurate citation |
| Sources | All eight URLs returned HTTP 200 during the correctness audit. Official item wording/keying and both cited research articles were rechecked for content, bibliographic details, and limits of inference |
| Build | Pandoc/Tectonic compilation succeeds without reported overfull-box or missing-character warnings |
| PDF and figure | Five-page PDF after editorial streamlining; complete eighteen-row table on one page; finite 1-5 heatmap values and visible counts; five external-link annotations and no words outside page bounds |
| Budget | OpenRouter account usage $0.147837985, remaining key allowance $0.352162015; cumulative conservative ledger $0.22658041131 |
| Credentials | Secrets remain in ignored owner-only `.env`; artifact scans find no stored credential values in research outputs |

Machine-readable checks are in `results/revision_v2/verification.json` and `results/pdf_inspection.json`. Reproduction commands appear in the README.

The additional independent audit is documented in `CORRECTNESS_AUDIT.md` and `results/final_audit/report.json`. It found no changes needed to the displayed means, SDs, counts, eligibility decisions, or recorded cost totals. It closed a verification gap by checking printed comparison values directly against raw answers rather than relying on another generated table. The current offline analysis also requires agreement with the independent reader, guarding against a conflicting nested answer object. No such object affected this dataset, and the original frozen collection code remains unchanged.

## Editorial streamlining

The latest edit removes exact collection timestamps, billing and key-allowance figures, HTTP worker and retry mechanics, endpoint-routing internals, troubleshooting history, file/archive paths, and project-progress status from the manuscript. It condenses repeated framing and limitations. The main paper focuses on model selection, questionnaire administration, scoring, the coverage rule, results, and interpretation. The exploratory nature of the post-results revisions remains explicit. Technical provenance is documented in the research materials.

The access-platform names and their three documentation citations have also been removed from the manuscript. Its five remaining references cover the questionnaire, scoring, and prior personality research.

## Methodological and A-J review

These perspectives were applied by the same assistant, not independent human reviewers.

| Perspective | Finding and resolution |
|---|---|
| A. Facts | Recomputed every displayed mean, sample SD, and count. Verified 40 screened, 39 main-tested, 18 included, 390 main administrations, 55 recoveries, and 90 complete cells. |
| B. Framing | Used neutral model labels. Excluded models are not described as less capable or as lacking personality. |
| C. Meaning | Distinguished a complete model-level summary from ten fully complete questionnaires. Domain means can use different subsets of repetitions. |
| D. Ethics/legal | No diagnosis, human-participant claim, or invented score. AI assistance and missing independent human review are disclosed. |
| E. Language | Kept the subject on personality-profile comparison, with plain explanations of recovery and exclusions. Reviewed automated flags in context. |
| F. Claims | Kept observed score ranges descriptive. No causal model-size claims, human percentiles, universal ranking, or psychometric validation claim. |
| G. Logic | Response-based inclusion can bias the panel. Disclosed the post-results rule, retained every candidate in the roster, and reported alternate coverage thresholds rather than hiding them. |
| H. Copy editing | Synchronized the manuscript, current CSV aliases, figure, roster, budget note, and protocol. Preserved official domain names and original-scale scoring. |
| I. Typesetting | Kept the numeric table together, checked chart labels/counts, retained a common color scale, and prevented the figure from splitting the discussion. |
| J. Structure | Introduction asks the personality question; methods define the selected comparison; results present profiles and sensitivity; discussion states which models the claims concern. |

## Remaining limits and unavailable tooling

The coverage threshold is a practical rule, not a reliability guarantee. Thresholds of two, five, eight, and ten retain 26, 18, 13, and 11 models. Strict parsing alone retains sixteen at the main threshold. Model differences can reflect provider implementation, quantization, decoding defaults, required reasoning, or collection cohort. Public-instrument familiarity and learned self-presentation remain rival explanations. Human validity and long-term behavioral stability are unestablished.

The repository's generic AI-review script requires OpenAI or Anthropic credentials rather than the supplied provider keys. The novelty and citation scripts lack `backoff`. Those previously recorded tool blocks remain; no automated acceptance or novelty clearance is claimed. The descriptive experiment and technical checks are complete, and the manuscript remains an empirical draft for independent author/human review.
