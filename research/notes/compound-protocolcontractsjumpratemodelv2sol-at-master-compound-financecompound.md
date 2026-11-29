---
title: compound-protocol/contracts/JumpRateModelV2.sol at master · compound-finance/compound-protocol
  · GitHub
id: compound-protocolcontractsjumpratemodelv2sol-at-master-compound-financecompound
tags:
- interest-rate
created: '2026-10-24T10:25:12.664666Z'
source: https://github.com/compound-finance/compound-protocol/blob/master/contracts/JumpRateModelV2.sol
source_domain: github.com
fetched_at: '2026-10-24T10:25:12.663229Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

compound-protocol/contracts/JumpRateModelV2.sol at master · compound-finance/compound-protocol · GitHub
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
JumpRateModelV2.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
29 lines (23 loc) · 1.04 KB
master
/
JumpRateModelV2.sol
Copy path
Top
File metadata and controls
Code
Blame
29 lines (23 loc) · 1.04 KB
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
// SPDX-License-Identifier: BSD-3-Clause
pragma solidity
^
0.8.10
;
import
"
./BaseJumpRateModelV2.sol
"
;
import
"
./InterestRateModel.sol
"
;
/**
* @title Compound's JumpRateModel Contract V2 for V2 cTokens
* @author Arr00
* @notice Supports only for V2 cTokens
*/
contract
JumpRateModelV2
is
InterestRateModel
,
BaseJumpRateModelV2
{
/**
* @notice Calculates the current borrow rate per block
* @param cash The amount of cash in the market
* @param borrows The amount of borrows in the market
* @param reserves The amount of reserves in the market
* @return The borrow rate percentage per block as a mantissa (scaled by 1e18)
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
external
view
returns
(
uint
) {
return
getBorrowRateInternal
(cash, borrows, reserves);
}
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
BaseJumpRateModelV2
(baseRatePerYear,multiplierPerYear,jumpMultiplierPerYear,kink_,owner_)
public
{}
}
You can’t perform that action at this time.