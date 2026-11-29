---
title: MasterChef accSushiPerShare - Smart Contracts - OpenZeppelin Forum
id: masterchef-accsushipershare-smart-contracts-openzeppelin-forum
tags:
- staking
created: '2026-10-24T11:22:49.477063Z'
source: https://forum.openzeppelin.com/t/masterchef-accsushipershare/24490
source_domain: forum.openzeppelin.com
fetched_at: '2026-10-24T11:22:49.476227Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

MasterChef accSushiPerShare - Smart Contracts - OpenZeppelin Forum
MasterChef accSushiPerShare
Smart Contracts
LukeSamkharadze
February 11, 2022,  1:11pm
1
Hi guys, I was just reviewing MasterChef contract from SushiSwap and had this question.
Here is the contract
https://github.com/sushiswap/sushiswap/blob/canary/contracts/MasterChef.sol
In the lot of places they do multiplication and division by
`1e12`
, but couldn't understand why. Couldn't even understand the concept of
`accSushiPerShare`
variable
For example in the
`updatePool`
function
```
pool.accSushiPerShare = pool.accSushiPerShare.add(
    sushiReward.mul(1e12).div(lpSupply)
);
```
Related topics
Topic
Replies
Views
Activity
Calculating Rewards
Smart Contracts
4
667
March 30, 2022
How to call Add Function Method in Masterchef Contract
Support
11
1538
April 5, 2021
How to use UNI-V2 token rather than sushi LP token to stake and what is _pid inside Masterchef.sol file from sushi swap?
Review Wanted
12
2381
February 28, 2022
Doubt about masterchef rewards and devaddr transfer on contracts
Contracts
1
704
June 29, 2021
My Contact is not Reflecting Dividends
Smart Contracts
1
595
August 1, 2023