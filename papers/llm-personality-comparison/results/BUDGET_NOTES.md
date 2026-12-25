# Inference accounting, ALL-3

The original comparison used a **$1 cumulative authorization** and **$0.98 operating ceiling**. The user later authorized more spending and supplied a new routing key with **$1**, interpreted as **at most $1 additional inference**. The later key did not erase prior expenditure. No new inference was purchased during the ALL-3 wording/layout revision.

`overall/budget.json` reconstructs the original comparison's approximately **$0.94232365461** baseline. `overall/costs.csv` lists its **603 HTTP attempt records** exactly once. This includes 460 main administration slots, 84 setup administrations, allowed service-failure retries, and fourteen earlier editorial HTTP attempts. It excludes the later pilot. A request/retry is not an extra questionnaire repetition.

| Directory | HTTP records | Conservative valuation, USD |
|---|---:|---:|
| Original | 262 | 0.14613141101 |
| Extension | 233 | 0.08044900030 |
| Modern collection and editorial calls | 85 | 0.61248845250 |
| Frontier follow-up | 13 | 0.08430878080 |
| Step setup cap 4,096 | 1 | 0.00474348000 |
| Step setup cap 8,192 | 1 | 0.00945388000 |
| Final affordable additions | 8 | 0.00474865000 |
| **Total** | **603** | **0.94232365461** |

The later instruction pilot has **51 request records** and a conservative ledger of **$0.285703614425**. The current cumulative ledger is therefore approximately **$1.228027269035**, under the new cumulative authorization of approximately **$1.94232365461**. Its additional operating ceiling is $0.98 and additional authorization is $1. At this release, two of its 45 planned main administrations remain unsent after the routing key stopped authenticating. All sent attempts, provider repairs, the retry, and the unknown-cost network failure are included. Exact current values are in `completion_pilot/progress.json`.

Receipt costs take precedence when present. Direct-provider token valuations use recorded prices and controls, not verified invoices. Requests with unknown cost retain their reservations. Only the two explicit zero-free-quota Google rejections receive the documented zero-generation adjustment. Earlier account reconciliation is preserved as historical evidence; this conservative total retains the larger original reserve baseline. Individual directory cumulative baselines are checked for continuity and are not added again as new expenses.
