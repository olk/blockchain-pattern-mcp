---
title: protocol-v2/contracts/protocol/lendingpool/DefaultReserveInterestRateStrategy.sol
  at master · aave/protocol-v2 · GitHub
id: protocol-v2contractsprotocollendingpooldefaultreserveinterestratestrategysol-at
tags:
- interest-rate
created: '2026-10-24T10:25:11.335437Z'
source: https://github.com/aave/protocol-v2/blob/master/contracts/protocol/lendingpool/DefaultReserveInterestRateStrategy.sol
source_domain: github.com
fetched_at: '2026-10-24T10:25:11.334052Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

protocol-v2/contracts/protocol/lendingpool/DefaultReserveInterestRateStrategy.sol at master · aave/protocol-v2 · GitHub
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
This repository was archived by the owner on Dec 9, 2025. It is now read-only.
Files
Expand file tree
master
/
DefaultReserveInterestRateStrategy.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
260 lines (224 loc) · 9.58 KB
master
/
DefaultReserveInterestRateStrategy.sol
Copy path
Top
File metadata and controls
Code
Blame
260 lines (224 loc) · 9.58 KB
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
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
158
159
160
161
162
163
164
165
166
167
168
169
170
171
172
173
174
175
176
177
178
179
180
181
182
183
184
185
186
187
188
189
190
191
192
193
194
195
196
197
198
199
200
201
202
203
204
205
206
207
208
209
210
211
212
213
214
215
216
217
218
219
220
221
222
223
224
225
226
227
228
229
230
231
232
233
234
235
236
237
238
239
240
241
242
243
244
245
246
247
248
249
250
251
252
253
254
255
256
257
258
259
260
// SPDX-License-Identifier: agpl-3.0
pragma solidity
0.6.12
;
import
{SafeMath}
from
'
../../dependencies/openzeppelin/contracts/SafeMath.sol
'
;
import
{IReserveInterestRateStrategy}
from
'
../../interfaces/IReserveInterestRateStrategy.sol
'
;
import
{WadRayMath}
from
'
../libraries/math/WadRayMath.sol
'
;
import
{PercentageMath}
from
'
../libraries/math/PercentageMath.sol
'
;
import
{ILendingPoolAddressesProvider}
from
'
../../interfaces/ILendingPoolAddressesProvider.sol
'
;
import
{ILendingRateOracle}
from
'
../../interfaces/ILendingRateOracle.sol
'
;
import
{
IERC20
}
from
'
../../dependencies/openzeppelin/contracts/IERC20.sol
'
;
/**
* @title DefaultReserveInterestRateStrategy contract
* @notice Implements the calculation of the interest rates depending on the reserve state
* @dev The model of interest rate is based on 2 slopes, one before the `OPTIMAL_UTILIZATION_RATE`
* point of utilization and another from that one to 100%
* - An instance of this same contract, can't be used across different Aave markets, due to the caching
*   of the LendingPoolAddressesProvider
* @author Aave
**/
contract
DefaultReserveInterestRateStrategy
is
IReserveInterestRateStrategy
{
using
WadRayMath
for
uint256
;
using
SafeMath
for
uint256
;
using
PercentageMath
for
uint256
;
/**
* @dev this constant represents the utilization rate at which the pool aims to obtain most competitive borrow rates.
* Expressed in ray
**/
uint256
public
immutable
OPTIMAL_UTILIZATION_RATE;
/**
* @dev This constant represents the excess utilization rate above the optimal. It's always equal to
* 1-optimal utilization rate. Added as a constant here for gas optimizations.
* Expressed in ray
**/
uint256
public
immutable
EXCESS_UTILIZATION_RATE;
ILendingPoolAddressesProvider
public
immutable
addressesProvider;
// Base variable borrow rate when Utilization rate = 0. Expressed in ray
uint256
internal
immutable
_baseVariableBorrowRate;
// Slope of the variable interest curve when utilization rate > 0 and <= OPTIMAL_UTILIZATION_RATE. Expressed in ray
uint256
internal
immutable
_variableRateSlope1;
// Slope of the variable interest curve when utilization rate > OPTIMAL_UTILIZATION_RATE. Expressed in ray
uint256
internal
immutable
_variableRateSlope2;
// Slope of the stable interest curve when utilization rate > 0 and <= OPTIMAL_UTILIZATION_RATE. Expressed in ray
uint256
internal
immutable
_stableRateSlope1;
// Slope of the stable interest curve when utilization rate > OPTIMAL_UTILIZATION_RATE. Expressed in ray
uint256
internal
immutable
_stableRateSlope2;
constructor
(
ILendingPoolAddressesProvider
provider
,
uint256
optimalUtilizationRate
,
uint256
baseVariableBorrowRate
,
uint256
variableRateSlope1
,
uint256
variableRateSlope2
,
uint256
stableRateSlope1
,
uint256
stableRateSlope2
)
public
{
OPTIMAL_UTILIZATION_RATE
=
optimalUtilizationRate;
EXCESS_UTILIZATION_RATE
=
WadRayMath.
ray
().
sub
(optimalUtilizationRate);
addressesProvider
=
provider;
_baseVariableBorrowRate
=
baseVariableBorrowRate;
_variableRateSlope1
=
variableRateSlope1;
_variableRateSlope2
=
variableRateSlope2;
_stableRateSlope1
=
stableRateSlope1;
_stableRateSlope2
=
stableRateSlope2;
}
function
variableRateSlope1
()
external
view
returns
(
uint256
) {
return
_variableRateSlope1;
}
function
variableRateSlope2
()
external
view
returns
(
uint256
) {
return
_variableRateSlope2;
}
function
stableRateSlope1
()
external
view
returns
(
uint256
) {
return
_stableRateSlope1;
}
function
stableRateSlope2
()
external
view
returns
(
uint256
) {
return
_stableRateSlope2;
}
function
baseVariableBorrowRate
()
external
view
override
returns
(
uint256
) {
return
_baseVariableBorrowRate;
}
function
getMaxVariableBorrowRate
()
external
view
override
returns
(
uint256
) {
return
_baseVariableBorrowRate.
add
(_variableRateSlope1).
add
(_variableRateSlope2);
}
/**
* @dev Calculates the interest rates depending on the reserve's state and configurations
* @param reserve The address of the reserve
* @param liquidityAdded The liquidity added during the operation
* @param liquidityTaken The liquidity taken during the operation
* @param totalStableDebt The total borrowed from the reserve a stable rate
* @param totalVariableDebt The total borrowed from the reserve at a variable rate
* @param averageStableBorrowRate The weighted average of all the stable rate loans
* @param reserveFactor The reserve portion of the interest that goes to the treasury of the market
* @return The liquidity rate, the stable borrow rate and the variable borrow rate
**/
function
calculateInterestRates
(
address
reserve
,
address
aToken
,
uint256
liquidityAdded
,
uint256
liquidityTaken
,
uint256
totalStableDebt
,
uint256
totalVariableDebt
,
uint256
averageStableBorrowRate
,
uint256
reserveFactor
)
external
view
override
returns
(
uint256
,
uint256
,
uint256
)
{
uint256
availableLiquidity
=
IERC20
(reserve).
balanceOf
(aToken);
//avoid stack too deep
availableLiquidity
=
availableLiquidity.
add
(liquidityAdded).
sub
(liquidityTaken);
return
calculateInterestRates
(
reserve,
availableLiquidity,
totalStableDebt,
totalVariableDebt,
averageStableBorrowRate,
reserveFactor
);
}
struct
CalcInterestRatesLocalVars
{
uint256
totalDebt;
uint256
currentVariableBorrowRate;
uint256
currentStableBorrowRate;
uint256
currentLiquidityRate;
uint256
utilizationRate;
}
/**
* @dev Calculates the interest rates depending on the reserve's state and configurations.
* NOTE This function is kept for compatibility with the previous DefaultInterestRateStrategy interface.
* New protocol implementation uses the new calculateInterestRates() interface
* @param reserve The address of the reserve
* @param availableLiquidity The liquidity available in the corresponding aToken
* @param totalStableDebt The total borrowed from the reserve a stable rate
* @param totalVariableDebt The total borrowed from the reserve at a variable rate
* @param averageStableBorrowRate The weighted average of all the stable rate loans
* @param reserveFactor The reserve portion of the interest that goes to the treasury of the market
* @return The liquidity rate, the stable borrow rate and the variable borrow rate
**/
function
calculateInterestRates
(
address
reserve
,
uint256
availableLiquidity
,
uint256
totalStableDebt
,
uint256
totalVariableDebt
,
uint256
averageStableBorrowRate
,
uint256
reserveFactor
)
public
view
override
returns
(
uint256
,
uint256
,
uint256
)
{
CalcInterestRatesLocalVars
memory
vars;
vars.totalDebt
=
totalStableDebt.
add
(totalVariableDebt);
vars.currentVariableBorrowRate
=
0
;
vars.currentStableBorrowRate
=
0
;
vars.currentLiquidityRate
=
0
;
vars.utilizationRate
=
vars.totalDebt
==
0
?
0
:
vars.totalDebt.
rayDiv
(availableLiquidity.
add
(vars.totalDebt));
vars.currentStableBorrowRate
=
ILendingRateOracle
(addressesProvider.
getLendingRateOracle
())
.
getMarketBorrowRate
(reserve);
if
(vars.utilizationRate
>
OPTIMAL_UTILIZATION_RATE) {
uint256
excessUtilizationRateRatio
=
vars.utilizationRate.
sub
(OPTIMAL_UTILIZATION_RATE).
rayDiv
(EXCESS_UTILIZATION_RATE);
vars.currentStableBorrowRate
=
vars.currentStableBorrowRate.
add
(_stableRateSlope1).
add
(
_stableRateSlope2.
rayMul
(excessUtilizationRateRatio)
);
vars.currentVariableBorrowRate
=
_baseVariableBorrowRate.
add
(_variableRateSlope1).
add
(
_variableRateSlope2.
rayMul
(excessUtilizationRateRatio)
);
}
else
{
vars.currentStableBorrowRate
=
vars.currentStableBorrowRate.
add
(
_stableRateSlope1.
rayMul
(vars.utilizationRate.
rayDiv
(OPTIMAL_UTILIZATION_RATE))
);
vars.currentVariableBorrowRate
=
_baseVariableBorrowRate.
add
(
vars.utilizationRate.
rayMul
(_variableRateSlope1).
rayDiv
(OPTIMAL_UTILIZATION_RATE)
);
}
vars.currentLiquidityRate
=
_getOverallBorrowRate
(
totalStableDebt,
totalVariableDebt,
vars
.currentVariableBorrowRate,
averageStableBorrowRate
)
.
rayMul
(vars.utilizationRate)
.
percentMul
(PercentageMath.PERCENTAGE_FACTOR.
sub
(reserveFactor));
return
(
vars.currentLiquidityRate,
vars.currentStableBorrowRate,
vars.currentVariableBorrowRate
);
}
/**
* @dev Calculates the overall borrow rate as the weighted average between the total variable debt and total stable debt
* @param totalStableDebt The total borrowed from the reserve a stable rate
* @param totalVariableDebt The total borrowed from the reserve at a variable rate
* @param currentVariableBorrowRate The current variable borrow rate of the reserve
* @param currentAverageStableBorrowRate The current weighted average of all the stable rate loans
* @return The weighted averaged borrow rate
**/
function
_getOverallBorrowRate
(
uint256
totalStableDebt
,
uint256
totalVariableDebt
,
uint256
currentVariableBorrowRate
,
uint256
currentAverageStableBorrowRate
)
internal
pure
returns
(
uint256
) {
uint256
totalDebt
=
totalStableDebt.
add
(totalVariableDebt);
if
(totalDebt
==
0
)
return
0
;
uint256
weightedVariableRate
=
totalVariableDebt.
wadToRay
().
rayMul
(currentVariableBorrowRate);
uint256
weightedStableRate
=
totalStableDebt.
wadToRay
().
rayMul
(currentAverageStableBorrowRate);
uint256
overallBorrowRate
=
weightedVariableRate.
add
(weightedStableRate).
rayDiv
(totalDebt.
wadToRay
());
return
overallBorrowRate;
}
}
You can’t perform that action at this time.