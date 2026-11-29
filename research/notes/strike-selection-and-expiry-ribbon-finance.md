---
title: Strike Selection and Expiry | Ribbon Finance
id: strike-selection-and-expiry-ribbon-finance
tags:
- options-vault
created: '2026-10-24T10:51:50.225332Z'
source: https://docs.ribbon.finance/theta-vault/theta-vault/strike-selection-and-expiry
source_domain: docs.ribbon.finance
fetched_at: '2026-10-24T10:51:50.224661Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Strike Selection and Expiry | Ribbon Finance
For the complete documentation index, see
llms.txt
. This page is also available as
Markdown
.
Strikes are selected by an
algorithm
at the last minute before the corresponding option auction. The pricing parameter is fixed and is 10
delta
, so there is no direct relationship between the spot price of collateral and the strike; the key element is volatility.
The strike calculation algorithm is based on the
Black&Scholes model
, with appropriate adjustments.
Historical volatility
is derived from Uniswap while
implied volatility
is determined by a proprietary closed source algorithm; it uses the 10 delta IV from Deribit for ETH/BTC while for alts there's a custom algorithm to set it. The whole model, although developed for onchain use, is executed offchain both because it is gas intensive and because it is of impractical use due to potential rounding errors and the auctions timeframe.
To further reduce the risk of the options getting exercised, Theta vaults sell
weekly
call options, meaning we can adjust our expectation of ETH’s price on a weekly basis. This also has the positive side effect of letting us compound our premiums more frequently.
Previous
Introduction to Theta Vaults
Next
Options Architecture
Last updated
4 years ago
Was this helpful?
Was this helpful?