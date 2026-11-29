---
title: L1 FAQ | Avalanche Support
id: l1-faq-avalanche-support
tags:
- sidechain
created: '2026-10-24T11:20:23.684296Z'
source: https://support.avax.network/en/articles/6158840-l1-faq
source_domain: support.avax.network
fetched_at: '2026-10-24T11:20:23.683159Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

L1 FAQ | Avalanche Support
Skip to main content
L1 FAQ
Written by
Amanda
Updated over a week ago
General
NOTE:
Avalanche L1s were formerly referred to as Subnets.
What is an L1?
An
L1
, or subnetwork, is a dynamic set of
validators
working together to achieve
consensus
on the state of a set of blockchains. Each blockchain is validated by exactly one L1, however, an L1 can validate more than one
blockchain
. A node may be a member of arbitrarily many L1s. It manages its own membership and it may require that its constituent validators have certain properties. L1s are independent and don’t share execution thread, storage, or networking with other L1s or the
Primary Network
, effectively allowing the network to scale up easily while enabling lower latency, higher transactions per second (TPS), and lower transaction costs. They also share the benefits provided by the
Avalanche Protocol
such as low cost and time to finality.
Visual representation of how L1s reside in the Avalanche network
https://medium.com/@arikan/a-comparison-of-heterogeneous-blockchain-networks-4bf7ff2fe279
How much does it cost to start a L1?
To create the L1, it costs 1 AVAX. Initial fees are available here on the following
page
so you can determine the costs of starting your specific L1.
Does L1 traffic affect the main network traffic?
No. L1 have their own state and execution thread. So it does not share the processing,
TPS
, or networking with the
Primary Network
. Thus enabling lower latency, higher transactions per second (TPS), and lower transaction costs.
Can an L1 be private?
Yes, it is up to your team to decide. To achieve full privacy (as in, nobody can see the contents of the transactions being made), you will need to deploy a VM that enables such operations.
Can we stake on a L1?
Currently, staking is only available on the Primary Network. Any staking/rewards mechanism on the L1 must be handled by the L1 itself. L1 Validation Rewards is on the roadmap.
What VMs can you use to build your L1
?
You can use EVM or any other VM of your choosing. Currently, besides the EVM and AvalancheVM, we also have SpacesVm (key/value storage), BlobVM (binary storage), TimestampVM (a minimum viable VM), and others that are in development.
Where can I find information about existing L1?
Users can learn more about Avalanche L1s on the
Avalanche Explorer
or at the
Avalanche Builder Hub
.
Can I create an L1 for my specific use case
?
The answer is usually yes. Custom Virtual Machines are non-opinionated. This brings great flexibility to L1. There are a few interfaces and structures that a VM needs to implement for consensus requirements. Other than these, a Virtual Machine can be fully customized to provide any custom business logic.
What consensus mechanism does an L1 use? Avalanche or Snowman?
L1s can use either
Avalanche
or Snowman, which is the implementation of the Avalanche consensus protocol for linear chains. However, AvalancheGo only supports implementing custom chain-based VMs. So unless your L1 is using the AVM, it is going to be using Snowman.
Do L1s operate independently from the primary network?
L1s are independent of one another, therefore they do not share or follow the execution logic, fee regime, state, networking, and security requirements of the other L1s or the Primary network.
Validators
What is the minimum amount of validators an L1 requires
?
A minimum of 5
validators
is suggested. You can run a L1 with less (even one), but that is not recommended since your L1 will halt easily if one or more validators go offline. As a general rule, you should have as many validators as possible.
Do I need to create my own validators?
It depends if you have the resources to create your own validators. If not, you can incentivize existing validators to validate your L1.
Do validators also validate the Primary Network?
They can but are not required to. They have the option to validate both the L1 and the
Primary Network
(X, P, and C-Chain). It is up to the node operator to ensure the optimal health of the node. Note: Validators can also validate more than one L1 on top of the Primary Network.
Why should validators validate L1s?
This allows operators to be early adopters in new projects by validating them, thus reaping potential tokens and rewards from the L1 itself but also the growth of that L1 ecosystem. It also keeps a flow of new L1s and projects coming to the network in which you can participate from the ground up. Also, L1s need to incentivize the validators to join, so validators are expected to have direct benefits for providing their service to the L1.
Can we ask existing validators to meet certain requirements?
Yes, you can have your own specific requirements such as hardware or geographical, etc.
Transactions, Tokens, and Fees
Can L1s set their own gas prices
?
Yes, your L1 can be designed to do so.
How do we pay for transactions on our L1?
For the
Subnet-EVM
, transactions are paid for by the native token of the platform. You can define initial balances on your chain by setting its genesis to give whatever addresses you want an initial starting balance.
Only 1 token can be used for the network fee, and this cannot be split between multiple tokens.
Can we use any token on our L1?
Yes, you can choose to use any token as your native token.
Can L1s use different tokens for gas and staking?
Yes, for example, a L1 can require token A to be used to stake to be a validator on the L1, which will also be paid out to validators for validating the L1. While token B can be used as gas for transactions on the L1. Note that validators are always paid in the staking token.
What about cross-chain transactions?
Banff 5 (AvalancheGo v1.9.5) included
Avalanche® Warp Messaging
, which allows for cross-chain L1 transactions. To learn more about Avalanche® Warp Messaging, please check out
this Medium article
.
Can we make transactions free of charge on our L1?
While it is possible to allow transactions free of charge on your L1, this poses a serious Denial of Service risk. If users can freely and anonymously spam your chain with transactions it may cause legitimate users to run into high congestion and have a bad overall experience when interacting with your L1. For this reason, we recommend that you use non-zero fees in order to provide some spam prevention on your chain. If you use Subnet-EVM, there is already a dynamic fee algorithm so that the fees will be increased/decreased during periods of high/low network activity. If you feel strongly that you do not want users to pay for fees, it will require a well-thought-out alternative to prevent DoS attacks on your chain. While many have been proposed by various partners, we have found all of these proposed solutions have serious potential DoS vectors.
How is the native token of my L1 minted?
Since you can define your own VM, you can define whatever minting logic you want! You have complete control to create per block minting logic or otherwise to manipulate the EVM state however you see fit by creating a fork of
Subnet-EVM
. The simplest way to define some form of minting logic will be to set the Coinbase address that the Subnet-EVM will use such that all of the fees will be sent directly to that address allowing you to re-distribute these funds as you see fit.
You can define any minting logic that you want, you just have to dive into the Subnet-EVM to make the necessary modifications. If you have any ideas, we are happy to discuss and potentially even add first-class support for it within the
Subnet-EVM repo
if it’s something that many others might find useful as well. You can also make your L1 native token a variable cap token, and then you are able to mint the token whenever you want and how much you want.
Helpful Links
Developer Documentation
Discord
Support Articles
GitHub
L1s as a Scaling solution
A Comparison of Heterogeneous Blockchain Networks
For any additional questions, please view our other knowledge base articles or contact a support team member via the chat button. Examples are for illustrative purposes only.
Build on Avalanche
|
Explore L1s
|
Discover Avalanche
|
Avalanche Discord
Related Articles
What is the Platform Chain (P-Chain)?
What is an Avalanche L1?
Tokenomics FAQ
AvalancheGo: Durango
AvalancheGo: Fortuna
Did this answer your question?
Disappointed Reaction
😞
Neutral Reaction
😐
Smiley Reaction
😃