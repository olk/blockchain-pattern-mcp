---
title: compound-protocol/contracts/BaseJumpRateModelV2.sol at master · compound-finance/compound-protocol
  · GitHub
id: compound-protocolcontractsbasejumpratemodelv2sol-at-master-compound-financecompo
tags:
- interest-rate
created: '2026-10-24T10:26:21.917930Z'
source: https://github.com/compound-finance/compound-protocol/blob/master/contracts/BaseJumpRateModelV2.sol
source_domain: github.com
fetched_at: '2026-10-24T10:26:21.916773Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

compound-protocol/contracts/BaseJumpRateModelV2.sol at master · compound-finance/compound-protocol · GitHub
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
BaseJumpRateModelV2.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
138 lines (118 loc) · 6.27 KB
master
/
BaseJumpRateModelV2.sol
Copy path
Top
File metadata and controls
Code
Blame
138 lines (118 loc) · 6.27 KB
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
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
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
* @title Logic for Compound's JumpRateModel Contract V2.
* @author Compound (modified by Dharma Labs, refactored by Arr00)
* @notice Version 2 modifies Version 1 by enabling updateable parameters.
*/
abstract
contract
BaseJumpRateModelV2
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
,
uint
jumpMultiplierPerBlock
,
uint
kink
);
uint256
private constant
BASE
=
1e18
;
/**
* @notice The address of the owner, i.e. the Timelock contract, which can update parameters directly
*/
address
public
owner;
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
* @notice The multiplierPerBlock after hitting a specified utilization point
*/
uint
public
jumpMultiplierPerBlock;
/**
* @notice The utilization point at which the jump multiplier is applied
*/
uint
public
kink;
/**
* @notice Construct an interest rate model
* @param baseRatePerYear The approximate target base APR, as a mantissa (scaled by BASE)
* @param multiplierPerYear The rate of increase in interest rate wrt utilization (scaled by BASE)
* @param jumpMultiplierPerYear The multiplierPerBlock after hitting a specified utilization point
* @param kink_ The utilization point at which the jump multiplier is applied
* @param owner_ The address of the owner, i.e. the Timelock contract (which has the ability to update parameters directly)
*/
constructor
(
uint
baseRatePerYear
,
uint
multiplierPerYear
,
uint
jumpMultiplierPerYear
,
uint
kink_
,
address
owner_
)
internal
{
owner
=
owner_;
updateJumpRateModelInternal
(baseRatePerYear,  multiplierPerYear, jumpMultiplierPerYear, kink_);
}
/**
* @notice Update the parameters of the interest rate model (only callable by owner, i.e. Timelock)
* @param baseRatePerYear The approximate target base APR, as a mantissa (scaled by BASE)
* @param multiplierPerYear The rate of increase in interest rate wrt utilization (scaled by BASE)
* @param jumpMultiplierPerYear The multiplierPerBlock after hitting a specified utilization point
* @param kink_ The utilization point at which the jump multiplier is applied
*/
function
updateJumpRateModel
(
uint
baseRatePerYear
,
uint
multiplierPerYear
,
uint
jumpMultiplierPerYear
,
uint
kink_
)
virtual
external
{
require
(
msg
.
sender
==
owner,
"
only the owner may call this function.
"
);
updateJumpRateModelInternal
(baseRatePerYear, multiplierPerYear, jumpMultiplierPerYear, kink_);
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
getBorrowRateInternal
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
internal
view
returns
(
uint
) {
uint
util
=
utilizationRate
(cash, borrows, reserves);
if
(util
<=
kink) {
return
((util
*
multiplierPerBlock)
/
BASE)
+
baseRatePerBlock;
}
else
{
uint
normalRate
=
((kink
*
multiplierPerBlock)
/
BASE)
+
baseRatePerBlock;
uint
excessUtil
=
util
-
kink;
return
((excessUtil
*
jumpMultiplierPerBlock)
/
BASE)
+
normalRate;
}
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
virtual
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
getBorrowRateInternal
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
/**
* @notice Internal function to update the parameters of the interest rate model
* @param baseRatePerYear The approximate target base APR, as a mantissa (scaled by BASE)
* @param multiplierPerYear The rate of increase in interest rate wrt utilization (scaled by BASE)
* @param jumpMultiplierPerYear The multiplierPerBlock after hitting a specified utilization point
* @param kink_ The utilization point at which the jump multiplier is applied
*/
function
updateJumpRateModelInternal
(
uint
baseRatePerYear
,
uint
multiplierPerYear
,
uint
jumpMultiplierPerYear
,
uint
kink_
)
internal
{
baseRatePerBlock
=
baseRatePerYear
/
blocksPerYear;
multiplierPerBlock
=
(multiplierPerYear
*
BASE)
/
(blocksPerYear
*
kink_);
jumpMultiplierPerBlock
=
jumpMultiplierPerYear
/
blocksPerYear;
kink
=
kink_;
emit
NewInterestParams
(baseRatePerBlock, multiplierPerBlock, jumpMultiplierPerBlock, kink);
}
}
You can’t perform that action at this time.