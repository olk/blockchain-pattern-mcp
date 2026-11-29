---
title: 'Pull over push · ethereum/ethereum-org-website · Discussion #10599 · GitHub'
id: pull-over-push-ethereumethereum-org-website-discussion-10599-github
tags:
- pull-over-push
created: '2026-10-24T11:01:32.819953Z'
source: https://github.com/ethereum/ethereum-org-website/discussions/10599
source_domain: github.com
fetched_at: '2026-10-24T11:01:32.818988Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

Pull over push · ethereum/ethereum-org-website · Discussion #10599 · GitHub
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
Pull over push
#10599
Unanswered
6be709c0
asked this question in
Q&A
Pull over push
#10599
6be709c0
Jul 2, 2023
·
2 comments
Return to top
Discussion options
Uh oh!
There was an error while loading.
Please reload this page
.
Quote reply
6be709c0
Jul 2, 2023
Hi,
I would like to know if pull over push is still a thing in Ethereum security on Layer 1 and 2.
As per an article from
openzeppelin
in 2016 >
Every Ether transfer implies potential execution. The receiving address can implement a
Fallback function
that can throw an error. Thus, we should never trust that a send call will execute without error. A solution: our contracts should
favor pull over push for payments
.
Which redirect to an old ethereum wiki, I can't find any information on the new wiki about pull over push and I am wondering if it's because there's a new way today or is it named differently ?
6
You must be logged in to vote
🚀
1
All reactions
🚀
1
Replies:
2 comments
Comment options
Uh oh!
There was an error while loading.
Please reload this page
.
Quote reply
Scottie33Pippen
Jul 4, 2023
I'm interested, I'll take a look
2
You must be logged in to vote
🚀
1
All reactions
🚀
1
0 replies
Comment options
Uh oh!
There was an error while loading.
Please reload this page
.
Quote reply
sohailblockchain
Feb 21, 2026
Great question! Yes, the
Pull over Push pattern is absolutely still relevant
in Ethereum security for both Layer 1 and Layer 2 in 2024.
Why It's Still Important:
The pull over push pattern remains a critical security best practice because it:
Prevents Reentrancy Attacks
- By having users withdraw funds themselves
rather than the contract sending them, you eliminate reentrancy vulnerabilities
Avoids Denial of Service
- If one recipient's fallback function fails,
it won't block other users from receiving their funds
Gas Efficiency
- Users pay for their own withdrawal gas costs
Current Documentation:
The pattern is still documented in modern resources:
OpenZeppelin Contracts
(current version) still uses this pattern in their
`PullPayment.sol`
contract:
https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/security/PullPayment.sol
Consensys Smart Contract Best Practices
recommends this pattern:
https://consensys.github.io/smart-contract-best-practices/attacks/denial-of-service/#favor-pull-over-push-for-external-calls
Solidity Documentation
mentions it in security considerations
Layer 2 Relevance:
This pattern is equally important on Layer 2s (Optimism, Arbitrum, etc.) because:
Same security vulnerabilities exist
Gas considerations may differ but security principles remain
Smart contract execution model is the same
Example Pattern:
1
You must be logged in to vote
🚀
1
All reactions
🚀
1
0 replies
Sign up for free
to join this conversation on GitHub
.
    Already have an account?
Sign in to comment
Category
🙏
Q&A
Labels
None yet
3 participants
You can’t perform that action at this time.