---
title: FAQ | AVS Book
id: faq-avs-book
tags:
- liquid-restaking
created: '2026-10-24T10:32:42.661146Z'
source: https://eigenlabs.gitbook.io/avs-book/build/faq
source_domain: eigenlabs.gitbook.io
fetched_at: '2026-10-24T10:32:42.659690Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

FAQ | AVS Book
For the complete documentation index, see
llms.txt
. This page is also available as
Markdown
.
Is the unbonding period fixed for all operator/avs pairs? What is it set at?
The unbonding period is not fixed for all operator/AVS pairs. For Liquid Staking Tokens (LSTs), the unbonding period is 7 days, while for EIGEN, it is 24 days. The primary enforcement mechanism for unbonding is the withdrawal delay. The process is similar to LSTs for partial withdrawals: after proving the partial withdrawal, the funds go through the withdrawal delay router and undergo a 7-day unbonding period before completion. The unbonding period for full withdrawals is also seven days, but it starts when the unbonding is queued rather than proven. This allows you to queue the unbonding to begin the 7-day period, exit from the beacon chain at any point, and eventually prove the full withdrawal to access the funds..
What’s the refresh interval on the stakers web app to display a newly registered operator to EigenLayer?
The refresh interval on the stakers web app to display a newly registered operator to EigenLayer is 10 minutes. This means that once an operator is registered, it may take up to 10 minutes for the web app to update and reflect the new registration.
How can I know which operators are registered to an AVS?
To determine which operators are registered to an AVS, you can utilize the IndexRegistry contract, which maintains a record of all registered operators. The OperatorStateRetriever contract interacts with the IndexRegistry to fetch and display the state of these operators, including their registration status with the AVS. By querying the IndexRegistry through the OperatorStateRetriever, you can obtain a comprehensive list of all registered operators to the AVS.
Is there any function that does something like getOperatorStrategies(operator)?
Yes, there is a function named getOperatorRestakedStrategies in the ServiceManagerBase.sol file that retrieves the list of strategies an operator has restaked on the AVS.
Can we get the stakes historically by block number for an operator? Something like getOperatorShares(operator,strategies, blockNumber) would work.
No, you cannot directly retrieve historical stakes by block number on-chain using a function like getOperatorShares(operator, strategies, block number). On-chain data retrieval is limited to the current state, and historical data is not accessible directly. However, you can obtain this information off-chain using indexing services or tools that track and store historical blockchain data. These off-chain solutions can provide the historical stakes for an operator by block number.
Do we need any or all of the contracts in the middleware repo?
No, you do not need all the contracts in the middleware repository. By deploying only the necessary contracts, you can reduce the number of contracts to manage, avoid deploying unused or poorly understood contracts, and eliminate unused logic flows. This streamlined approach ensures that only the essential parts of the AVS contracts, as seen in the
https://github.com/Layr-Labs/eigenlayer-middleware/blob/m2-mainnet-fixes/src/ServiceManagerBase.sol
file, are deployed and integrated with EigenLayer, enhancing security and maintainability.
What's the difference between the delegateTo() function in DelegationManager.sol and depositIntoStrategy() function in StrategyManager.sol?
The delegateTo() function in DelegationManager.sol is used to delegate your voting power or stake to a specific operator, effectively binding your choice of operator. Once you have delegated to an operator, any subsequent deposits of tokens into various strategies are automatically delegated to the chosen operator. On the other hand, the depositIntoStrategy() function in StrategyManager.sol is used to deposit tokens into a specific strategy. This function handles the transfer and allocation of tokens into the strategy, converting the deposited amount into strategy shares using the Strategy.underlyingToShares(amt) method. This conversion ensures that the deposited tokens are appropriately accounted for within the strategy's framework. Therefore, while delegateTo() sets up the delegation relationship, depositIntoStrategy() manages the actual token deposits into strategies under the established delegation.
In interacting with the stETHStrategy, the underlying token deposits do not match 1:1 with strategy shares. Is this because stETH is a rebalancing token?
Yes, the discrepancy between underlying token deposits and strategy shares when interacting with the stETHStrategy is due to stETH's rebalancing nature. As a rebalancing token, stETH undergoes periodic adjustments, where the amount of stETH per share increases over time, reflecting the accrued staking rewards. This rebalancing mechanism ensures that the value of stETH holdings grows, which is why the deposits do not match 1:1 with the strategy shares.
What “unit” are these shares in? How much “restaked ETH” does a share in the stETH strategy represent?
Shares are a unit themselves but they essentially represent a piece of all the stETH in the stETH Strategy contract. The total amount changes due to deposits/withdrawals/rebases, but in general the amount of stETH per share should remain the same except when it increases due to stETH rebasing
Can AVSs programmatically select LSTs?
Yes, AVSs can programmatically select LSTs by defining quorums consisting of specific strategy sets and weightings. Even if operators have different LST delegations, they can receive delegations into any strategy and gate the delegations they receive. Operators register for AVS/quorum pairs, and AVSs weigh each operator in a given quorum based on the weights assigned to each strategy within that quorum, distributing payments accordingly.
Is there a smart contract function that returns the list of restakers for an operator?
No, there is no smart contract function that directly returns the list of restakers given an operator address. Instead, you can use the Delegate events to get the mapping of restakers. This approach involves listening to the emitted Delegate events to track which addresses have restaked with a particular operator.
How can an AVS enforce deregistration doesn’t happen before a committed number of blocks served by an operator?
To enforce the rule that an operator cannot deregister before serving a committed number of blocks, you can modify the RegistryCoordinator contract. When an operator registers to any set of quorums, the block number at which they registered is recorded.
What are some recommended authentication solutions for managing AVS contracts, including deployment, proxy updates, and system parameter adjustments? Are there any common solutions that other AVS and EL teams have successfully implemented?
For managing AVS contracts, including deployment, proxy updates, and system parameter adjustments, we recommend using multi-signature wallets (multisigs) and role-based access control. These solutions are commonly implemented by other AVS and EL teams to ensure secure and efficient contract management.
Do you have recommendations on firms for auditing our middleware and operator clients?
For recommendations on firms to audit your middleware and operator clients, please contact us directly or review the published audits in our and AVS teams' repositories to see our current partners.
How does slashing work for services on non-Ethereum chains? How can we implement slashing for minority answers when the signature is verified on a different chain?
Slashing on non-Ethereum chains involves penalizing nodes or validators for malicious or incorrect behavior, similar to Ethereum. To implement slashing for minority answers when the signature is verified on a different chain, you would need a cross-chain communication mechanism. However, this is a complex process and not something we are actively supporting.
How do rewards work for tokens only on non-Ethereum chains?
To use tokens from non-Ethereum chains as reward tokens on Ethereum, they must have a bridged representation on Ethereum. This involves creating a token contract on Ethereum representing the tokens from the other chain. The process typically includes deploying a bridge contract that locks the original tokens on the source chain and mints equivalent tokens on Ethereum.
After an operator registers with EL, deposits assets into a registered strategy, and registers in an AVS with a quorum, does calling deregisterOperator in Registry Coordinator mean they have no binding to our AVS? If so, what is the idiomatic way to implement delayed deregistration, ensuring an operator is obliged to perform for a specified number of blocks before they can deregister, ideally without modifying the middleware or Registry Coordinator?
Yes, calling deregisterOperator in the RegistryCoordinator means the operator will no longer be bound to the AVS. To implement delayed deregistration, you can introduce a cooldown period that ensures the operator must perform for a specified number of blocks before they can deregister.
What is the best way to check if an operator is registered in our AVS? Should we use OperatorId or Ethereum address?
To check if an operator is registered in your AVS, it is best to use the operator's Ethereum address. This approach is more straightforward and aligns with the existing functions in your codebase, such as getOperatorId and getOperatorStatus, which use the operator's address to fetch relevant information.
Do different staking assets (stETH, solo-staked ETH, rETH, etc.) have a common denomination in the contract? Do you recommend trying to discriminate between these collaterals?
No, different staking assets like stETH, solo-staked ETH, and rETH do not have a common denomination in the contract. Each is represented as shares, but the value of a share can vary between strategies depending on the liquid staking token (LST). Therefore, it is recommended that you weigh these collaterals at your discretion.
Can you make changes to ServiceManager?
You can modify and add to the ServiceManager to meet your business requirements. You need to adhere to the interface. Base contracts are provided as examples and points.
Can you permit operators in an AVS?
Yes, you can permission operators in an AVS by modifying the RegistryCoordinator to include this functionality. This involves adding methods to permit and revoke operators, ensuring only allowlisted operators can register. You can refer to the ECDSAStakeRegistryPermissioned contract for an example of implementing allowlisting and revoking operators. Specifically, you must add mappings and functions to manage the allowlist and integrate these checks into the operator registration process.
Can you let only a specific operator do the task instead of everyone?
Yes, you can restrict certain tasks to specific operators if this is a feature requirement of your AVS design.
What are the main contract interactions needed for an AVS?
The main contract interactions required are with the AVSDirectory and the DelegationManager. The AVSDirectory handles the registration and deregistration of operators with the AVS, ensuring that operators are adequately tracked and managed. The DelegationManager oversees delegating staker assets to operators, facilitating the restaking process. Essential contracts that need to be implemented using the middleware contracts include the ServiceManager, which coordinates interactions between the AVS and EigenLayer, and the StakeRegistry, which tracks operator registrations and stake.
How can we deploy to Holesky and mainnet? Currently, most of our examples use a Docker script with some JSON state on a local testnet (anvil) instead of actually deploying the contracts with Foundry.
To deploy to Holesky and mainnet, you can follow the deployment scripts provided in the Incredible Squaring AVS repository. These scripts are designed to handle the deployment process using Foundry and include configurations for both Holesky and mainnet environments.
Are low-latency systems on EigenLayer restricted to the time needed to post to EigenLayer? Can you explain how optimistic systems built on EigenLayer can help improve performance?
Building low-latency systems on EigenLayer can be optimized beyond the inherent latency of posting to EigenLayer itself. While the base latency is tied to the time required for transactions to be confirmed on the Ethereum network, developers can implement optimistic systems to enhance performance. Optimistic systems allow operations to proceed under the assumption of success, with final validation occurring asynchronously.
Previous
BLS Signatures
Next
Technical Support & Contact Us
Last updated
2 years ago