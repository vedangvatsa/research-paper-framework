# Cumulative cost accounting

The user authorized **$1 total across historical and modern collection plus AI review**, using the separately supplied direct OpenAI and Google credentials. The global operating ceiling is $0.98. The original OpenRouter key has a separate $0.50 limit. The earlier unapproved $2 proposal is superseded.

| Component | USD | Meaning |
|---|---:|---|
| Historical conservative baseline | 0.22658041131 | Original two cohorts, including unresolved reservations |
| Historical account-reconciled baseline | 0.1882295725 | Confirmed historical key usage plus historical direct-provider valuations |
| Released historical uncertainty reserve | 0.03835083881 | Resolved by account usage equality, not assumed free |
| Modern OpenRouter receipts | 0.299043390 | Captured costs for all 36 new requests |
| Modern direct OpenAI valuation | 0.070705875 | 21 requests, including three review calls and one truncated review |
| Modern direct Google token valuation | 0.0186335625 | Successful request token usage at recorded rates |
| Modern Google unknown-cost reserves | 0.208766250 | Full retained envelopes for uncertain service failures, including the failed critique |
| Modern total valuation/reservations | 0.5971490775 | All 75 modern-phase request records |
| **Cumulative conservative ledger** | **0.82372948881** | Unreconciled historical baseline plus all modern valuations/reservations |
| **Cumulative reconciled valuation** | **0.78537865** | Account-reconciled historical baseline plus the same modern amounts |

The recorded OpenRouter usage is $0.446881375, leaving $0.053118625 on that key. It equals historical account usage $0.147837985 plus all modern receipts $0.299043390. The historical account-versus-receipt difference of $0.0002192902 remains unattributed; using confirmed historical account usage includes it rather than inventing a request-level explanation.

Modern accounting covers 58 main HTTP attempts for 55 planned outcomes, thirteen setup HTTP attempts for twelve candidates, and four review calls. The two completed critiques, the truncated critique, and the failed Gemini critique all remain in the ledger. The two explicit zero-free-quota Gemini Pro rejections have a separately recorded zero-generated-token valuation. Other uncertain failures retain their complete reservations.

Direct-provider amounts use recorded rates and conservative input/tier allowances. They are **not verified invoices**. Reported receipt values and alternative catalog estimates are not added together. `results/modern/costs.csv` covers modern-phase requests only; this note and `results/modern/budget_verification.json` provide cumulative accounting. Monetary strings in the machine-readable decimal audit retain insignificant precision inherited from stored floating-point rate literals; the values above are rounded to the shown precision.

Evidence is in `data/modern/key_budget_reconciliation.json`, `data/modern/budget_adjustments.json`, raw attempt records, and `results/modern/budget_verification.json`. Historical costs and notes remain archived. No further paid calls are needed for the completed paper.
