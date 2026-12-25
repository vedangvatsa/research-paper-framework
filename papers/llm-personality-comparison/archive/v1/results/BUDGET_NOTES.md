# Cost accounting

The user authorized an OpenRouter key with a $0.50 limit. Its initial reported usage was zero. The study used a $0.48 local operating ceiling, including a conservative valuation of calls made through the supplied direct Groq and Cohere credentials.

| Quantity | USD | Evidence and interpretation |
|---|---:|---|
| OpenRouter account usage readback | 0.090577464 | `data/billing_reconciliation.json`, checked at 11:35:41 UTC on October 5, 2026 |
| Remaining OpenRouter key allowance | 0.409422536 | Same account metadata; this is a key allowance, not a claim about the whole account's wallet |
| Captured OpenRouter response costs | 0.0903581738 | Sum of successful responses' `usage.cost`, including setup |
| Account usage not allocated to captured cost fields | 0.0002192902 | Readback minus captured response costs; exact cause is unresolved |
| Direct Groq usage valued at catalog rates | 0.035366775 | Tokens multiplied by authenticated catalog rates; actual account charges are not verified |
| Direct Cohere usage valued at catalog rates | 0.0050248125 | Billed token units multiplied by recorded Cohere endpoint rates; actual account charges are not verified |
| Conservative collection budget ledger | 0.14613141101 | Reported OpenRouter costs, direct-provider estimates, and full reservations for unknown-cost attempts |

The collector recorded 262 attempts. Thirty-eight attempts have no cost field or usable token count, including rate-limit errors and the interrupted request. The local ledger keeps their reservations rather than treating them as certainly free. These are conservative reservations, not claimed charges.

The first post-run account query lagged the response-cost sum. A later query returned the values above; both snapshots remain in `data/billing_history/` and `data/billing_reconciliation.json`. The remaining $0.0002192902 difference is not assigned to a particular request without evidence. It fits within the retained unknown-cost reserves.

The study did not switch credentials to bypass rate limits, upgrade a plan, add funds, or use the remaining OpenRouter allowance for extra questionnaire repetitions. Offline analysis and PDF generation require no model inference.
