---
title: 'Curve DAO: Liquidity Gauges and Minting CRV | Curve Knowledge Hub'
id: curve-dao-liquidity-gauges-and-minting-crv-curve-knowledge-hub
tags:
- ve-tokenomics
created: '2026-10-24T11:40:26.894852Z'
source: https://docs.curve.finance/developer/gauges/overview
source_domain: docs.curve.finance
fetched_at: '2026-10-24T11:40:26.893774Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

Curve DAO: Liquidity Gauges and Minting CRV | Curve Knowledge Hub
Skip to main content
On this page
Curve is built in a way to incentivise liquidity providers with CRV, the protocols governance token. The protocol works in a way that it directs the inflation of the CRV token to the liquidity providers based on the votes of the veCRV holders. This is done through a system of gauges, the
`GaugeController`
contract, and the
`Minter`
contract.
Users who have veCRV, Curve's voting-escrowed token, can vote on DAO-approved gauges to receive CRV emissions.
Smart Contracts
​
Allocation, distribution and minting of CRV are managed via several related DAO contracts:
`GaugeController.vy`
Central controller that maintains a list of gauges, weights and type weights, and coordinates the rate of CRV production for each liquidity gauge.
→
GaugeController.vy
`Minter.vy`
CRV minting contract, generates new CRV according to liquidity gauges.
→
Minter.vy
`LiquidityGauge.vy`
Measures liquidity provided by users over time, in order to distribute CRV and other rewards.
→
LiquidityGauge.vy
`Crosschain Gauges`
Liquidity gauges on EVM sidechains use a system of Root and Child Liquidity Gauges which allows gauges on sidechains to receive CRV emissions.
→
Getting started
Implementation Details
​
CRV Inflation
​
CRV follows a piecewise linear inflation schedule. The inflation is reduced by around 15.9% each year. Each time the inflation reduces, a new mining epoch starts.
The initial supply of CRV is 1.273 billion tokens, which is 42% of the eventual t ->
∞
\infty
∞
supply of
≈
\approx
≈
3.03 billion tokens. All of these initial tokens are gradually vested (with every block). The initial inflation rate which supports the above inflation schedule is
r
=
22.0
r = 22.0
r
=
22.0
% (279.6 millions per year).
All of the inflation is distributed to Curve liquidity providers, according to measurements taken by the gauges. During the first year, the approximate inflow into circulating supply is 2 million CRV per day. The initial circulating supply is 0.
Liquidity Gauges
​
Inflation is directed to users who provide liquidity within the protocol. This usage is measured via “Liquidity Gauge” contracts. Each pool has an individual liquidity gauge. The Gauge Controller maintains a list of gauges and their types, with the weights of each gauge and type.
To measure liquidity over time, the user deposits their LP tokens into the liquidity gauge. Coin rates which the gauge is getting depends on current inflation rate, gauge weight, and gauge type weights. Each user receives a share of newly minted CRV proportional to the amount of LP tokens locked. Additionally, rewards may be boosted by up to factor of 2.5 if the user vote-locks tokens for Curve governance in the Voting Escrow contract.
Suppose we have the inflation rate
r
r
r
changing with every epoch (1 year), gauge weight
w
g
w_{g}
w
g
​
and gauge type weight
w
t
w_{t}
w
t
​
. Then, all the gauge handles the stream of inflation with the rate
r
′
=
w
g
w
t
r
r' = w_{g}w_{t}r
r
′
=
w
g
​
w
t
​
r
which it can update every time
w
g
w_{g}
w
g
​
,
w
t
w_{t}
w
t
​
or mining epoch changes.
To calculate a user’s share of
r
′
r'
r
′
, we must calculate the integral:
I
u
=
∫
r
′
(
t
)
b
u
(
t
)
S
(
t
)
d
t
,
I_{u} = \int \frac{r'(t)b_{u}(t)}{S(t)}dt,
I
u
​
=
∫
S
(
t
)
r
′
(
t
)
b
u
​
(
t
)
​
d
t
,
where
b
u
(
t
)
b_{u}(t)
b
u
​
(
t
)
is the balance supplied by the user (measured in LP tokens) and
S
(
t
)
S(t)
S
(
t
)
is total liquidity supplied by users, depending on the time
t
t
t
; the value
I
u
I_{u}
I
u
​
gives the amount of tokens which the user has to have minted to them. The user’s balance
b
u
b_{u}
b
u
​
changes every time the user
u
u
u
makes a deposit or withdrawal, and
S
S
S
changes every time
any
user makes a deposit or withdrawal so
S
S
S
can change many times in between two events for the user
u
′
′
u''
u
′′
. In the liquidity gauge contract, the vaule of
I
u
I_{u}
I
u
​
is recorded per-user in the public
`integrate_fraction`
mapping.
To avoid requiring that all users to checkpoint periodically, we keep recording values of the following integral (named
`integrate_inv_supply`
in the contract):
I
i
s
(
t
)
=
∫
0
t
r
′
(
t
)
S
(
t
)
d
t
I_{is}(t) = \int_0^t \frac{r'(t)}{S(t)}dt
I
i
s
​
(
t
)
=
∫
0
t
​
S
(
t
)
r
′
(
t
)
​
d
t
The value of
I
i
s
I_{is}
I
i
s
​
is recorded at any point any user deposits or withdraws, as well as every time the rate
r
r
r
changes (either due to weight change or change of mining epoch).
When a user deposits or withdraws, the change in
I
u
I_{u}
I
u
​
can be calculated as the current (before user’s action) value of
I
i
s
I_{is}
I
i
s
​
multiplied by the pre-action user’s balance, and sumed up across the user’s balances:
I
u
(
t
k
)
=
∑
k
b
u
(
t
k
)
[
I
i
s
(
t
k
)
−
I
i
s
(
t
k
−
1
)
]
I_{u}(t_{k}) = \sum_{k} b_{u}(t_{k})[I_{is}(t_{k})-I_{is}(t_{k-1})]
I
u
​
(
t
k
​
)
=
∑
k
​
b
u
​
(
t
k
​
)
[
I
i
s
​
(
t
k
​
)
−
I
i
s
​
(
t
k
−
1
​
)]
. The per-user integral is possible to repalce with this sum because
b
u
(
t
)
b_{u}(t)
b
u
​
(
t
)
changed for all times between
t
k
−
1
t_{k-1}
t
k
−
1
​
and
t
k
t_{k}
t
k
​
.
Boosting
​
In order to incentivize users to participate in governance, and additionally create stickiness for liquidity, we implement the following mechanism. A user’s balance, counted in the liquidity gauge, gets boosted by users locking CRV tokens in Voting Escrow contract, depending on their vote weight
w
i
:
b
u
∗
=
min
⁡
(
0.4
b
u
+
0.6
S
w
i
W
,
b
u
)
w_{i}:b_{u}^* = \min(0.4b_{u}+0.6S\frac{w_{i}}{W}, b_{u})
w
i
​
:
b
u
∗
​
=
min
(
0.4
b
u
​
+
0.6
S
W
w
i
​
​
,
b
u
​
)
.
The value of
w
i
w_{i}
w
i
​
is taken at the time the user performs any action (deposit, withdrawal, withdrawal of minted CRV tokens) and is applied until the next action this user performs.
If no users vote-lock any CRV (or simply don’t have any), the inflation will simply be distributed proportionally to the liquidity
b
u
b_{u}
b
u
​
each one of them provided. However, if a user stakes enough CRV, they are able to boost their stream of CRV by up to factor of 2.5 (reducing it slightly for all users who are not doing that).
Implementation details are such that a user gets the boost at the time of the last action or checkpoint. Since the voting power decreases with time, it is favorable for users to apply a boost and do no further actions until they vote-lock more tokens. However, once the vote-lock expires, everyone can “kick” the user by creating a checkpoint for that user and, essentially, resetting the user to no boost if they have no voting power at that point already.
Finally, the gauge is supposed to not miss a full year of inflation (e.g. if there were no interactions with the guage for the full year). If that ever happens, the abandoned gauge gets less CRV.
Gauge Weight Voting
​
Users can allocate their veCRV towards one or more liquidity gauges. Gauges receive a fraction of newly minted CRV tokens proportional to how much veCRV the gauge is allocated. Each user with a veCRV balance can change their preference at any time.
When a user applies a new weight vote, it gets applied at the start of the next epoch week. The weight vote for any one gauge cannot be changed more often than once in 10 days. Adding more CRV to your lock or extending the locktime increases your veCRV balance. This increase is not automatically accounted for in your current gauge weight votes. If you want to allocate all of your newly acquired voting power, make sure to re-vote.
warning
Resetting your gauge weight before re-voting means you'll need to wait 10 days to vote for the gauges whose weight you've reset. So, please ensure you simply re-vote; there is no need to reset your gauge weight votes before voting again.
GaugeController
​
The Gauge Controller maintains a list of gauges and their types, with the weights of each gauge and type. In order to implement weight voting,
`GaugeController`
has to include parameters handling linear character of voting power each user has.
`GaugeController`
records points (bias + slope) per gauge in
`vote_points`
, and
scheduled
changes in biases and slopes for those points in
`vote_bias_changes`
and
`vote_slope_changes`
. New changes are applied at the start of each epoch week.
Per-user, per-gauge slopes are stored in
`vote_user_slopes`
, along with the power the user has used and the time their vote-lock ends.
The totals for slopes and biases for vote weight per gauge, and sums of those per type, are scheduled / recorded for the next week, as well as the points when voting power gets to 0 at lock expiration for some of users.
When a user changes their gauge weight vote, the change is scheduled for the next epoch week, not immediately. This reduces the number of reads from storage which must to be performed by each user: it is proportional to the number of weeks since the last change rather than the number of interactions from other users.
Smart Contracts
Implementation Details
CRV Inflation
Liquidity Gauges
Boosting
Gauge Weight Voting
GaugeController