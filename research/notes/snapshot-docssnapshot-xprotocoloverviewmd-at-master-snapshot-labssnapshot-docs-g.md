---
title: snapshot-docs/snapshot-x/protocol/overview.md at master · snapshot-labs/snapshot-docs
  · GitHub
id: snapshot-docssnapshot-xprotocoloverviewmd-at-master-snapshot-labssnapshot-docs-g
tags:
- snapshot
created: '2026-10-24T11:19:26.654165Z'
source: https://github.com/snapshot-labs/snapshot-docs/blob/master/snapshot-x/protocol/overview.md
source_domain: github.com
fetched_at: '2026-10-24T11:19:26.653082Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

snapshot-docs/snapshot-x/protocol/overview.md at master · snapshot-labs/snapshot-docs · GitHub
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
overview.md
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
57 lines (36 loc) · 4.56 KB
master
/
overview.md
Copy path
Top
File metadata and controls
Preview
Code
Blame
57 lines (36 loc) · 4.56 KB
Raw
Copy raw file
Download raw file
Outline
Edit and raw actions
Overview
Snapshot X's main contract is the
Space
contract. Proposals are created, votes are cast, and all of the proposal state is stored here. Beyond this however, the majority of the protocol functionality has been abstracted out of the Space contract.
These abstractions consist of:
Who can create a proposal
.
How users are authenticated
.
How the voting power is determined
.
How a proposal passes and how it's being executed
.
This approach allows a far higher degree of modularity and customisability than what would be possible if all of this logic was handled directly by the Space contract itself.
Creating a space on Snapshot X is
like creating a new character in a game
. First you need to select an armour to protect your character, then you need to decide on a weapon (spear, sword, bow). Finally, you need to choose a mount for your character to get him to travel from town to town faster.
With that analogy in mind, think about the
Space
contract like the character, and the
Authenticators
,
Proposal validation strategies
,
Voting strategies
,
and
Execution strategies
like the different add-ons you need to decide on. We refer to them collectively as
Snapshot X Modules
.
Let's go over those briefly:
Authenticators
Determine how the participants can be
authenticated
to create a proposal or cast a vote. In general this will be some kind of signature or transaction caller verification.
Proposal validation strategies
Determine how an author is validated to create a proposal. A common approach is checking that the author exceeds a certain threshold proposition power calculated through a set of strategies.
Voting strategies
Determine how the voting power is computed. Voting strategies are custom contracts that allow you to determine how you compute the voting power of each participant in the vote. Arbitrary logic can be implemented here to create complex and expressive governance mechanisms. The most common way of voting is voting with your tokens (1 token = 1 voting power, so if you have 100 tokens you get a total voting power of 100). This is a voting strategy. But you could imagine other voting strategies: for example, only give voting power to the owners of a specific NFT. Or maybe use a quadratic model, where users only get the square root of their token balance (to minimise the power of whales).
Execution strategies
Have two key roles:
1) Determine the
status
of a proposal at any time during its lifetime.
2) Determine
what should happen
once a proposal passes.
This latter role will generally consist of executing a set of transactions linked to the proposal. The strategy can control which contracts are authorised to execute the transactions or alternatively execute them directly itself.
This modularity allows anyone to extend the basic protocol to suit their requirements. We provide a set of pre-built and audited modules but
we invite you to write your own!
So what does the flow look like?
The full usage flow looks like this:
A DAO deploys a
Space
contract and defines space settings along with a set of authenticators, voting strategies, and a proposal validation strategy.
A user can create a
proposal
in the
Space
via a whitelisted authenticator. The proposal validation strategy is queried to check that the user is eligible to create the proposal.
To create a proposal, the proposer has to specify an execution strategy contract along with an execution payload that will contain the encoded set of transactions inside the proposal.
Users can vote on the proposal by authenticating through one of the whitelisted authenticator contracts.
Once the voting period has ended, anyone can execute the proposal permissionlessly. This will forward the execution payload to the execution strategy and execute the transactions included.
The below diagram showcases an example of how the contracts that make up Snapshot X fit together along with various actions users can take to create proposals, vote, execute proposals, and update settings.
{% embed url="
https://whimsical.com/snapshot-x-evm-on-chain-architecture-M3d8bU1V2Z7r6kbVUM9g2w
" %}
{% hint style="info" %}
If you are planning to integrate Snapshot X into your own product, head to
SX.js
section to learn about our SDK.
{% endhint %}
You can’t perform that action at this time.