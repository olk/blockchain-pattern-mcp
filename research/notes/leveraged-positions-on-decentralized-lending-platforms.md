---
title: Leveraged positions on decentralized lending platforms
id: leveraged-positions-on-decentralized-lending-platforms
tags:
- interest-rate
created: '2026-10-24T10:25:19.524971Z'
source: https://arxiv.org/abs/2601.14005
source_domain: arxiv.org
fetched_at: '2026-10-24T10:25:19.524313Z'
fetch_provider: builtin
status: draft
type: note
tier: institutional
content_type: paper
deprecated: false
raw_file: raw/leveraged-positions-on-decentralized-lending-platforms.pdf
doi: arXiv:2601.14005
---

Leveraged positions on decentralized lending platforms
Bastien Baude∗1
Vincent Danos†2, 3
Hamza El Khalloufi‡4
1Université Paris-Saclay, CentraleSupélec, 91192 Gif-sur-Yvette, France
2CNRS, École Normale Supérieure, 45 rue d’Ulm, 75005 Paris, France
3School of Informatics, University of Edinburgh, Edinburgh EH8 9AB, UK
4Université Paris 1 Panthéon-Sorbonne, 12 place du Panthéon, 75005 Paris, France
August 25, 2026
Abstract
We develop a mathematical framework to optimize leveraged staking (“loopy”) strategies in Decentralized
Finance (DeFi), in which a staked asset is supplied as collateral, the underlying is borrowed and re-staked,
and the loop can be repeated across multiple lending markets. Exploiting the fact that DeFi borrow rates
are deterministic functions of pool utilization, we reduce the multi-market problem to a convex allocation
problem and obtain closed-form solutions under three interest-rate models: linear, kinked, and adaptive
(Morpho’s AdaptiveCurveIRM). The framework incorporates market-specific leverage limits, utilization-
dependent borrowing costs, and transaction fees. Backtests on the Ethereum and Base blockchains using
the largest Morpho wstETH/WETH markets (Jan. 1–Apr. 1, 2025) show that rebalanced leveraged posi-
tions can reach up to 6.2% APY versus 3.1% for unleveraged staking, with strong dependence on position
size and rebalancing frequency. Our results provide a mathematical basis for transparent, automated DeFi
portfolio optimization.
Keywords – Decentralized finance; leveraged staking; lending protocols; interest rate models; portfolio
optimization.
1
Introduction
Decentralized finance (DeFi) has emerged as a transformative paradigm in financial markets, offering
unprecedented transparency and programmability. Among the various DeFi strategies, leveraged staking,
colloquially known as “loopy” staking, has gained significant traction. This strategy involves depositing
staked assets (such as wstETH) as collateral in lending protocols, borrowing the underlying asset (such as
WETH), re-staking it, and repeating the process to amplify exposure to staking yields. While conceptually
straightforward, optimizing such strategies across multiple markets with varying interest rate models, liquidity
constraints, and transaction costs presents a complex mathematical challenge.
Unlike traditional finance, DeFi protocols operate with complete transparency: all market states, interest
rate models, and transaction histories are publicly available on-chain. This transparency enables rigorous
mathematical modeling and optimization that would be impossible in opaque traditional markets. Moreover,
DeFi interest rate models are deterministic functions of market utilization, what we term “white-box” models,
allowing us to compute the precise relationship between position size and borrowing costs. This stands in
contrast to traditional finance where interest rates are often negotiated or determined by opaque internal
models.
The primary contribution of this work is to propose a solution to the optimal allocation problem across
multiple leveraged staking markets. We derive closed-form solutions for three widely-used interest rate models:
linear rates, kinked rates (as used by Aave (Aave, 2020)), and adaptive rates (Morpho’s AdaptiveCurveIRM
∗bastien.baude@centralesupelec.fr
†vincent.danos@ens.fr
‡hamza.el-khalloufi@univ-paris1.fr
1
arXiv:2601.14005v2  [q-fin.MF]  24 Aug 2026


---

(Morpho, 2023)). A key methodological insight is that any leveraged position can be decomposed into a
maximally-leveraged component and an unleveraged (pure staking) component. This decomposition, combined
with the aggregation of unleveraged positions across markets, transforms the original a priori non-convex
optimization problem over allocations and leverage ratios into a convex problem over allocations alone,
enabling closed-form solutions. Our framework accounts for market-specific constraints including maximum
loan-to-value ratios, variable borrowing rates that depend on pool utilization, and transaction costs. We
provide efficient algorithms for computing optimal allocations and validate our theoretical results through
backtesting on real market data from the Ethereum and Base blockchains.
Our work builds upon recent advances in DeFi. Aave (2020) introduced the kinked interest rate model for
decentralized lending, while Morpho (2023) developed adaptive rate mechanisms that respond dynamically
to market conditions. Related work on DeFi optimization includes portfolio optimization under automated
market makers and optimal liquidity provision strategies. However, to our knowledge, this is the first work to
provide closed-form solutions for multi-market leveraged staking optimization with rigorous treatment of
transaction costs and complete liquidity assumptions.
The remainder of this paper is organized as follows. Section 2 reviews related work. Section 3 introduces
some preliminary definitions and notations. Section 4 formulates the optimization problem and derives
closed-form solutions for linear, kinked, and adaptive rate models. Section 5 extends the framework to
account for transaction costs. Section 6 presents numerical results from backtesting on the Ethereum and Base
blockchains. Section 7 concludes with a discussion of limitations and future directions, including game-theoretic
considerations when multiple agents employ similar strategies.
2
Related work
The mathematical analysis of DeFi lending protocols has attracted growing attention from both the computer
science and finance communities. Bartoletti et al. (2021) provide a systematic overview of lending pools in
decentralized finance, introducing a formal model to characterize user interactions, identify vulnerabilities,
and analyze potential attacks. Their work establishes foundational abstractions for understanding how lending
protocols operate and interact with users.
From an economic perspective, Tovanich et al. (2023) study the propagation of financial shocks in DeFi lending
networks using data from the Compound protocol. By constructing balance sheets of liquidity pools and
applying contagion models, they characterize how distress cascades through the interconnected positions of
borrowers and lenders. Their findings highlight the systemic risks inherent in highly leveraged DeFi positions.
The design of interest rate models for DeFi lending has been studied by Bertucci et al. (2025), who analyze
agents’ behavior on lending platforms and propose a theoretical framework for developing optimal interest
rate models. Their work demonstrates that optimal control models with state constraints can generate interest
rate policies similar to those used in popular markets, and they show that Morpho’s AdaptiveCurveIRM can
be interpreted as a nonlinear PD controller. Our work is complementary: while they focus on the protocol’s
perspective of designing interest rate curves, we focus on the user’s perspective of optimizing allocations
given existing rate models.
Most closely related to our work, Alexander (2024) analyze the risks of leveraged staking and restaking
strategies. Their empirical analysis documents the prevalence of looping strategies and identifies key risk
factors including liquidation cascades and rate volatility. Our work complements their risk analysis by
providing an optimization framework that accounts for these factors through the size effect and transaction
cost mechanisms.
3
Lending positions
In this preliminary section we fix a few notations pertaining to positions on a single lending market i. In the
next one, we deal with lending positions that span several lending markets.
From the point of view of a borrower, a lending market i can be characterized by:
2


---

0
10
20
30
40
50
60
70
80
90
100
utilization rate (%)
0
1
2
3
4
5
6
7
8
9
10
borrow rate (%)
Figure 1: Borrow rate as a function of utilization under the kinked model (illustrative example).
• a maximum loan-to-value, denoted by maxLTVi < 1;
• a liquidity state, with ¯Si and ¯Bi denoting the total value (using USD as numeraire) supplied to and
borrowed from the market (with ¯Si ≥¯Bi > 0);
• an interest rate model mapping the market’s utilization rate ¯Ui = ¯Bi/ ¯Si ≤1 to the instantaneous
borrow interest rate bi( ¯Ui).
We assume bi is continuous, strictly increasing (higher utilization implies higher borrow rates) and convex.
This holds for the interest-rate models considered in this paper: linear and kinked/adaptive models with
positive and increasing slopes. Convexity and strict monotonicity ensure that the (separable) objectives
considered below are concave—and strictly concave once the budget constraint is used to eliminate the
aggregated unleveraged allocation—hence Karush-Kuhn-Tucker (KKT) conditions characterize the unique
global optimum and standard one-dimensional root-finders (e.g., Brent’s method) behave well. We do not
assume differentiability everywhere: kinked/adaptive models are not differentiable at the kink, and first-order
conditions there translate into subgradient inequalities. Figure 1 shows an illustrative example of the kinked
interest rate model, emphasizing the non-differentiability at the kink.
Suppose we have taken a position (Ci, Bi) on market i, that is to say we have deposited a value Ci > 0 of
collateral (in USD), and borrowed a value Bi (in USD) of the loanable. Our allocation in market i, or the
value of our position, denoted by xi (in USD), is defined as:
xi = Ci −Bi > 0
(1)
The position is subject to the collateralization constraint:
Bi/Ci < maxLTVi
(2)
If the price of Ci relative to Bi decreases, and this condition is violated, the position is liquidated. Because
we work with instantaneous USD values (i.e., everything is marked to market at the time of optimization),
liquidation dynamics are outside the scope of this static problem; in practice, maintaining a safety buffer is
crucial.
It will be convenient to describe such a position by introducing explicitly its leverage ℓi defined as:
ℓi = Ci/(Ci −Bi)
(3)
Note that by construction ℓi ≥1. The position (Ci, Bi) can now be described as:
Ci = xiℓi,
Bi = xi(ℓi −1)
(4)
3


---

If ℓi = 1, we have borrowed nothing and the entire value of the position is the amount deposited as collateral.
The collateralization constraint above fixes the maximum allowed leverage in market i:
ℓi ≤
1
1 −maxLTVi
(5)
The position can be decomposed into:
• an unleveraged (staked) sub-position;
• a leveraged sub-position with the maximum leverage ℓmax
i
≤
1
1−maxLTVi which we allow internally for a
position.
Let x1
i be the allocation to the leveraged sub-position with maximum leverage and x0
i the allocation to the
unleveraged (staked) sub-position in market i. Since the overall position is the sum of the two sub-positions,
we get:
Ci = x0
i + x1
i ℓmax
i
,
Bi = x1
i (ℓmax
i
−1)
(6)
Solving for x1
i and x0
i in terms of xi and ℓi yields:
x1
i = xi
ℓi −1
ℓmax
i
−1,
x0
i = xi
ℓmax
i
−ℓi
ℓmax
i
−1
(7)
As discussed above, we may choose any internal leverage cap ℓmax
i
≤
1
1−maxLTVi . In practice we pick ℓmax
i
with a safety margin below the theoretical maximum to reduce liquidation risk under adverse price moves of
the collateral relative to the loan asset. In the numerical examples, we use Lido’s wstETH as collateral. Since
wstETH has historically appreciated (almost monotonically) relative to WETH, we set a conservative cap
ℓmax = 5, far below the theoretical maximum (typical maxLTV values for these markets are at least 0.945,
corresponding to a maximum leverage above 18). With ℓmax = 5 the collateral-to-debt ratio is C/B = 5/4 in
value, which has historically been ample protection against wstETH depegs.
4
Optimal capital allocation
Let ξ denote our total budget (in USD). Our objective is to allocate ξ across n distinct markets to maximize
overall cash flow. We assume that the collateral asset is the same across markets, so all collateral earns the
same instantaneous staking rate s (treated as exogenous). The canonical example is wstETH, which accrues
a staking yield of approximately 3% for holders.
For each market i, we set an ℓmax
i
as explained above. Our decision variables are then the allocation xi (in
USD) and the leverage multiplier ℓi. We seek to determine the optimal pair (xi, ℓi) for each market i such
that the cash flow is maximized, subject to the total budget constraint and any market-specific restrictions
(e.g., maximum leverage constraints). The basic optimization problem is as follows:
(x, ℓ)∗= argmax
(x,ℓ)
n
X
i=1
xiℓis −
n
X
i=1
xi(ℓi −1)ˆbi
 xi(ℓi −1)

s.t.
n
X
i=1
xi = ξ
xi ≥0,
i = 1, . . . , n
xi(ℓi −1) ≤¯Si −¯Bi,
i = 1, . . . , n
1 ≤ℓi ≤ℓmax
i
,
i = 1, . . . , n
(8)
with:
ˆbi(x) = bi
 ( ¯Bi + x)/ ¯Si

4


---

that is to say ˆbi(x) is the new borrow rate induced by borrowing x on top of the amount ¯Bi already borrowed.
Henceforth, we will write simply bi for ˆbi to keep notations simple.
For completeness, we include the feasibility constraint xi(ℓi −1) ≤¯Si −¯Bi, which ensures that additional
borrowing does not exceed available liquidity. In practice, borrow rates typically explode as utilization
approaches full capacity (see Figure 1), so this constraint rarely binds; henceforth we will often leave it
implicit.
In the objective, the first term represents the staking yield accrued on the collateral, while the second
term represents the interest paid on the borrowed amount. The optimization problem is non-trivial because
borrowing more increases utilization and therefore increases the marginal borrowing rate bi.
If we set mi = ℓi −1, we see that the objective function can be written as:
ξs +
n
X
i=1
mixi × (s −bi(mixi)
|
{z
}
carry
)
(9)
The term ξs corresponds to the yield of the position where we borrow nothing (ℓi = 1, or mi = 0). The
expression s −bi(mixi) is sometimes called the carry. We see that building a looped position on a market is
only profitable if the collateral’s staking rate exceeds the rate at which one borrows the loanable, that is if
the carry is positive.
Problem (8) does not seem convex in the first instance. However, using (7), we can replace (xi, ℓi) with
(x0
i , x1
i ) and obtain an equivalent and clearly convex problem:
(x1, x0)∗= argmax
(x1,x0)
n
X
i=1
x0
i s +
n
X
i=1
x1
i ℓmax
i
s −
n
X
i=1
x1
i (ℓmax
i
−1)bi
 x1
i (ℓmax
i
−1)

s.t.
n
X
i=1
x1
i +
n
X
i=1
x0
i = ξ
x1
i ≥0,
i = 1, . . . , n
x0
i ≥0,
i = 1, . . . , n
(10)
(See Appendix A for details about the equivalence between the two problems.)
The reformulated problem (10) is a convex optimization problem: the constraints are linear, and the nonlinear
objective terms are separable and of the form −x h(x) with h strictly increasing and convex, hence strictly
concave in x.
Since the problem (10) depends on the sum of the unleveraged allocations, we define:
x0 =
n
X
i=1
x0
i
(11)
The aggregation of unleveraged allocations allows us to consider the overall unleveraged allocation as a
single decision variable. Consequently, our allocation problem involves distributing the total budget across
n markets at (a conventional) maximum leverage and one aggregated unleveraged position x0. Therefore,
the total budget is allocated over n + 1 positions with the objective of maximizing cash flow. For notational
simplicity, we omit the superscript notation and write xi instead of x1
i for i = 1, . . . , n. The optimization
problem (10) becomes:
x∗= argmax
x
x0s +
n
X
i=1
xiℓmax
i
s −
n
X
i=1
xi(ℓmax
i
−1)bi
 xi(ℓmax
i
−1)

s.t.
x0 +
n
X
i=1
xi = ξ
xi ≥0,
i = 0, . . . , n
(12)
5


---

Thus reformulated, the problem is in the class of convex allocation problems (Patriksson, 2008). We can solve
it using a Lagrange multiplier λ for the equality constraint x0 + Pn
i=1 xi = ξ:
x∗(λ) = argmax
x
x0(s −λ) +
n
X
i=1
xiℓmax
i
s −
n
X
i=1
xi(ℓmax
i
−1)bi
 xi(ℓmax
i
−1)

+ λ
 ξ −
n
X
i=1
xi

s.t.
xi ≥0,
i = 0, . . . , n
(13)
The partial derivative with respect to x0 is equal to s −λ. Consequently, λ∗= s if x0 > 0. Otherwise, we
should have λ∗> s. We now examine these two cases separately.
Unsaturated markets with fully leveraged positions (λ∗> s)
In this regime, the total budget is not
sufficient to saturate1 all markets, so the unleveraged allocation vanishes (x∗
0 = 0). Moreover, for each market
i, the optimal allocation x∗
i is given by the First Order Condition (FOC) obtained from differentiating the
objective function in (13) with respect to xi:
ℓmax
i
s −(ℓmax
i
−1)
 bi
 x∗
i (ℓmax
i
−1)

+ x∗
i (ℓmax
i
−1)b′
i(x∗
i (ℓmax
i
−1))

= λ
(14)
And the optimal Lagrange multiplier λ∗is the solution to the budget constraint:
n
X
i=1
x∗
i (λ∗) = ξ
(15)
Saturated markets with strictly positive unleveraged position (λ∗= s)
For each market i, we
determine the optimal allocation x∗
i by differentiating the objective function in (13) with respect to xi and
imposing the FOC:
bi
 x∗
i (ℓmax
i
−1)

+ x∗
i (ℓmax
i
−1)b′
i
 x∗
i (ℓmax
i
−1)

= s
(16)
The unleveraged allocation x∗
0 follows from the budget constraint:
x∗
0 = ξ −
n
X
i=1
x∗
i
(17)
In this regime, all markets are saturated, and the residual budget is allocated to the unleveraged position.
Since (16) is recovered from (14) with λ = s, henceforth we focus exclusively on (14).
Above we have used b′
i as if the rate function was everywhere differentiable. Let Bi = (ℓmax
i
−1)xi (the amount
we borrow) and define gi(Bi) = Bi bi(Bi). When bi is kinked, gi may not be differentiable at Bkink
i
= ¯Siu∗−¯Bi.
The KKT condition is now a subgradient one:
λ ∈ℓmax
i
s −(ℓmax
i
−1) ∂gi(Bi)
(18)
so if λ lies between the left and right marginal costs at Bkink
i
, the maximizer is attained at the kink boundary
Bi = Bkink
i
, i.e. xi = Bkink
i
/(ℓmax
i
−1). This will show clearly in our solution of the kinked rate model below
(see Section 4.4).
4.1
Algorithm
First, we compute the optimal allocations from (14) with λ = s, denoted by x∗,(0). If the budget constraint
holds, that is to say if Pn
i=1 x∗,(0)
i
≤ξ, the solution is valid, and the unleveraged allocation follows from:
x∗,(0)
0
= ξ −Pn
i=1 x∗,(0)
i
.
Else, we compute the optimal allocations from (14), denoted by x∗,(1)(λ) given λ, for which x∗,(1)
0
= 0. The
optimal Lagrange multiplier λ∗is determined from the budget constraint:
n
X
i=1
x∗,(1)
i
(λ∗) = ξ
(19)
1 meaning, had we more budget it would be advantageous to borrow more
6


---

Closed-form solutions may exist depending on the interest rate model; otherwise, λ∗is determined numerically,
e.g., using Brent’s algorithm.
4.2
Interpreting λ∗
One can think of λ∗, the optimal Lagrange multiplier, as a way to make the leveraged strategy artificially
and gradually less profitable, up until the point where all markets become saturated under the budget
constraint. Suppose that the same maximum allowed leverage ℓmax is applied to all markets. Then, (14)
becomes equivalent to (16) using a modified staking rate:
sa(λ) = s +
s −λ
ℓmax −1
(20)
Since λ∗≥s, it follows that sa(λ∗) ≤s. To find λ∗, the algorithm starts from λ = s and increases it, which is
equivalent to decreasing sa, until the budget constraint is satisfied. Once it is found, the optimal strategy
derived from (14) (unsaturated markets) is equivalent to the one obtained from (16) (all markets saturated)
under the artificial staking rate sa(λ∗) instead of the original s.
A similar interpretation applies on the borrow side. Increasing the Lagrange multiplier can be seen as
introducing artificial (and higher) borrowing rates, which are gradually raised until all markets are saturated.
This interpretation, unlike its counterpart on the staking side, holds even when markets have different leverage
limits.
4.3
Linear rate
Using the notations introduced in Aave (2020), the linear model reads:
bi(Bi) = rbase +
¯Bi + Bi
¯Siu∗
rslope1
(21)
where u∗∈(0, 1) is called the target utilization, rbase ≥0 and rslope1 > 0. At target utilization, the borrow
rate is rbase + rslope1.
With a linear rate model, our problem becomes a so-called “water-filling” problem (Boyd and Vandenberghe,
2004, Example 5.2). We now state its general closed-form solution.
Proposition 1 (Linear rate) Under the linear rate model (21), the optimal solution to (14) is given by:
x∗
i (λ) = αi

βi −λ
+
(22)
where,
αi =
¯Siu∗
2rslope1(ℓmax
i
−1)2 ,
βi = ℓmax
i
s −(ℓmax
i
−1)
 rbase +
¯Bi
¯Siu∗rslope1

(23)
for i = 1, . . . , n and the optimal Lagrange multiplier reads:
λ∗=
Pk
j=1 αjβj −ξ
Pk
j=1 αj
(24)
Without loss of generality, we assume that the markets are ordered such that:
β1 ≥β2 ≥· · · ≥βn
(25)
and the index k ∈{1, . . . , n} is determined by the conditions (with by convention φn+1 = +∞):
φk < ξ ≤φk+1
(26)
where,
φk =
k
X
j=1
αj

βj −βk

(27)
The proof is provided in Appendix B.
7


---

4.4
Kinked rate
The kinked model reads:
bi(Bi) =







rbase +
¯Bi + Bi
¯Siu∗
rslope1
if ¯Bi + Bi < ¯Siu∗
rbase + rslope1 +
¯Bi + Bi −¯Siu∗
¯Si(1 −u∗)
rslope2
if ¯Bi + Bi ≥¯Siu∗
(28)
where u∗∈(0, 1), rbase ≥0, rslope1 > 0 and rslope2 > 0. Again, we use the notation of Aave (2020). The
parameter rslope1 is normalized such that the rate at target utilization u∗equals rbase + rslope1, while rslope2
is normalized so that the rate at full utilization equals rbase + rslope1 + rslope2.
We now state the general closed-form solution under kinked interest rate models.
Proposition 2 (Kinked rate) Under the kinked rate model (28) and assuming rslope1 <
u∗
1−u∗rslope2, if
¯Siu∗−¯Bi > 0, i.e., when the current utilization is below the target rate, the optimal solution to (14) is given
by:
x∗
i (λ) =









α2
i

β2
i −λ
+
if λ < λ2
i
¯Siu∗−¯Bi
ℓmax
i
−1
if λ2
i ≤λ ≤λ1
i
α1
i

β1
i −λ
+
if λ1
i < λ
(29)
where,
α1
i =
¯Siu∗
2rslope1(ℓmax
i
−1)2 ,
β1
i = ℓmax
i
s −(ℓmax
i
−1)
 rbase +
¯Bi
¯Siu∗rslope1

α2
i =
¯Si(1 −u∗)
2rslope2(ℓmax
i
−1)2 ,
β2
i = ℓmax
i
s −(ℓmax
i
−1)
 rbase + rslope1 +
¯Bi −¯Siu∗
¯Si(1 −u∗)rslope2

(30)
and,
λ1
i = ℓmax
i
s −(ℓmax
i
−1)
 rbase + rslope1 + ( ¯Siu∗−¯Bi)rslope1
¯Siu∗

λ2
i = ℓmax
i
s −(ℓmax
i
−1)
 rbase + rslope1 + ( ¯Siu∗−¯Bi)
rslope2
¯Si(1 −u∗)

(31)
Otherwise, if ¯Siu∗−¯Bi ≤0, i.e., when the current utilization is at or above the target rate, the optimal
solution reads:
x∗
i (λ) = α2
i

β2
i −λ
+
(32)
The proof is provided in Appendix C.
4.5
Adaptive rate
In contrast to the linear and kinked rate models, which depend solely on the current utilization rate, the
Morpho interest rate model (Morpho, 2023), called AdaptiveCurveIRM (abbreviated as adaptive rate) also
depends on the previous state of the liquidity pool. Specifically, the model is given by r(u, t) = rtarget
t
curve(u)
where,
rtarget
t
= rtarget
tlast speed(t),
speed(t) = ekperror(utlast)(t−tlast),
error(u) =

u−u∗
u∗
if u < u∗
u−u∗
1−u∗
if u ≥u∗
(33)
where kp > 0. The time tlast corresponds to the last interaction with the pool (deposit, withdrawal, borrow,
or repay) and utlast denotes the associated utilization rate. In addition, we have:
curve(u) =
  1 −
1
kd

error(u) + 1
if u < u∗
 kd −1

error(u) + 1
if u ≥u∗
(34)
8


---

where u∗∈(0, 1) and kd > 1.
The adaptive rate model can be reformulated as follows:
bi(Bi) =







rtarget
t

1 +
 1 −1
kd
 ¯Bi + Bi −¯Siu∗
¯Siu∗

if ¯Bi + Bi < ¯Siu∗
rtarget
t

1 +
 kd −1
 ¯Bi + Bi −¯Siu∗
¯Si(1 −u∗)

if ¯Bi + Bi ≥¯Siu∗
(35)
By omitting the dynamic feature of the adaptive rate—which is justified in our case since the optimization
problem is static in time—the adaptive model is a reparametrization of the kinked model. Nonetheless, we
still provide the general closed-form solution under adaptive interest rate models, as we believe it may be
useful for practitioners.
Corollary 1 (Adaptive rate) Under the adaptive rate model (35) and assuming 1−u∗
u∗
< kd, if ¯Siu∗−¯Bi >
0, i.e., when the current utilization is below the target rate, the optimal solution to (14) is given by:
x∗
i (λ) =









α2
i

β2
i −λ
+
if λ < λ2
i
¯Siu∗−¯Bi
ℓmax
i
−1
if λ2
i ≤λ ≤λ1
i
α1
i

β1
i −λ
+
if λ1
i < λ
(36)
where,
α1
i =
¯Siu∗
2rtarget
t
(1 −
1
kd )(ℓmax
i
−1)2 ,
β1
i = ℓmax
i
s −(ℓmax
i
−1)rtarget
t
  1
kd
+
¯Bi
¯Siu∗(1 −1
kd
)

α2
i =
¯Si(1 −u∗)
2rtarget
t
(kd −1)(ℓmax
i
−1)2 ,
β2
i = ℓmax
i
s −(ℓmax
i
−1)rtarget
t
 1 +
¯Bi −¯Siu∗
¯Si(1 −u∗)(kd −1)

(37)
and,
λ1
i = ℓmax
i
s −(ℓmax
i
−1)rtarget
t
 1 + ( ¯Siu∗−¯Bi)
(1 −
1
kd )
¯Siu∗

λ2
i = ℓmax
i
s −(ℓmax
i
−1)rtarget
t
 1 + ( ¯Siu∗−¯Bi) (kd −1)
¯Si(1 −u∗)

(38)
Otherwise, if ¯Siu∗−¯Bi ≤0, i.e., when the current utilization is at or above the target rate, the optimal
solution reads:
x∗
i (λ) = α2
i

β2
i −λ
+
(39)
The proof is provided in Appendix D. In practice, the values u∗= 0.9 and kd = 4 are hardcoded into the
smart contract, and they satisfy the condition 1−u∗
u∗
< kd.
5
Dealing with transaction fees
5.1
General approach
Suppose we already hold a position ¯x, and we wish to move to a new position x. Because of the cost of
moving capital around, it may not be profitable to move even if x has a higher yield. Let us write c(x, ¯x) for
the cost of rebalancing the portfolio from the current one to x. Let T be our investment horizon, that is to
say the typical duration we expect to hold a position.
9


---

Our basic optimization problem (12) can be modified to account for transaction fees:
x∗= argmax
x
(
−1
T c(x, ¯x) +
 
x0 −¯x0 +
n
X
i=1
(xi −¯xi)ℓmax
i
!
s
−
n
X
i=1
(ℓmax
i
−1)
h
xibi
 xi(ℓmax
i
−1)

−¯xibi
 ¯xi(ℓmax
i
−1)
i)
s.t.
x0 +
n
X
i=1
xi = ξ
xi ≥0,
i = 0, . . . , n
(40)
In words, we seek the position x that best trades-off expected yield improvements against rebalancing costs.
This trade-off depends on the choice of T. The shorter T is, the smaller the optimal rebalancing will be. In
addition, T should be small, as compounding effects are neglected in (40). (In practice, a natural choice for T
is the time it takes for the disparity of borrow rates to dissipate.)
We choose to model transaction fees as follows:
c(x, ¯x) = γ(x, ¯x)
x0 −¯x0 +
n
X
i=1
(xi −¯xi)ℓmax
i

(41)
and,
γ(x, ¯x) =
 γ+
if ¯x0 + Pn
i=1 ¯xiℓmax
i
< x0 + Pn
i=1 xiℓmax
i
γ−
if ¯x0 + Pn
i=1 ¯xiℓmax
i
≥x0 + Pn
i=1 xiℓmax
i
(42)
Note that our simple notion of cost only depends on the change in total collateral amount; moving collateral
across markets is assumed to be free, which isn’t true operationally, because of so-called (zero-order) “gas
costs”. We distinguish between the cases where the total collateral increases or decreases. In the former case
we use γ+; in the latter we use γ−.
To see why the distinction is worth making in practice we can take the example of Lido’s wstETH as collateral.
To acquire it starting from WETH, one can convert WETH directly without fees. Not so in the other direction
where Lido redemption protocol forces a variable delay and selling wstETH for WETH can be done at a
small discount on exit markets. Thus in this case there is a strong asymmetry between the two directions as
γ+ = 0, while γ−> 0 is typically of the order of a couple of basis points (bps).
Our transaction fee model is proportional to the change in total collateral, with constant rates γ+ and γ−.
This formulation implicitly neglects slippage on exit markets. To account for linear slippage—the simplest
extension—rates γ+ and γ−should be linear in the change in total collateral. However, this leads to a
non-separable objective function, which precludes closed-form solutions.
5.2
Algorithm
To solve the problem, we first assume that the total amount of collateral increases. That is to say: ¯x0 +
Pn
i=1 ¯xiℓmax
i
< x0 + Pn
i=1 xiℓmax
i
. This means that:
1
T c(x, ¯x) = γ+
T
 
x0 −¯x0 +
n
X
i=1
(xi −¯xi)ℓmax
i
!
(43)
Hence, we are back in the case of Section 4, except that we use an effective staking rate:
s+ = s −γ+
T
(44)
If the resulting allocation satisfies the initial inequality, the solution is valid. Else, we compute the optimal
allocation with s−= s + γ−
T . If neither solution is valid, then the optimal allocation is ¯x, i.e., we should not
change our position.
10


---

market
ID
creation date
LLTV (%)
1
6becf9b4-3c85-40bf-9938-196812e034a3
March 14, 2024
96.5
2
928c009a-d217-42f7-9d3a-45bb6c8d71f9
March 25, 2024
94.5
Table 1: IDs, creation dates and LLTVs of the two largest wstETH/WETH markets on Morpho on the
Ethereum blockchain.
2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
0
13000
26000
39000
52000
65000
WETH
market 1
market 2
Figure 2: Evolution of WETH reserves (solid line: supplied funds; dashed line: borrowed fund) for the two
largest wstETH/WETH markets on Morpho on the Ethereum blockchain from January 1, 2025 to April 1,
2025.
6
Numerical results
6.1
Data processing
We backtest the “loopy” strategy on real market data from the Ethereum blockchain. We first describe the
dataset and preprocessing steps before turning to the results. We focus on the largest Morpho markets for
the wstETH/WETH pair over the period from January 1, 2025, to April 1, 2025. The data is retrieved from
Morpho’s GraphQL service.2 We select the two largest markets in terms of supplied assets; their characteristics
are summarized in Table 1. The third-largest market is negligible in comparison and therefore excluded from
the analysis. Figure 2 shows the evolution of supplied and borrowed WETH in the selected markets. At the
beginning of the period, both markets had comparable levels of supplied assets. However, the second market
declined substantially over time, and by April 1, 2025, the first market had become nearly 20 times larger.
This difference is likely due to the higher maximum LTV in the first market, which allows for greater leverage
capacity (see Table 1).
Figure 3 shows the evolution of the borrowing rate and the rate at target for both markets on an hourly
basis, compared to the Lido staking rate over the same period. The staking rate data is retrieved via Lido’s
The Graph service3 on a daily basis. We can identify periods where the borrowing rate is lower than the
staking rate, suggesting that a “loopy” strategy would have been profitable, as well as highly volatile periods
where this is no longer the case. To reduce noise in the backtest, we apply a one-day moving average to the
borrowing rate. In contrast, the staking rate, which is less volatile, is used as-is.
6.2
Backtesting
We perform a backtest of the “loopy” strategy using the dataset described above. Two budget configurations
are considered: a low budget of $10k, which has a moderate impact on the liquidity pools, and a high budget
of $10m, whose impact is significant. In addition, the backtest is also conducted with both hourly and daily
2 https://api.morpho.org/graphql
3 https://github.com/lidofinance/lido-subgraph
11


---

2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
0.0
1.2
2.4
3.6
4.8
6.0
7.2
8.4
9.6
10.8
12.0
APR (%)
staking
market 1
(a) market 1
2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
0.0
1.2
2.4
3.6
4.8
6.0
7.2
8.4
9.6
10.8
12.0
APR (%)
staking
market 2
(b) market 2
Figure 3: Evolution of the interest rate (solid line: effective rate; dashed line: rate at target) for the two
largest wstETH/WETH markets on Morpho on the Ethereum blockchain, compared to the staking rate from
January 1, 2025 to April 1, 2025.
12


---

strategy
initial investment ($)
rebalancing frequency
ℓmax
APY (%)
loopy (low cap, 1h-freq)
10k
1h
5
6.2
loopy (low cap, 1d-freq)
10k
1d
5
5.8
loopy (high cap, 1h-freq)
10m
1h
5
3.7
loopy (high cap, 1d-freq)
10m
1d
5
3.7
staking
·
·
1
3.1
Table 2: Characteristics and performance of the leveraged strategy compared to staking on the Ethereum
blockchain from January 1, 2025 to April 1, 2025.
rebalancing to evaluate the effect of the rebalancing frequency on the strategy’s performance. Table 2 reports
the resulting APYs across the different configurations over the backtesting period.
First, we assume a zero-fee setting in the backtest. While this assumption is not realistic in practice, it
provides a benchmark for evaluating the ideal performance of the strategy in the absence of transaction
costs. Table 2 reveals several key insights. First, the leveraged strategy significantly outperforms simple
staking across all configurations, with APYs ranging from 3.7% to 6.2% compared to 3.1% for staking alone,
representing up to a twofold improvement. Second, capital size has a substantial impact on achievable returns:
the low-cap strategy ($10k) achieves nearly double the APY of the high-cap strategy ($10m). This size
effect is a direct consequence of our theoretical framework: larger positions drive up pool utilization rates,
which increases borrowing costs and reduces the spread between staking yield and borrowing rate. Third,
rebalancing frequency matters more for smaller positions: hourly rebalancing improves APY by approximately
0.4 percentage points for low-cap strategies (6.2% vs. 5.8%), while making virtually no difference for high-cap
strategies (3.7% in both cases). This suggests that for large positions, the market impact of rebalancing
dominates any benefits from faster rate arbitrage.
Figures 4, 5 illustrate the evolution of position allocations over the backtesting period, where negative positions
correspond to the debt contracted on the markets. For low-cap strategies, the optimizer frequently reallocates
between markets based on relative rate conditions, demonstrating active exploitation of rate differentials.
In contrast, high-cap strategies show more stable allocations, as the size effect limits the profitability of
aggressive rebalancing.
Figure 6 presents the APY as a function of initial investment, clearly illustrating the monotonically decreasing
relationship predicted by our theoretical analysis. The curve exhibits a steep decline for investments below
$1m, after which returns asymptotically approach the simple staking rate as position size dominates pool
utilization. Figure 7 presents the APY as a function of initial investment for different values of ℓmax (1d-freq).
While the differences across configurations are significant for small-cap investments, they become negligible for
large-cap allocations, as market saturation prevents the strategy from exploiting the full investment capacity.
Second, we introduce a 1bp fee for selling wstETH for WETH. Both strategies—whether rebalanced daily or
hourly—are significantly affected by the fee. Indeed, the high volatility of the borrowing rate can generate
false signals, leading the strategy to rebalance, only to rebalance again shortly after. To address this issue, we
introduce a third strategy, denoted “loopy” (dynamic), in which rebalancing occurs only if the expected yield
after rebalancing exceeds the current yield by more than 20bps. Figure 8 presents the APY as a function of
initial investment. While loopy strategies—whether rebalanced daily or hourly—underperform beyond $3m
and $1m invested, respectively, the dynamic strategy still outperforms native staking even with $10m.
(See Appendix E for the backtest on the Base blockchain.)
7
Discussion and conclusion
This paper presents a comprehensive mathematical framework for optimizing leveraged staking strategies
across multiple DeFi lending markets. We derived closed-form solutions for optimal allocation under three
interest rate models (linear, kinked, and adaptive) and validated our theoretical results through backtesting
13


---

2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
1.20
0.66
0.12
0.42
0.96
1.50
WETH positions
1e1
staking
market 1
market 2
(a) 1h-freq rebalancing
2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
1.20
0.66
0.12
0.42
0.96
1.50
WETH positions
1e1
staking
market 1
market 2
(b) 1d-freq rebalancing
Figure 4: Evolution of the WETH positions of the “loopy” (low cap) strategy on the Ethereum blockchain
from January 1, 2025 to April 1, 2025.
14


---

2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
1.20
0.66
0.12
0.42
0.96
1.50
WETH positions
1e4
staking
market 1
market 2
(a) 1h-freq rebalancing
2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
1.20
0.66
0.12
0.42
0.96
1.50
WETH positions
1e4
staking
market 1
market 2
(b) 1d-freq rebalancing
Figure 5: Evolution of the WETH positions of the “loopy” (high cap) strategy on the Ethereum blockchain
from January 1, 2025 to April 1, 2025.
0
1
2
3
4
5
6
7
8
9
10
initial investment ($m)
2.5
2.9
3.3
3.7
4.1
4.5
4.9
5.3
5.7
6.1
6.5
APY (%)
loopy (1h-freq)
loopy (1d-freq)
staking
Figure 6: APY of the “loopy” strategy with respect to initial investment on the Ethereum blockchain from
January 1, 2025 to April 1, 2025.
15


---

0
1
2
3
4
5
6
7
8
9
10
initial investment ($m)
2.5
3.3
4.1
4.9
5.7
6.5
7.3
8.1
8.9
9.7
10.5
APY (%)
max = 5
max = 7.5
max = 10
staking
Figure 7: APY of the “loopy” (1d-freq) strategy with respect to initial investment on the Ethereum blockchain
for different values of ℓmax from January 1, 2025 to April 1, 2025.
0
1
2
3
4
5
6
7
8
9
10
initial investment ($m)
2.0
2.4
2.8
3.2
3.6
4.0
4.4
4.8
5.2
5.6
6.0
APY (%)
loopy (1h-freq)
loopy (1d-freq)
loopy (dynamic)
staking
Figure 8: APY of the “loopy” strategy with respect to initial investment including fees on the Ethereum
blockchain from January 1, 2025 to April 1, 2025.
16


---

on the Ethereum and Base blockchains. Our results demonstrate that optimal rebalancing can significantly
enhance returns, with APYs reaching 6.2% for small capital positions compared to 3.1% for simple staking.
Key findings
Our backtesting results reveal several important insights. First, capital size has a substantial
impact on achievable returns: smaller positions ($10k) achieve significantly higher APYs than larger positions
($10m) due to their reduced impact on pool utilization rates. Second, rebalancing frequency matters, though
the marginal benefit diminishes beyond hourly rebalancing.
Limitations and assumptions
Our framework relies on several simplifying assumptions that warrant
discussion. First, we assume complete liquidity; i.e., that positions can be opened, closed, and rebalanced
instantaneously without slippage. While this is approximately true for small positions, large capital movements
may face liquidity constraints in practice. Second, we treat the staking rate as exogenous and constant, whereas
in reality it varies based on validator performance and network conditions. Third, and most importantly, our
analysis assumes a single agent optimizing in isolation. When multiple sophisticated agents employ similar
strategies, game-theoretic considerations become crucial.
Game-theoretic considerations
If many agents simultaneously pursue optimal leveraged strategies, a
feedback loop emerges: increased borrowing demand raises utilization rates, which increases borrowing costs,
which in turn reduces the profitability of leveraged positions. This creates a Nash equilibrium where individual
optimization may lead to collectively suboptimal outcomes. Analyzing this multi-agent scenario requires
extending our framework to incorporate strategic interactions, potentially using mean-field game theory or
evolutionary game dynamics. This represents an important direction for future research.
Future directions
Several extensions of this work merit investigation. First, incorporating stochastic
interest rate dynamics and staking rate volatility would enable risk-adjusted optimization and Value-at-Risk
constraints. Second, analyzing the impact of liquidation risk under volatile collateral prices would provide
more robust strategies for real-world deployment. Third, including multiple collateral types and cross-chain
opportunities is a natural extension and would capture the full complexity of modern DeFi ecosystems. Finally,
empirical analysis of how quickly capital actually moves in response to rate differentials would validate our
complete liquidity assumption and inform practical rebalancing policies.
In conclusion, this work demonstrates that rigorous mathematical optimization can substantially improve
DeFi investment strategies. The transparency and programmability of DeFi protocols enable a level of
analytical precision impossible in traditional finance. As the DeFi ecosystem matures, we anticipate that
such optimization frameworks will become standard tools for both individual investors and institutional
participants.
References
Aave (2020). Aave v1. Available at https://github.com/aave/aave-protocol/blob/master/docs/Aave_
Protocol_Whitepaper_v1_0.pdf.
Alexander, C. (2024). Leveraged restaking of leveraged staking: What are the risks?
Bartoletti, M., Chiang, J. H.-y., and Lafuente, A. L. (2021). SoK: Lending pools in decentralized finance. In
International Conference on Financial Cryptography and Data Security, pages 553–578. Springer.
Bertucci, C., Bertucci, L., Delaunay, M. G., Gueant, O., and Lesbre, M. (2025). Agents’ behavior and interest
rate model optimization in DeFi lending. Mathematical Finance.
Boyd, S. P. and Vandenberghe, L. (2004). Convex optimization. Cambridge University Press.
Morpho (2023). AdaptiveCurveIRM. Available at https://docs.morpho.org/morpho/contracts/irm/
adaptive-curve-irm/.
17


---

Patriksson, M. (2008). A survey on the continuous nonlinear resource allocation problem. European Journal
of Operational Research, 185(1):1–46.
Tovanich, N., Kassoul, M., Weidenholzer, S., and Prat, J. (2023). Contagion in decentralized lending protocols:
A case study of Compound. In Proceedings of the 2023 Workshop on Decentralized Finance and Security,
pages 55–63.
Appendix
A
Proof of equivalence between (8) and (10)
The action takes place in R2n where n is the number of markets at play. We pick a maximum leverage
ℓmax
i
> 1 for i = 1, . . . , n, and a budget size ξ > 0. The respective domains (thus parameterized) of the two
problems are:
D1(ξ, ℓmax) = {(x, ℓ) | xi ≥0,
n
X
i=1
xi = ξ, ℓi ≥1, ℓi ≤ℓmax
i
}
(45)
D2(ξ) = {(x0, x1) | x0
i ≥0, x1
i ≥0,
n
X
i=1
x0
i +
n
X
i
x1
i = ξ}
(46)
We wish to show that the following map is a bijection between D1(ξ, ℓmax) and D2(ξ):
θ(ℓmax) : (xi, ℓi) 7→(xi
ℓmax
i
−ℓi
ℓmax
i
−1 , xi
ℓi −1
ℓmax
i
−1)
(47)
Since ℓmax
i
> 1 this map is well-defined on R2n.
Let’s first show that θ(D1) ⊆D2. Clearly, x0
i , x1
i ≥0. Also x0
i + x1
i = xi, therefore the budget constraint is
also satisfied.
We can invert θ on R2n:
θ−1 : (x0
i , x1
i ) 7→(x0
i + x1
i , x0
i + ℓmax
i
x1
i
x0
i + x1
i
)
(48)
and θ−1 is easily seen to restrict from D2 to D1.
To maximize the first objective F1 on D1(ξ, ℓmax) is therefore equivalent to maximizing the second objective
F2(ℓmax) on D2(ξ). Let hi(x) = xbi(x), we have:
F1(x, ℓ) = (
n
X
i=1
xiℓi)s −
n
X
i=1
hi(xi(ℓi −1))
(49)
F2(ℓmax)(x0, x1) = (
n
X
i=1
x0
i )s + (
n
X
i=1
x1
i ℓmax
i
)s −
n
X
i=1
hi(x1
i (ℓmax
i
−1))
(50)
The claim above is true because F2(ℓmax) ◦θ = F1 as can be readily verified:
F2(ℓmax)(θ(x, ℓ)) = s
n
X
i=1
xiℓi −
n
X
i=1
hi(xi(ℓi −1)) = F1(x, ℓ)
(51)
Not only those problems have the same maximiser, but the max values are the same (they are the optimal
cash flow).
18


---

B
Proof of Proposition 1
Substituting the linear rate model (21) into the first-order condition (14) yields: x∗
i (λ) = αi

βi −λ
+ for
i = 1, . . . , n, where the parameters are defined in (23).
Let the markets be ordered according to (25), and let k ∈{1, . . . , n} be such that:
βk ≥λ∗> βk+1
(52)
The optimal allocation then takes the form:
x∗
i (λ∗) =

αi

βi −λ∗
if i ≤k
0
if i > k
(53)
The budget constraint (15) becomes:
n
X
j=1
x∗
j(λ∗) =
k
X
j=1
αj

βj −λ∗
= ξ
(54)
from which we deduce (24). Substituting (24) into (53) yields the optimal allocation (22). Finally, condition
(52) implies that:
k
X
j=1
αj

βj −βk

< ξ ≤
k+1
X
j=1
αj

βj −βk+1

(55)
which is the condition (26).
C
Proof of Proposition 2
We consider the maximization problem for a given market i under the kinked rate model. The first-order
optimality condition is derived from the KKT conditions, accounting for the non-differentiability of the
objective function at the kink point. We examine the cases where the utilization rate is below and above the
target rate separately.
Current utilization is below the target rate ( ¯Siu∗−¯Bi > 0)
The kinked rate function (28) is piecewise
linear with a discontinuity in its derivative at x(kink)
i
=
¯Siu∗−¯
Bi
ℓmax
i
−1 . At this point, we must use the subdifferential
of bi denoted ∂bi. The subdifferential at x(kink)
i
is the interval between the left and right derivatives:
∂bi(x(kink)
i
) =
hrslope1
¯Siu∗,
rslope2
¯Si(1 −u∗)
i
(56)
The subdifferential optimality condition requires that there exists some g ∈∂bi(x(kink)
i
) such that:
λ = ℓmax
i
s −(ℓmax
i
−1)
 bi(x(kink)
i
(ℓmax
i
−1)) + x(kink)
i
(ℓmax
i
−1)g

(57)
Substituting bi(x(kink)
i
) = rbase + rslope1 and x(kink)
i
=
¯Siu∗−¯
Bi
ℓmax
i
−1 yields the condition:
λ ∈

λ2
i , λ1
i

(58)
where λ1
i and λ2
i are defined in (31). Thus, when λ ∈

λ2
i , λ1
i

, the optimal solution is x(kink)
i
. For λ outside
this interval, the solution lies in the associated linear regime. The assumption rslope1 <
u∗
1−u∗rslope2 ensures
λ2
i < λ1
i , validating the ordering of the regimes.
Current utilization is at or above the target rate ( ¯Siu∗−¯Bi ≤0)
When current utilization is at or
above the target, only the second linear region is relevant, reducing to a linear rate model framework.
19


---

market
ID
creation date
LLTV (%)
1
b991f6fd-568b-4332-998e-3fedf6afae20
June 11, 2024
94.5
2
130cec4d-4fe4-4fbb-9d85-5e2c279eb854
May 30, 2024
96.5
3
13aac762-a267-4d6e-8904-9f886babec7f
July 22, 2024
94.5
4
58e6612e-a221-4b64-b53c-6b69c3a3836e
May 30, 2024
94.5
Table 3: IDs, creation dates and LLTVs of the four largest wstETH/WETH markets on Morpho on the Base
blockchain.
2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
0
7000
14000
21000
28000
35000
WETH
market 1
market 2
market 3
market 4
Figure 9: Evolution of WETH reserves (solid line: supplied funds; dashed line: borrowed fund) for the four
largest wstETH/WETH markets on Morpho on the Base blockchain from January 1, 2025 to April 1, 2025.
D
Proof of Corollary 1
The adaptive rate model can be reformulated as the kinked rate model by assigning the parameters:
rbase = rtarget
t
kd
,
rslope1 = rtarget
t
 1 −1
kd

,
rslope2 = rtarget
t
 kd −1

(59)
Substituting (59) into Proposition 2 yields Corollary 1.
E
Backtest on the Base blockchain
On Base, we select the four largest Morpho markets for the wstETH/WETH pair over the period from
January 1, 2025, to April 1, 2025. Although the last two are negligible compared to the top two (see Figure 9),
we retain them to illustrate a backtest involving more markets than in the Ethereum case. The characteristics
of each market are summarized in Table 3.
Figure 10 illustrates the evolution of position allocations over the backtesting period for the low- and high-cap
1d-frequency strategies. The low-cap strategy loops through all four markets, whereas the high-cap one almost
exclusively loops through the first market, as the others quickly become saturated.
Figure 11 presents the APY as a function of the initial investment including a 1bp fee for selling wstETH for
WETH in the backtest. As in the Ethereum case, the dynamic strategy outperforms both daily and hourly
rebalancing strategies.
20


---

2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
1.20
0.66
0.12
0.42
0.96
1.50
WETH positions
1e1
staking
market 1
market 2
market 3
market 4
(a) low cap
2025-01-01
2025-01-15
2025-02-01
2025-02-15
2025-03-01
2025-03-15
2025-04-01
date
1.20
0.66
0.12
0.42
0.96
1.50
WETH positions
1e4
staking
market 1
market 2
market 3
market 4
(b) high cap
Figure 10: Evolution of the WETH positions of the “loopy” (1d-freq) strategy on the Base blockchain from
January 1, 2025 to April 1, 2025.
0
1
2
3
4
5
6
7
8
9
10
initial investment ($m)
2
3
4
5
6
7
8
9
10
11
12
APY (%)
loopy (1h-freq)
loopy (1d-freq)
loopy (dynamic)
staking
Figure 11: APY of the “loopy” strategy with respect to initial investment including fees on the Base blockchain
from January 1, 2025 to April 1, 2025.
21
