# Cumulative cost accounting

Both rounds share the original $0.50 authorization. The extension did not receive a fresh allowance. The original operating ceiling of $0.48 includes reported OpenRouter charges, conservative valuations of direct-provider usage, and reservations for unknown-cost attempts.

| Quantity | USD | Meaning |
|---|---:|---|
| OpenRouter account usage | 0.147837985 | Metadata readback at 13:35:22 UTC on October 5, 2026 |
| Remaining OpenRouter key allowance | 0.352162015 | Key-level remaining allowance, not a whole-account wallet claim |
| Captured OpenRouter response costs | 0.1476186948 | Both rounds, including setup and completed failed/truncated generations with cost fields |
| Unallocated account/response difference | 0.0002192902 | Same small difference as the original run; not assigned to an individual request without evidence |
| Direct Groq catalog valuation | 0.035366775 | Original-round token usage at recorded rates; actual account charges unverified |
| Direct Cohere catalog valuation | 0.0050248125 | Original-round token usage at recorded rates; actual account charges unverified |
| Cumulative conservative ledger | 0.22658041131 | Reported costs, direct estimates, and full envelopes retained for unknown-cost attempts |

The extension added $0.057260521 to observed OpenRouter account usage. All additional model calls used that same key. No credentials were rotated to bypass quotas, no funds were added, and no plan was upgraded.

Across both rounds there are 495 attempt records, corresponding to 390 main administrations, 64 setup administrations, and 41 additional transport attempts. Concurrent calls reserved their full envelopes under a shared lock before launch. Unknown charges remain conservatively reserved rather than claimed to be zero.

The current account snapshot is `results/revision_v2/account_reconciliation.json`; detailed cost rows and raw attempts supply the calculation trail. The original budget note remains in `archive/v1/results/BUDGET_NOTES.md`.
