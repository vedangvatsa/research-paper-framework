# Completion pilot setup amendment, before main observations

No main response has been collected. The initial setup admitted GLM 5.3 Flash, Gemini 3.1 Pro, and MiMo-V2.6-Pro. Step's first-party route returned finish_reason=error and no final content (reported receipt cost zero, not zero generated-token metadata). Gemma's NextBit route returned an empty ratings map. Neither can be scored or filled with inferred answers.

The additional authorization remains $1. Preserve the original admissions and main-manifest draft as history. Before any main call, permit one pinned-provider setup repair for each failed candidate:

- Step 3.7 Flash: Novita fp8, low reasoning, total cap 16,384. Its endpoint does not advertise response_format, so omit that API field while retaining the identical JSON instructions. Apply the same prompt-only JSON configuration to all three main conditions. If this repair truncates, the already declared 32,768 cap may be tried once, subject to budget.
- Gemma 3 12B: DeepInfra bf16, JSON-object mode, cap 2,048. This changes both route and precision from the failed NextBit int4 setup and must be recorded as a new setup configuration; it is not evidence of a prompt effect.

Admission still uses interpretable map completion, permitting null, not trait magnitude or five-domain completeness. No main response is overwritten. Re-freeze the balanced A/B/C schedule only after these repairs, preserving all failed setup records. Require the sum of actual setup expenditure and all successful main-call envelopes to fit the $0.98 additional operating ceiling.

If Step needs 32,768 and the combined main envelopes no longer fit, a single Gemini 3.1 Pro setup at cap 3,072 may be assessed before main, but only if its previous complete setup used fewer than 2,048 output tokens. Its resulting cap must be identical in all three conditions. This is a pre-main resource adjustment, not selection on questionnaire scores. If complete setup or full-budget admission still fails, stop and report it rather than silently reducing repeats or omitting a condition.
