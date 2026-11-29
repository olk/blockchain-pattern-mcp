---
title: Gauntlet extending support for Interest Rate Curves - Governance - Aave
id: gauntlet-extending-support-for-interest-rate-curves-governance-aave
tags:
- interest-rate
created: '2026-10-24T10:25:00.092089Z'
source: https://governance.aave.com/t/gauntlet-extending-support-for-interest-rate-curves/10391
source_domain: governance.aave.com
fetched_at: '2026-10-24T10:25:00.091224Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Gauntlet extending support for Interest Rate Curves - Governance - Aave
Gauntlet extending support for Interest Rate Curves
Governance
Pauljlei
October 25, 2022, 10:53pm
1
Gauntlet is preparing to support interest rate parameters. We wanted to kickstart the community discussion on interest rate curve mechanics. At a high level, we will recommend changes to Aave’s interest rate parameters with the goal of maximizing revenue and reserves without adding to protocol risk. To describe how we think about the effects of adjusting interest rate parameters, we can start with a generic model for borrower interest rates:
Since the aim of an interest rate model is to balance the market of borrowers and suppliers, the interest rate in this example is a function of utilization, defined as the ratio of borrows to available supply. For most protocols, the function is chosen to target a relatively stable level of utilization, while limiting risk near the liquidation threshold. The
Aave interest rate algorithm
uses a two-part linear function with four adjustable parameters, as shown below:
In the first range, when utilization is low, rates increase linearly with utilization at slope R
slope1
. Once utilization exceeds a certain level, rates are increased more sharply for further borrowers with a higher slope R
slope2
. To both maintain adequate reserves and incentivize suppliers, the interest earned by the protocol is split between reserves and supplier interest. This introduces an fifth parameter, the reserve factor, into the optimization problem for interest rates:
As described, this mechanism is effective at maintaining utilization, incentivizing suppliers and building reserves, provided appropriate parameters are determined. However, since the balance between borrowers and suppliers is complex and subject to various feedback loops, the effects of changing interest rate parameters may be counterintuitive.
The mechanism through which changes in interest rates are transmitted to the market is
user elasticity
, defined as the change to a user’s supply or borrow position in response to an interest rate adjustment. In practice, elasticity may be different for borrowers and suppliers, thus affecting utilization and having feedback effects on prevailing interest rates. Furthermore, elasticity may be non-linear, which combined with the inherent nonlinearity of the interest rate curve at certain levels of utilization could greatly magnify the effects of small changes. Finally, changes in interest rates may also affect the profitability of users with complex or recursive positions, which could result in abrupt inflows or outflows from the protocol.
Since balancing these risks and benefits is a challenging task, there have been various proposed ways to move interest rates automatically based on market data. Though work in this area is promising, it is essential to note that new mechanics can also introduce risks. In a
recent paper
, we explored how strategic users could manipulate a PID controlled interest rate curve to earn a disproportionate share of protocol interest. By driving up interest rates with aggressive borrowing, a user could profit from the higher rates via a type of price manipulation attack called yield scraping.
In a follow-up paper, we will present a more general analysis of automated interest rate controllers, and the possible approaches protocols could take. While most of these concepts are still theoretical, there may be interest rate mechanisms that would make protocols more capital-efficient and resilient in volatile environments. Our initial recommendations will focus on optimizing parameters within Aave’s existing framework. As interest rate mechanics develop, we aim to support Aave in developing new strategies and addressing some open questions regarding future direction, such as:
What are the long-term roles of stable vs. variable interest rates in Aave markets?
What is the appropriate strategic balance of interest sent to reserves between risk backstops and protocol cash flow?
We welcome the community’s thoughts on these points and look forward to a productive discussion. We aim to provide our first set of recommendations by November 21st, which early modeling suggests will target stablecoin markets.
10 Likes
[ARC] Gauntlet <> Aave Renewal
Governance Weekly Recap
Discussion: Adjust Stablecoin Rate Parameters on Aave v2 Ethereum
Discussion: Adjust Stablecoin Rate Parameters on Aave v2 Ethereum
Kene_Anode
October 26, 2022,  3:05pm
2
This is outstanding work from the Gauntlet team, data informed decision-making in relation to financial parameters such as interest rates is an excellent approach to ensuring that the borrower and supplier market is adequately balanced while the risk is managed effectively.
This is an excellent methodology for determining interest rate parameters for various Aave assets, I hope this proposal receives the support it deserves when it moves to a governance vote.
3 Likes
Related topics
Topic
Replies
Views
Activity
[Risk Stewards] August 2026 - Stablecoin Interest Rate Adjustments
Governance
14
1311
September 15, 2026
Risk Stewards: Stablecoin IRM Changes on Aave V3 / 2026.08.27
Risk
0
230
August 27, 2026
[Risk Stewards] September 2026 - WETH Interest Rate Adjustment on Base
Risk
0
83
September 18, 2026
Risk Stewards: IRM Changes on Aave V3 Monad / 2026.08.13
Risk
0
115
August 13, 2026
Aave v4: Interest Rates
General
0
532
January 31, 2026