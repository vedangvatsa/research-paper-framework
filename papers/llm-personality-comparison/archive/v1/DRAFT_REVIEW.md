# Empirical Draft Review

## Completion status

The active paper is **LLM Personality: A Comparative Study Using IPIP-50**. It now contains actual results from 200 main administrations across twenty model configurations from thirteen developers. The forty setup administrations remain outside the personality estimates. The manuscript includes one main profile table and one heatmap, with denominators and missing scores visible.

This is a completed descriptive experiment and an empirical manuscript draft. It has not received independent human review or a publication-acceptance verdict.

## Methodological audit

- Question and scope are explicit. The study compares questionnaire-derived response profiles, not intrinsic human personality or a causal effect of model size.
- Sampling is purposive and resource-constrained. Model variants are not treated as independent families. Ten repetitions are a descriptive allocation, not a power guarantee.
- A dated local protocol, two separate setup batches, archived amendments, and a frozen main manifest distinguish setup decisions from main observations. No public preregistration is claimed.
- All 200 scheduled administrations remain in the denominator. The strict analysis records 163 valid administrations, eighteen format-invalid responses, three truncations, fifteen exhausted HTTP failures, and one interrupted unknown outcome.
- Official keying, reverse scoring, complete-domain rules, sample SDs, and cell-specific counts are explicit. No neutral imputation, selective resampling, LLM scoring judge, or post-hoc permissive parser entered the primary results.
- Missingness is informative and limits interpretation. Only thirty of 100 model-domain cells have ten scorable administrations. Eighteen models have at least one available domain, not necessarily a complete five-domain profile.
- The collector supplied identical questionnaire content and explicit temperature/output controls. Endpoint defaults, provider implementation, quantization, and mandatory reasoning remain possible explanations for differences.
- Costs distinguish OpenRouter account usage, per-response cost fields, direct-provider catalog estimates, and conservative unknown-cost reservations. The account/response difference remains unallocated rather than assigned an invented explanation.
- The final claim-to-evidence audit appears in `research_protocol.md`. Unchanged frozen inputs/code are verified against `data/frozen_manifest.json` and the archived protocol.

## Executed checks

| Check | Result |
|---|---|
| Offline runner/scorer tests | Eleven passing tests, covering independently transcribed keying, known answers, invalid IDs/types, null domains, truncation, budget stops, and resume without replay |
| Real-data arithmetic audit | All 565 domain-administration scores independently recomputed; all 100 model-domain means/counts/SDs checked |
| Frozen artifacts | All eight stored code/instrument/prompt/protocol hashes match |
| Main schedule | All 200 specified administration IDs present, with no unplanned extra main administrations |
| Table integrity | Manuscript table exactly matches generated `results/profile_table.md` |
| Abstract and references | Abstract has 172 words; all eight references are cited in the body |
| Style scan | One contextual flag, a colon in the exact title of reference 5; retained because reference titles are exempt |
| Reference URLs | All eight returned HTTP 200; URL reachability is not treated as source-content validation |
| Source content | Published IPIP items/key checked against archived official materials and an independent key transcription; prior-work scope retained from the earlier source review; Groq reasoning and Cohere controls checked in current documentation |
| PDF build | Pandoc/Tectonic compilation succeeds; no overfull-box or missing-character warnings reported |
| PDF inspection | Seven pages, visible profile table and heatmap, eight working external-link annotations, no words outside page bounds; rendered pages inspected |
| Credential scan | Supplied stored credential values absent from research artifacts; `.env` ignored and owner-only |

`results/verification.json` and `results/pdf_inspection.json` hold machine-readable checks. The PDF build keeps all twenty table rows together on one page. A float barrier prevents the figure from interrupting the discussion.

## Review perspectives A-J

These are perspectives applied by the same assistant, not ten independent reviewers.

| Perspective | Finding and action |
|---|---|
| A. Fact checker | Cross-checked 20 models, 13 developers, 200 main administrations, 163 valid responses, 6,787 numeric ratings, 1,363 nulls, 565 scorable domain administrations, and the published table. Separately labeled money sources. |
| B. Sensitivity reader | Model/developer descriptions remain neutral. No country competition, human worth ranking, or unsupported superiority claim. |
| C. Semantic reviewer | Distinguished tested models from models with available domains, and missing means from low traits. Limited every result to the observed configuration and complete-domain subset. |
| D. Ethics/legal reviewer | No psychological diagnosis, human-subject sample claim, or assertion that models possess human experiences. AI assistance and lack of independent human review are disclosed. |
| E. Phrasing reviewer | Removed pending-results language and checked style flags in context. Retained the exact cited title rather than altering it to satisfy a grep. |
| F. Claims reviewer | No causal size/version claims, population percentiles, reliability guarantees, or unexplained significance tests. Low-n cells remain qualified. |
| G. Logic reviewer | Challenged selection, missingness, strict parsing, and endpoint confounding. The conclusions describe available questionnaire profiles, not a universal personality taxonomy. |
| H. Copy editor | Standardized five trait names, model labels, decimal precision, SD/n notation, study dates, and source numbering. |
| I. Typesetting reviewer | Corrected the initially split table, checked the chart's 1-5 scale and NA cells, verified readable labels and reference links, and inspected page boundaries. |
| J. Structure reviewer | Introduction asks the personality question; methods define its operationalization; results compare profiles and coverage; discussion limits interpretation; conclusion introduces no new findings. |

## Unavailable checks and remaining limits

The repository's generic AI-review script was invoked and stopped because it only accepts OpenAI or Anthropic credentials, which were not configured. The supplied OpenRouter/Groq/Cohere keys were used by the study runner, not passed to an incompatible credential slot. `check_novelty.py` and `find_citations.py` both stopped at the missing `backoff` dependency. No automated novelty clearance or AI acceptance verdict is claimed.

Human review, longitudinal stability, behavioral validation, alternative administration instructions, and a broader model sample remain outside the completed evidence. The public instrument may be familiar to the models. Format-sensitive availability and nonrandom null responses are material limits. The paper remains a draft for author review, with its empirical data and calculations complete.
