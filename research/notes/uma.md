---
title: UMA
id: uma
tags:
- oracle
created: '2026-10-24T10:55:15.892615Z'
source: https://uma.xyz/
source_domain: uma.xyz
fetched_at: '2026-10-24T10:55:15.891891Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

UMA
No active votes
No votes
More details
A decentralized
truth
machine
UMA' s optimistic oracle (OO) can record any verifiable truth or data onto a blockchain.
How
UMA
works
The Optimistic Oracle verifies data in stages
0
1
Statement
A statement is proposed as true
A natural-language statement is submitted along with a bond. The bond acts as a bounty for anyone to dispute it if they have evidence to the contrary.
0
2
Challenge period
Most statements go undisputed
Anyone can propose an answer to a data request, and it is accepted as true if it is not disputed during the challenge period.
0
3
Dispute
Anyone can dispute a statement
Each statement submitted for validation is an opportunity for anyone to earn a reward by disputing it
      successfully. As the game theory would predict, disputes are rare in practice because the incentives are
      always to be honest. That makes the OO “optimistic”.
0
4
Voting
Tokenholders vote on disputes and earn rewards
The UMA token provides economic guarantees to the Optimistic Oracle. The community of tokenholders provide
      the human component, as voters, for the OO's final resolution on disputes or queries. Those who vote
      with the majority earn rewards.
Participate as a
Voter
Stake, vote & earn up to
16
% APR
Stake
Stake your $UMA to help secure UMA's Optimistic Oracle.
Vote
Token holders who vote correctly and consistently earn higher APYs.
Earn
Successful voters will gradually own a higher percentage of the protocol than unsuccessful or inactive
      voters.
Launch voter app
Participate as a
Builder
Launch products with the
as your backbone
Prediction Markets
Predict
Insurance
Insure
Cross-Chain Communication
Bridge
Real World Assets
RWA
Prediction Markets
The OO can validate natural-language statements and answer questions about real-world events.
This includes arbitrary questions about weather, sports, elections, markets or anything universally verifiable.
Real question used by
Polymarket
“Did the Chiefs beat the Eagles in the 2022-2023 NFL Superbowl?”
```
pragma solidity ^0.8.14;

contract OO_GettingStarted {
  bytes32 identifier = bytes32 ("YES_OR_NO_QUERY");
  bytes ancillaryData =

    bytes("Q: Did the Chiefs beat the Eagles in the 2022-2023 NFL Superbowl? A:1 for yes. 0 for no.");

  uint256 requestTime = 0;
  function requestPrice() public {
    requestTime = block.timestamp;
    IERC20 bondCurrency = IERC20(0xB4FBF271143F4FBf7B91A5ded31805e42b2208d6);
    uint256 reward = 0;
```
Build your first smart contract with UMA
Projects built with the OO
Across
Polymarket
Story Protocol
Rated
Sherlock
Supported by the Risk Labs Foundation
Risk Labs is the foundation and team behind UMA. Risk Labs' mission is to make global markets universally fair, accessible, secure and decentralized.
Careers
About