---
title: compound-protocol/contracts/WhitePaperInterestRateModel.sol at master · compound-finance/compound-protocol
  · GitHub
id: compound-protocolcontractswhitepaperinterestratemodelsol-at-master-compound-fina
tags:
- interest-rate
created: '2026-10-24T10:25:05.222978Z'
source: https://github.com/compound-finance/compound-protocol/blob/master/contracts/WhitePaperInterestRateModel.sol
source_domain: github.com
fetched_at: '2026-10-24T10:25:05.221529Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

compound-protocol/contracts/WhitePaperInterestRateModel.sol at master · compound-finance/compound-protocol · GitHub
Skip to content
You signed in with another tab or window.
Reload
to refresh your session.
You signed out in another tab or window.
Reload
to refresh your session.
You switched accounts on another tab or window.
Reload
to refresh your session.
Dismiss alert
Files
Expand file tree
master
/
WhitePaperInterestRateModel.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
85 lines (73 loc) · 3.48 KB
master
/
WhitePaperInterestRateModel.sol
Copy path
Top
File metadata and controls
Code
Blame
85 lines (73 loc) · 3.48 KB
Raw
Copy raw file
Download raw file
Open symbols panel
Edit and raw actions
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
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
// SPDX-License-Identifier: BSD-3-Clause
pragma solidity
^
0.8.10
;
import
"
./InterestRateModel.sol
"
;
/**
* @title Compound's WhitePaperInterestRateModel Contract
* @author Compound
* @notice The parameterized model described in section 2.4 of the original Compound Protocol whitepaper
*/
contract
WhitePaperInterestRateModel
is
InterestRateModel
{
event
NewInterestParams
(
uint
baseRatePerBlock
,
uint
multiplierPerBlock
);
uint256
private constant
BASE
=
1e18
;
/**
* @notice The approximate number of blocks per year that is assumed by the interest rate model
*/
uint
public constant
blocksPerYear
=
2102400
;
/**
* @notice The multiplier of utilization rate that gives the slope of the interest rate
*/
uint
public
multiplierPerBlock;
/**
* @notice The base interest rate which is the y-intercept when utilization rate is 0
*/
uint
public
baseRatePerBlock;
/**
* @notice Construct an interest rate model
* @param baseRatePerYear The approximate target base APR, as a mantissa (scaled by BASE)
* @param multiplierPerYear The rate of increase in interest rate wrt utilization (scaled by BASE)
*/
constructor
(
uint
baseRatePerYear
,
uint
multiplierPerYear
)
public
{
baseRatePerBlock
=
baseRatePerYear
/
blocksPerYear;
multiplierPerBlock
=
multiplierPerYear
/
blocksPerYear;
emit
NewInterestParams
(baseRatePerBlock, multiplierPerBlock);
}
/**
* @notice Calculates the utilization rate of the market: `borrows / (cash + borrows - reserves)`
* @param cash The amount of cash in the market
* @param borrows The amount of borrows in the market
* @param reserves The amount of reserves in the market (currently unused)
* @return The utilization rate as a mantissa between [0, BASE]
*/
function
utilizationRate
(
uint
cash
,
uint
borrows
,
uint
reserves
)
public
pure
returns
(
uint
) {
// Utilization rate is 0 when there are no borrows
if
(borrows
==
0
) {
return
0
;
}
return
borrows
*
BASE
/
(cash
+
borrows
-
reserves);
}
/**
* @notice Calculates the current borrow rate per block, with the error code expected by the market
* @param cash The amount of cash in the market
* @param borrows The amount of borrows in the market
* @param reserves The amount of reserves in the market
* @return The borrow rate percentage per block as a mantissa (scaled by BASE)
*/
function
getBorrowRate
(
uint
cash
,
uint
borrows
,
uint
reserves
)
override
public
view
returns
(
uint
) {
uint
ur
=
utilizationRate
(cash, borrows, reserves);
return
(ur
*
multiplierPerBlock
/
BASE)
+
baseRatePerBlock;
}
/**
* @notice Calculates the current supply rate per block
* @param cash The amount of cash in the market
* @param borrows The amount of borrows in the market
* @param reserves The amount of reserves in the market
* @param reserveFactorMantissa The current reserve factor for the market
* @return The supply rate percentage per block as a mantissa (scaled by BASE)
*/
function
getSupplyRate
(
uint
cash
,
uint
borrows
,
uint
reserves
,
uint
reserveFactorMantissa
)
override
public
view
returns
(
uint
) {
uint
oneMinusReserveFactor
=
BASE
-
reserveFactorMantissa;
uint
borrowRate
=
getBorrowRate
(cash, borrows, reserves);
uint
rateToPool
=
borrowRate
*
oneMinusReserveFactor
/
BASE;
return
utilizationRate
(cash, borrows, reserves)
*
rateToPool
/
BASE;
}
}
You can’t perform that action at this time.