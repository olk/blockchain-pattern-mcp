---
title: Liquidations and ADL | GMX Docs
id: liquidations-and-adl-gmx-docs
tags:
- liquidation
created: '2026-10-24T10:34:26.809711Z'
source: https://docs.gmx.io/docs/trading/liquidations/
source_domain: docs.gmx.io
fetched_at: '2026-10-24T10:34:26.808891Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Liquidations and ADL | GMX Docs
Skip to main content
On this page
This page covers liquidation mechanics, Auto-Deleveraging (ADL), and trading risks.
Liquidations
​
A position is liquidated when its remaining collateral, after accounting for unrealized losses, accrued fees, and capped negative price impact, falls below the market's minimum collateral threshold. This threshold ranges from 0.25% to 1% of position size, depending on market configuration. The protocol uses the minimum index price (
`minPrice`
) to calculate PnL for long positions and the maximum index price (
`maxPrice`
) for short positions. Collateral value always uses the minimum collateral token price (
`collateralTokenPrice.min`
), regardless of position side.
warning
Your liquidation price is not static. Borrow fees and funding fees accumulate over time, moving it closer. You can deposit additional collateral using the "Edit" button to improve your liquidation price.
A collateral deposit must cover accrued fees before it improves the position. During execution, pending borrow fees, funding fees, and other applicable position fees are deducted from the added collateral. If those fees are larger than the amount you deposit, or if the position would still be liquidatable after the deposit, order simulation can fail with
`InsufficientCollateralAmount`
. Increase the deposit amount enough to cover accrued fees and leave the position above its minimum collateral requirement.
note
When a position is liquidated, any remaining collateral after deducting losses and fees is returned to your wallet.
note
For commodity TradFi markets, off-hours can tighten liquidation-related risk. GOLD/USD, SILVER/USD, WTIOIL/USD, and BRENTOIL/USD use a 0.5%
`minCollateralFactorForLiquidation`
during on-hours and 0.8% during off-hours, changing the liquidation-threshold equivalent from 200x to 125x. NATGAS/USD uses a 1% liquidation factor in both sessions, while its other off-hours risk limits still tighten. When off-hours begin, a position's liquidation price can move closer even if the market price has not moved. Positions with high leverage are at increased risk of liquidation when off-hours begin. See
TradFi markets
for the full trading hours schedule and per-market parameters.
Minimum collateral floor
​
In addition to the percentage-based threshold, the protocol enforces an absolute minimum collateral amount (
`MIN_COLLATERAL_USD`
). The effective liquidation threshold is whichever value is greater: the market's percentage of position size or this absolute floor.
For larger positions, the percentage-based threshold exceeds the floor and the floor has no effect. For small positions, the floor can dominate — reserving most of the collateral as the required minimum and leaving very little buffer before liquidation triggers.
For example, with a $1.00 floor and a 0.5% minimum collateral factor, two 1x short positions behave very differently:
Position size
Collateral (1x)
Factor threshold
Effective threshold
Usable buffer
Liquidation distance
$1,000
$1,000
$5.00
$5.00 (factor)
$995
~100% from entry
$1.15
$1.15
~$0.006
$1.00 (floor)
$0.15
~12% from entry
The $1.15 position must maintain at least $1.00 in remaining collateral, leaving only $0.15 as buffer against price movement and accumulated fees. This is why small positions can have liquidation prices much closer to entry than their leverage alone would suggest.
Liquidation fees
​
The liquidation fee is a percentage of the position's notional size (not the collateral). The applicable rate depends on the market type:
Market type
Liquidation fee
Standard (non-synthetic)
0.20% of position size
Single-token (BTC/BTC, ETH/ETH)
0.30% of position size
Synthetic (SOL, ARB, LINK, and similar)
0.30% of position size
High-volatility (newly listed markets)
0.45% of position size
The liquidation fee is not factored into the protocol's liquidatability check — it is deducted only when the position is actually closed.
Price impact in liquidations
​
Negative price impact is included in the liquidation check, capped by the
`MAX_POSITION_IMPACT_FACTOR_FOR_LIQUIDATIONS`
parameter. Positive price impact is zeroed out for the purpose of the liquidation check. The same capped negative price impact is used in the frontend's liquidation price calculation.
Related orders and liquidations
​
When a position becomes liquidatable, keepers attempt to execute associated Stop-Loss orders and then associated Limit Increase orders before proceeding with liquidation. A
conditional margin deposit
is a zero-size
`LimitIncrease`
, so eligible margin deposits are included in the second group. If a related order successfully closes the position or makes it no longer liquidatable, the liquidation is skipped. When multiple Stop-Loss orders exist, they are processed in descending order by size — the largest is attempted first.
Attempted related-order execution is best-effort execution, not a guarantee that the order will save the position. A related order only prevents liquidation if it successfully executes and the resulting position is no longer liquidatable; if execution fails or the position is still undercollateralized afterward, liquidation can still proceed.
Related-order execution before liquidation can fail when:
The trigger price condition is not satisfied at the current oracle prices
Valid signed prices are unavailable for the order's tokens
The order fails on-chain validation (for example, insufficient liquidity or max leverage exceeded)
For a conditional margin deposit, accrued fees consume too much of the deposit or the resulting position is still liquidatable
Keeper execution is delayed, times out, or does not confirm before the liquidation flow continues
The execution transaction reverts
If all associated Stop-Loss and Limit Increase orders fail to make the position non-liquidatable, the keeper proceeds with liquidation. Afterward, only orders registered in the position's on-chain auto-cancel list are cleared. This currently covers auto-cancel TP/SL orders (
`LimitDecrease`
and
`StopLossDecrease`
), but not conditional margin deposits (
`LimitIncrease`
). A 100% Market close from the interface cancels the position's pending margin deposits in the same transaction, but a liquidation, a triggered TP/SL order, or a TWAP close doesn't. After any of those, manually cancel any remaining margin-deposit order to release its reserved collateral. Otherwise, it may later be evaluated against a position opened with the same market, collateral token, and direction.
warning
Only Stop-Loss (
`StopLossDecrease`
) and Limit Increase (
`LimitIncrease`
) orders are attempted before liquidation. Take-Profit orders (
`LimitDecrease`
) and other order types are not. Setting a Stop-Loss above your liquidation price or a Limit Increase that adds margin reduces your risk but does not guarantee you avoid liquidation — rapid price movements can cause both the order trigger and the liquidation threshold to be breached in the same oracle update.
A larger gap between a conditional margin deposit's trigger and the liquidation price provides more execution room, but there is no fixed safe percentage or published reliability rate. Conditional margin deposits share the oracle, keeper, and transaction-timing risks of other trigger orders and must also leave the resulting position above its liquidation requirement.
Unlike resting limit orders on a centralized exchange, GMX orders don't fill passively as price moves through them. They're executed by keepers against oracle prices. While the liquidation keeper does attempt eligible related orders before submitting a liquidation transaction, a separate order-execution keeper runs concurrently — so there's no on-chain guarantee that your related order executes before a liquidation check reaches your position.
Auto-Deleveraging (ADL)
​
Auto-Deleveraging (ADL) protects pool solvency by automatically reducing profitable positions when the ratio of pending PnL to pool value exceeds the market's configured
`MAX_PNL_FACTOR_FOR_ADL`
threshold. When this threshold is exceeded, profitable positions may be partially or fully closed to bring the ratio back within bounds.
For the ADL threshold check, the protocol uses raw primary oracle prices before provider-side spread reduction. It calculates PnL separately for positions using the market's long token as collateral and positions using its short token as collateral, for the long or short side being checked. Only positive PnL from each collateral bucket is added to the liability: a loss in one bucket doesn't offset profit in the other. The resulting gross positive PnL is used in the PnL-to-pool ratio.
ADL is most likely to occur in
synthetic markets
, where the index token differs from the pool's long collateral token. In these markets, the index token's price can rise faster than the collateral token's price, causing pending profits to outpace the pool's capacity to pay them. For background on how market types affect pool solvency, see
Market types
.
warning
If ADL is triggered on your position, it's partially or fully closed without your action.
Trading risks
​
GMX mitigates risks through testing, audits, and bug bounties, but trading on any smart contract protocol carries inherent risks.
warning
Use caution when interacting with any smart contract or blockchain application. The list below is non-exhaustive.
Smart contract risks:
Vulnerabilities in the protocol code could lead to loss of funds, despite audits and bug bounties.
Liquidations:
Positions can be liquidated if collateral falls below the required threshold, resulting in a loss of most or all of the position's collateral.
ADL:
In synthetic markets, profitable positions may be automatically deleveraged if pending PnL exceeds the market's configured threshold. See
Auto-Deleveraging (ADL)
for details.
Stablecoin pricing:
If a stablecoin depegs from 1 USD, the price used to settle your position may differ from the peg value. There may be a spread from the Chainlink price to 1 USD, and if
Chainlink Data Stream
prices are used, the spread comes from the bid/ask in the data stream report and may not be anchored to 1 USD.
Additionally, collateral and profits may be backed by bridged or pegged tokens that may not be guaranteed to maintain their peg.
Liquidations
Minimum collateral floor
Liquidation fees
Price impact in liquidations
Related orders and liquidations
Auto-Deleveraging (ADL)
Trading risks