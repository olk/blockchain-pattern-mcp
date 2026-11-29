---
title: Oracle Prices – dYdX Documentation
id: oracle-prices-dydx-documentation
tags:
- perps
created: '2026-10-24T10:59:19.865031Z'
source: https://docs.dydx.xyz/concepts/trading/oracle
source_domain: docs.dydx.xyz
fetched_at: '2026-10-24T10:59:19.864432Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Oracle Prices – dYdX Documentation
Skip to content
Search...
Menu
Chevron Down
Menu
Oracle Prices
On this page
Chevron Right
Oracle prices are aggregated prices that provide up-to-date price data for different assets. The oracle price for each trading pair is used for the following:
Ensuring that each account is well-collateralized after each trade
Determining when an account should be liquidated
Triggering "triggerable" order types such as Stop-Limit and Take-Profit orders
How are oracle prices determined on dYdX Chain?
Oracle prices are determined by the current validator set of the network.
each validator runs a sidecar that pulls prices from oracle providers and external exchanges, such as Binance, Bitfinex, Bitstamp, Bybit, Coinbase, crypto.com, GateIO, ...  the entire list is shown
here
each validator submits their view of oracle prices through vote extensions (some caveats here where there's a max number of markets that can be updated per block, minimum threshold on price changes, etc.)
proposer proposes prices by aggregating these vote extensions
network accepts a block
oracle prices update