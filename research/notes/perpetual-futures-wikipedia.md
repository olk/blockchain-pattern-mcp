---
title: Perpetual futures - Wikipedia
id: perpetual-futures-wikipedia
tags:
- perps
created: '2026-10-24T11:01:06.661979Z'
source: https://web.archive.org/web/2024/https://en.wikipedia.org/wiki/Perpetual_futures
source_domain: web.archive.org
fetched_at: '2026-10-24T11:01:06.660806Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Perpetual futures - Wikipedia
Jump to content
From Wikipedia, the free encyclopedia
Financial agreement
Not to be confused with
Perpetual bond
.
In
finance
, a
perpetual futures contract
, also known as a
perpetual swap,
is an agreement to non-optionally buy or sell an
asset
at an unspecified point in the future. Perpetual futures are cash-settled, and differ from regular
futures
in that they lack a pre-specified delivery date, and can thus be held indefinitely without the need to
roll over
contracts as they approach expiration. Payments are periodically exchanged between holders of the two sides of the contracts, long and short, with the direction and magnitude of the settlement based on the difference between the contract price and that of the
underlying
asset, as well as, if applicable, the difference in
leverage
between the two sides.
Perpetual futures were first proposed by economist
Robert Shiller
in 1992, to enable
derivatives
markets for
illiquid
assets.
[
1
]
However, perpetual futures markets have only developed for
cryptocurrencies
, with specific "inverse perpetual" type being invented by Alexey Bragin in 2011 for ICBIT
[
2
]
exchange first, following their wider adoption in 2016 by other derivatives exchanges like
BitMEX
.
[
3
]
[
4
]
Kraken  Cryptocurrency perpetuals are characterised by the availability of high leverage, sometimes over 100 times the margin, and by the use of auto-deleveraging, which compels high-leverage, profitable traders to forfeit a portion of their profits to cover the losses of the other side during periods of high market
volatility
, as well as insurance funds, pools of assets intended to prevent the need for auto-deleveraging. Prior to spread of stablecoins in cryptomarkets all perpetual futures traded on unlicensed crypto exchanges were inverse (non-linear) futures contract, with asset being US dollar, and the price being quoted in US dollars for 1 Bitcoin. The contract is called non-linear inverse bitcoin futures because of the added non-linearity in the calculation. This makes the contract useful as a financial instrument and enables to do all accounting in Bitcoin at the same time, unlike quanto futures, while also not requiring exchange to have financial license due to accounting not being done in any fiduciary currency.
[
5
]
Perpetuals serve the same function as
contracts for difference
(CFDs), allowing indefinite, leveraged tracking of an underlying asset or flow, but differ in that a single, uniform contract is traded on an exchange for all time-horizons, quantities of leverage, and positions, as opposed to separate contracts for separate quantities of leverage typically traded directly with a broker.
[
3
]
History
[
edit
]
Holding a futures contract indefinitely requires periodically
rolling over
the contract into a new one before the contract's expiry. However, given that futures prices typically differ from
spot
prices, repeatedly rolling over contracts creates significant
basis risk
, leading to inefficiencies when used for hedging or speculation.
[
6
]
In an attempt to remedy these ills, the
Chinese Gold and Silver Exchange
of
Hong Kong
developed an "undated futures" market, wherein one-day futures would be rolled over automatically, with the difference between future and spot prices settled between the
counterparties
.
[
7
]
In 1992, Robert Shiller proposed perpetual futures, alongside a method for generating asset-price indices using
hedonic regression
, accounting for unmeasured qualities by adding dummy variables that represent elements of the index, indicating the unique quality of each element, a form of
repeated measures design
. This was intended to permit the creation of derivatives markets for illiquid, infrequently-priced assets, such as single-family homes, as well as untraded indices and flows of income, such as labour costs or the
consumer price index
.
[
1
]
In 2011, Alexey Bragin developed a solution to simplify leverage trading of cryptocurrencies for unlicensed exchanges. The product provided several improvements specific to crypto sphere: Inverse nature (asset itself used as a margin for trading), funding mechanism (to keep perpetual futures price close to asset price, funding is paid, on regular basis, to incentivize price move closer to asset price
[
8
]
). All these innovations enabled to set lots to convenient size in USD, keep price contango or backwardation under control, and settle all operations in cryptocurrency, which simplified legal side of crypto trading.
[
9
]
The drawback of this solution was non-linear PnL, generating specific convexity (the second derivative of a contract’s value with respect to price), so that long positions will be liquidated faster on price fall, than short positions will be on price rise
[
10
]
Mechanism
[
edit
]
Perpetual futures for the value of a cash flow, dividend or index, as envisioned by Shiller, require the payment of a daily settlement, intended to mirror the value of the flow, from one side of the contract to the other. At any day
t
, the dividend
s
t
+
1
{\displaystyle s_{t+1}}
, paid from shorts to longs, is defined as:
s
t
+
1
=
(
f
t
+
1
−
f
t
)
+
(
d
t
+
1
−
r
t
f
t
)
{\displaystyle s_{t+1}=(f_{t+1}-f_{t})+(d_{t+1}-r_{t}f_{t})}
where
f
t
{\displaystyle f_{t}}
is the price of the perpetual at day
t
,
d
t
{\displaystyle d_{t}}
is the dividend paid to owners of the underlying asset on day
t
, and
r
t
{\displaystyle r_{t}}
is the return on an alternative asset (expected to be a short-term, low-risk rate) between time
t
and
t+1
.
[
1
]
See also
[
edit
]
Futures contract
Contract for difference
References
[
edit
]
^
a
b
c
Shiller, Robert J
, 1993. "
Measuring Asset Values for Cash Settlement in Derivative Markets: Hedonic Repeated Measures Indices and Perpetual Futures
,"
Journal of Finance
,
American Finance Association
, vol. 48(3), pages 911-931, July.
^
"Icbit"
.
Newton Consulting
. Retrieved
2023-04-10
.
^
a
b
Alexander, Carol; Choi, Jaehyuk; Park, Heungju; Sohn, Sungbin (2019-03-15). "BitMEX Bitcoin Derivatives: Price Discovery, Informational Efficiency and Hedging Effectiveness". Rochester, NY.
doi
:
10.2139/ssrn.3353583
.
S2CID
219363159
.
SSRN
3353583
.
`{{cite journal}}`
:
Cite journal requires
`|journal=`
(
help
)
^
Alexander, Carol; Deng, Jun; Zou, Bin (2021-01-04). "Optimal Hedging with Margin Constraints and Default Aversion and its Application to Bitcoin Perpetual Futures".
arXiv
:
2101.01261
[
q-fin.RM
].
^
Bragin, Aleksey (2015-12-30).
"Inverse Futures in Bitcoin Economy"
. Rochester, NY.
`{{cite journal}}`
:
Cite journal requires
`|journal=`
(
help
)
^
Gardner, B. L. (1989).
Rollover hedging and missing long‐term futures markets
.
American Journal of Agricultural Economics
,
71
(2), 311-318.
^
Gehr Jr, Adam K. "
Undated futures markets.
"
The Journal of Futures Markets (1986–1998)
8, no. 1 (1988): 89.
^
Cryptarbitrage (2020-05-13).
"Perpetual Swap Funding"
.
Deribit Insights
. Retrieved
2023-04-10
.
^
"Cryptocurrency Arbitrage Trading: A Comprehensive Guide"
.
cashbitex.com
. Retrieved
2023-11-12
.
^
Hayes, Arthur (2019-05-24).
"Convexity: Rektum? Damn Near Killed 'Em"
.
BitMEX Blog
. Retrieved
2023-04-10
.
v
t
e
Derivatives market
Derivative (finance)
Options
Terms
Delta neutral
Exercise
Expiration
Moneyness
Open interest
Pin risk
Risk-free interest rate
Strike price
Synthetic position
the Greeks
Volatility
Vanillas
American
Bond option
Call
Employee stock option
European
Fixed income
FX
Option styles
Put
Warrants
Exotics
Asian
Barrier
Basket
Binary
Callable bull/bear contract
Chooser
Cliquet
Commodore
Compound
Forward start
Interest rate
Lookback
Mountain range
Rainbow
Spread
Swaption
Strategies
Backspread
Box spread
Butterfly
Calendar spread
Collar
Condor
Covered option
Credit spread
Debit spread
Diagonal spread
Fence
Intermarket spread
Iron butterfly
Iron condor
Jelly roll
Ladder
Naked option
Straddle
Strangle
Protective option
Ratio spread
Risk reversal
Vertical spread
(
Bear
,
Bull
)
Valuation
Bachelier
Binomial
Black
Black–Scholes
(
equation
)
Finite difference
Garman–Kohlhagen
Heston
Lattices
Margrabe
Put–call parity
MC Simulation
Real options
Trinomial
Vanna–Volga
Swaps
Amortising
Asset
Basis
Commodity
Conditional variance
Constant maturity
Correlation
Credit default
Currency
Dividend
Equity
Forex
Forward Rate Agreement
Inflation
Interest rate
Overnight indexed
Total return
Variance
Volatility
Year-on-year inflation-indexed
Zero Coupon
Zero-coupon inflation-indexed
Forwards
Futures
Contango
Commodities future
Currency future
Dividend future
Forward market
Forward price
Forwards pricing
Forward rate
Futures pricing
Interest rate future
Margin
Normal backwardation
Perpetual futures
Single-stock futures
Slippage
Stock market index future
Exotic derivatives
Commodity derivative
Energy derivative
Freight derivative
Inflation derivative
Property derivative
Weather derivative
Other derivatives
Collateralized debt obligation (CDO)
Constant proportion portfolio insurance
Contract for difference
Credit-linked note (CLN)
Credit default option
Credit derivative
Equity-linked note (ELN)
Equity derivative
Foreign exchange derivative
Fund derivative
Fund of funds
Interest rate derivative
Mortgage-backed security
Power reverse dual-currency note (PRDC)
Market issues
Consumer debt
Corporate debt
Government debt
Great Recession
Municipal debt
Tax policy
Business portal
Retrieved from "
https://en.wikipedia.org/w/index.php?title=Perpetual_futures&oldid=1225634761
"
Categories
:
Derivatives (finance)
Futures markets
Cryptocurrencies
Hidden categories:
CS1 errors: missing periodical
Articles with short description
Short description matches Wikidata