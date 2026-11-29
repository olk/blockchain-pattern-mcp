---
title: How to Build a Liquid Restaking Token (LRT) System
id: how-to-build-a-liquid-restaking-token-lrt-system
tags:
- liquid-restaking
created: '2026-10-24T10:33:20.642414Z'
source: https://chainscorelabs.com/guides/smart-contract-development/restaking-and-eigenlayer-smart-contracts/launching-a-liquid-restaking-token-lrt-system
source_domain: chainscorelabs.com
fetched_at: '2026-10-24T10:33:20.640239Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

How to Build a Liquid Restaking Token (LRT) System
Launching a Liquid Restaking Token (LRT) System
A technical guide for developers on building a protocol to issue liquid tokens representing restaked ETH positions, covering core contracts, AVS integrations, and yield distribution.
Get in touch
See our work
Trusted by
Polkadot
Web3 Foundation
Polygon
Mantle
Cronos
Telos
Reax
Synthex
+20 more
Polkadot
Web3 Foundation
Polygon
Mantle
Cronos
Telos
Reax
Synthex
+20 more
In This Guide
Launching a Liquid Restaking Token (LRT) System
A technical guide to building a Liquid Restaking Token system, covering core architecture, smart contract logic, and integration with EigenLayer.
A
Liquid Restaking Token (LRT)
system is a protocol built on top of a restaking platform like EigenLayer. It allows users to deposit their restaked assets (e.g., stETH, rETH, or native ETH) and receive a liquid, yield-bearing token in return. This token, the LRT, represents a claim on the underlying restaked principal and its accrued rewards from
Actively Validated Services (AVSs)
. The primary value proposition is unlocking liquidity for otherwise locked restaking positions, enabling users to participate in DeFi while earning restaking rewards.
The core architecture involves three main smart contract components. First, a
Deposit Pool
contract accepts user deposits of liquid staking tokens (LSTs) or native ETH, which is then restaked into EigenLayer. Second, a
Strategy Manager
contract handles the delegation of this restaked capital to one or more AVSs, managing the allocation and reward accrual logic. Third, an
LRT Token
contract (typically an ERC-20) is minted to the depositor, representing their share of the pooled assets. The exchange rate between the LRT and the underlying assets increases over time as AVS rewards are earned.
A critical technical challenge is managing the
exchange rate
between the LRT and its underlying assets. The contract must track the total value of restaked assets plus accrued rewards. This is often calculated as:
`exchangeRate = (totalAssetValue + totalRewards) / totalLRTSupply`
. Rewards are accrued off-chain by oracles or on-chain via slashing event logs and reward distribution contracts from AVSs. The system must have a secure mechanism to update this exchange rate, often requiring a permissioned role or a decentralized oracle network.
Security and risk management are paramount. Your LRT system inherits the slashing risks of the underlying AVSs. Smart contracts must include
delayed withdrawal
mechanisms or
cooldown periods
to protect the pool during slashing events. Furthermore, the delegation strategy to AVSs requires careful consideration—whether it's a single strategy for simplicity or a diversified basket managed via a DAO vote. Integrating with EigenLayer's core contracts, such as the
`DelegationManager`
and
`StrategyManager`
, is essential for the deposit and delegation flows.
For developers, the implementation starts with forking or studying existing open-source LRT codebases. Key contract functions include
`deposit()`
(mints LRT),
`requestWithdrawal()`
(initiates unbonding), and
`claimRewards()`
(harvests AVS rewards). Testing must simulate various scenarios: normal reward accrual, AVS slashing, and mass withdrawals. Finally, launching an LRT requires thorough auditing, designing a frontend for user interaction, and planning for initial liquidity provisioning (e.g., an LRT/ETH pool on a DEX like Uniswap V3) to fulfill the "liquid" promise of the token.
Prerequisites and Setup
Before launching a Liquid Restaking Token (LRT) system, you must establish a secure and functional technical foundation. This guide outlines the essential knowledge, tools, and initial configuration required.
A
Liquid Restaking Token (LRT)
system is a complex DeFi primitive built on top of Ethereum's proof-of-stake consensus and restaking protocols like EigenLayer. Core prerequisites include a deep understanding of
Ethereum staking mechanics
, the
EigenLayer restaking lifecycle
(deposit, delegation, slashing), and the
ERC-20 token standard
for the LRT itself. You should be familiar with smart contract development using Solidity, the Hardhat or Foundry framework for testing, and the architecture of decentralized oracle networks for price feeds.
Your development environment must be configured with Node.js (v18+), a package manager like yarn or npm, and access to an Ethereum node via a provider such as Alchemy or Infura. For contract deployment and interaction, you will need a wallet with testnet ETH (e.g., on Holesky or Sepolia) and the private keys managed securely via environment variables. Essential libraries include OpenZeppelin Contracts for secure base implementations and a testing suite for simulating mainnet conditions.
The initial setup involves forking or creating the core smart contracts. At a minimum, you need a
deposit vault
that accepts and manages restaked ETH (e.g., native ETH or LSTs), a
strategy manager
to delegate assets to EigenLayer operators, and the
LRT token contract
that mint/burns tokens representing a user's share. Start by initializing a Hardhat project:
`npx hardhat init`
. Then, install dependencies:
`npm install @openzeppelin/contracts @eigenlayer/contracts`
.
Security is paramount from the first line of code. Implement comprehensive unit and integration tests for all state transitions: deposit, withdrawal, reward accrual, and slashing scenarios. Use forked mainnet tests with Foundry (
`forge test --fork-url <RPC_URL>`
) to interact with live EigenLayer contracts. A critical early step is setting up a multi-signature wallet (e.g., using Safe) as the owner of the protocol's admin functions, ensuring no single point of failure for upgrades or parameter changes.
Finally, plan your deployment pipeline. Script the deployment sequence to ensure contracts are linked correctly—the LRT token must be configured as the receipt token for the vault. Verify and publish your contract source code on Etherscan for transparency. Establish monitoring for contract events and set up a basic front-end interface to interact with the core deposit/withdraw functions, completing the foundational setup for your LRT system.
Launching a Liquid Restaking Token (LRT) System
This guide details the essential smart contract components and design patterns required to build a secure and functional Liquid Restaking Token (LRT) protocol on Ethereum.
A Liquid Restaking Token (LRT) system is a multi-contract architecture that allows users to deposit Ethereum staking assets—like stETH or native ETH—and receive a liquid, yield-bearing token in return. The core function is to aggregate this capital and
restake
it into Actively Validated Services (AVSs) on EigenLayer to earn additional rewards. The primary smart contracts you'll need are: a
deposit/withdrawal vault
, an
LRT token (ERC-20)
, an
oracle
for asset pricing, a
strategy manager
for AVS allocations, and an
operator registry
to delegate to node operators. Security is paramount, as these contracts will hold significant value and interact with external restaking protocols.
The
deposit vault
is the user's entry point. It accepts assets like
`stETH`
or
`wETH`
, mints an equivalent amount of LRT tokens to the user, and deposits the underlying assets into designated strategies. A critical consideration is handling the
exchange rate
between the LRT token and its underlying assets. This rate increases over time as rewards accrue from both Ethereum consensus and AVS services. An on-chain oracle, often updated by a permissioned set of
keepers
, must calculate this rate by summing the total value of all assets held across the strategy contracts. Withdrawals process in reverse, burning LRT tokens and transferring assets back to the user, potentially with a delay for unbonding periods.
The
strategy manager
contract holds the logic for allocating deposited funds to various EigenLayer strategies (e.g.,
`StrategyBaseTVLLimits`
). Each strategy corresponds to a specific AVS or restaking pool. The manager must track shares in each strategy and rebalance funds based on governance decisions or yield opportunities. It interfaces directly with EigenLayer's
`StrategyManager`
and
`DelegationManager`
contracts. The
operator registry
maintains a whitelist of trusted node operators to whom the protocol's stake is delegated. This delegation is crucial, as operator slashing on an AVS could impact the LRT's underlying value.
When implementing the LRT token contract, standard ERC-20 functionality is extended with
minting and burning permissions
restricted to the vault contract. A common pattern is to use OpenZeppelin's
`ERC20`
and
`ERC20Permit`
along with an
`Ownable`
or access control structure. The minting formula is
`LRT_Amount = Deposit_Amount / Current_Exchange_Rate`
. For example, if a user deposits 1
`stETH`
when 1 LRT = 0.95
`stETH`
, they would receive approximately 1.052 LRT tokens. All state-changing functions should incorporate
checks-effects-interactions
patterns and be protected against reentrancy using guards like OpenZeppelin's
`ReentrancyGuard`
.
A production-grade system requires rigorous
security and testing
. This includes audits, formal verification of critical math (like exchange rate calculations), and comprehensive forking tests using mainnet state. Key risks to mitigate are oracle manipulation, slippage during strategy deposits/withdrawals, and integration risks with EigenLayer's evolving contracts. Developers should reference existing implementations like the
EigenLayer middleware contracts
and audit reports from established LRT protocols such as Kelp DAO or Renzo for practical insights into secure architecture patterns.
Key Protocol Concepts
Core technical components required to build a secure and functional LRT system, from validator management to reward distribution.
Validator Delegation & Management
An LRT protocol must manage a
validator set
on the underlying consensus layer (e.g., Ethereum). This involves:
Depositing 32 ETH
to activate each new validator.
Implementing a
slashing risk management
strategy to protect user funds.
Using a
Distributed Validator Technology (DVT)
cluster, like Obol or SSV Network, to improve resilience and decentralization.
Handling validator exits and withdrawals, which have a queue delay on Ethereum.
Restaking & EigenLayer Integration
The core mechanism that enables LRTs to generate additional yield. This involves:
Depositing native staked assets (e.g., stETH, rETH) into
EigenLayer smart contracts
to opt-in to Actively Validated Services (AVSs).
Managing
operator delegation
, where the LRT protocol selects node operators to run AVS software on its behalf.
Earning
restaking rewards
paid in AVS-native tokens or ETH, which are accrued to the LRT.
Navigating EigenLayer's
deposit caps
and
withdrawal timelines
, which are subject to change.
LRT Token Minting & Redemption
The system that issues the liquid token representing a user's share of the restaked pool.
Minting
: Users deposit an underlying asset (e.g., ETH, stETH), and the protocol mints a corresponding amount of LRT tokens (e.g., ezETH, Kelp's rsETH).
Redemption
: Users burn their LRT tokens to claim their share of the underlying assets, which may be subject to a
cooldown period
or queue.
The token's value is backed by the sum of
staked principal + accrued rewards
, minus slashing penalties.
Reward Accrual & Distribution
How the protocol captures and allocates yields from multiple sources.
Sources
: Combine
consensus layer rewards
(staking APR),
execution layer rewards
(MEV/tips), and
restaking rewards
from AVSs.
Accrual
: Rewards are continuously added to the total value backing each LRT, increasing its
exchange rate
against the underlying asset.
Distribution
: Users realize rewards by redeeming their LRT for more underlying asset than they deposited. Some protocols may offer
reward claiming
in a separate token.
Liquidity Provision & DeFi Integration
Ensuring the LRT is usable within the broader DeFi ecosystem.
Initial Liquidity
: Bootstrapping pools on major DEXs like Uniswap V3 or Balancer is critical for price discovery.
Incentives
: Many protocols use
liquidity mining programs
to reward LPs and reduce slippage.
Collateral Utility
: A key value proposition is the LRT's acceptance as collateral in lending protocols (Aave, Compound) and perp DEXs, which depends on governance votes and risk assessments.
Risk & Security Architecture
The multi-layered security model required to protect user assets.
Smart Contract Risk
: Audits for deposit, redemption, and reward logic are mandatory. Many use
proxy upgrade patterns
for future fixes.
Validator Slashing
: Protocols must maintain a
slashing insurance fund
or implement a
socialized loss mechanism
to cover penalties.
AVS Risk
: Each opted-in Actively Validated Service carries its own slashing conditions and potential for bugs.
Oracle Risk
: Reliance on price oracles (e.g., Chainlink) for collateral valuation in DeFi introduces another failure point.
Implementing Minting and Burning Mechanics
A technical guide to building the core smart contract logic for minting and burning Liquid Restaking Tokens, enabling users to deposit and withdraw from a restaking vault.
The
minting and burning mechanics
are the foundational smart contract functions of any Liquid Restaking Token (LRT) system. Minting occurs when a user deposits an underlying asset (like ETH or a Liquid Staking Token) into the protocol's vault. In return, the protocol mints and issues an equivalent value of the LRT to the user's wallet. This LRT is a tradable, liquid representation of their restaked position. Burning is the inverse operation: a user returns their LRT to the protocol's contract to redeem their share of the underlying assets, plus accrued rewards. These two functions must be
non-custodial, permissionless, and secure
to form the basis of user trust.
A standard implementation involves a primary vault contract that holds the pooled assets and an ERC-20 LRT contract representing shares. The core mint function calculates the amount of LRT to mint based on the deposit amount and the current
exchange rate
between the underlying asset and the LRT. This rate typically increases over time as the vault accrues staking and restaking rewards. For example, depositing 1 stETH when the exchange rate is 1.0 might mint 1.0 LRT. Later, if the vault's total value has grown, the rate might be 1.05 LRT per stETH, meaning a new deposit of 1 stETH would mint only ~0.952 LRT, preserving fairness for existing holders.
Here is a simplified Solidity code snippet illustrating the mint logic, omitting security checks for clarity:
```
solidityCopyfunction deposit(uint256 assetAmount) external nonReentrant returns (uint256 shares) {
    IERC20(underlyingAsset).transferFrom(msg.sender, address(this), assetAmount);
    shares = (assetAmount * totalSupply()) / totalAssets();
    _mint(msg.sender, shares);
}
```
The
`totalAssets()`
function must reflect the total value of the vault, including staking rewards and any delegated positions to Actively Validated Services (AVSs). The burn function (
`withdraw`
) uses the same exchange rate in reverse to calculate the amount of underlying assets to return upon burning LRT shares.
Critical considerations for these mechanics include
deposit and withdrawal queues
and
fee structures
. To manage validator churn or AVS delegation cycles, protocols like EigenLayer may impose a delay on withdrawals. Your contract must track withdrawal requests and process them after the unlock period. Furthermore, most LRT protocols charge a fee on rewards, which is often accounted for during the mint/burn process by adjusting the exchange rate. A 10% fee on rewards, for instance, means the vault's
`totalAssets()`
grows slightly slower than the raw rewards, benefiting the protocol treasury.
Security is paramount. The mint and burn functions are prime attack vectors. Essential safeguards include: using OpenZeppelin's
`ReentrancyGuard`
, implementing a
pause mechanism
for emergencies, ensuring proper access controls (often
`onlyOwner`
for pausing), and rigorously auditing the exchange rate calculation. A flawed rate can lead to instant insolvency. Furthermore, the contract must be compatible with the specific restaking provider's interfaces, whether directly integrating with EigenLayer's
`StrategyManager`
or a liquid staking token's wrapper.
Finally, successful implementation requires thorough testing with forked mainnet environments using tools like Foundry or Hardhat. Tests should simulate: normal mint/burn cycles, exchange rate updates from oracle or on-chain calculations, fee accruals, and edge cases like zero deposits or full withdrawals. The end goal is a robust, transparent system where the LRT's price consistently reflects the underlying restaked assets, enabling seamless composability across DeFi.
Launching a Liquid Restaking Token (LRT) System
A Liquid Restaking Token (LRT) system allows users to earn rewards from multiple Actively Validated Services (AVSs) while maintaining liquidity. This guide covers the core architecture and deployment steps.
A Liquid Restaking Token (LRT) is a derivative token that represents a user's restaked ETH position within a protocol like EigenLayer. The primary function of an LRT system is to abstract away the complexity of managing direct AVS operator delegation and reward accrual. Users deposit their liquid staking tokens (e.g., stETH, rETH) or native ETH, which is then restaked. In return, they receive a liquid, tradable LRT that accrues value from the underlying restaking rewards and any additional points programs. This creates a composable asset usable across DeFi while the protocol manages the underlying AVS strategy exposure.
The core smart contract architecture typically involves a central
`LRTDepositPool`
that accepts user deposits, a
`NodeDelegator`
contract that holds the restaked assets and delegates to chosen operators, and an
`LRToken`
(ERC-20) that is minted to users. The
`LRTCoordinator`
manages the strategy, deciding which AVSs to support and allocating funds to
`NodeDelegators`
. A critical security pattern is the use of a timelock or multi-sig for strategy updates, ensuring no single entity can arbitrarily change AVS allocations. Reference implementations can be found in projects like
EigenLayer's official example
and the
Kelp DAO
and
Renzo
protocol codebases.
Deploying the system starts with writing and auditing the core contracts. Key functions to implement include: a
`deposit`
function that mints LRTs, a
`requestWithdraw`
function that initiates a cooldown period, and a
`claimRewards`
function for distributing accrued earnings. After deployment on mainnet, you must whitelist the contract addresses within the EigenLayer strategy manager. The next step is onboarding reputable node operators who are themselves registered with the AVSs your strategy targets. Finally, you must integrate with oracles like
Chainlink
or
Pyth
to fetch the real-time value of the restaked assets for accurate LRT pricing.
Designing the Reward Accrual System
A robust reward accrual system is the economic engine of any Liquid Restaking Token (LRT). This guide details the architectural decisions for tracking, calculating, and distributing rewards to LRT holders.
The primary function of an LRT is to accrue value from multiple reward streams on behalf of its holders. These streams typically include:
Ethereum consensus layer staking rewards
(from underlying ETH),
EigenLayer operator rewards
(for providing Actively Validated Services or AVS), and potential
protocol-specific incentives
. The accrual system must accurately attribute this value growth to the LRT token, ensuring each holder's share of the underlying assets increases proportionally. This is fundamentally different from a rebasing token; value accrual is represented by an increasing exchange rate between the LRT and its underlying restaked assets.
At the core of the system is the
exchange rate
or
share price
. This is a value, stored on-chain, that represents how much underlying asset (e.g., restaked ETH) one unit of LRT is entitled to. For example, if 1 LRT is minted for 1 stETH initially, the exchange rate is
`1.0`
. As rewards accumulate in the vault, this rate increases to
`1.05`
, meaning 1 LRT can now be redeemed for 1.05 stETH. The formula is:
`assetsPerShare = totalVaultAssets / totalLRTSupply`
. This mechanism ensures passive, automatic compounding for holders without them needing to claim or restake rewards manually.
Implementing this requires a secure
oracle or update mechanism
to periodically refresh the
`totalVaultAssets`
value. This can be done via a permissioned function callable by a decentralized network of keepers or a dedicated oracle (e.g., Chainlink) that aggregates the value of all reward streams. The update transaction calls a function like
`updateRewards()`
which queries the total value of staked ETH, EigenLayer points, and any other accrued rewards, then calculates and stores the new
`assetsPerShare`
. This update is a critical security and liveness dependency for the protocol.
Smart contract architecture must separate reward accounting from user operations. A typical pattern involves a
Vault
contract that holds the restaked assets and an
LRT
ERC-20 contract. The Vault's state (total assets) is the source of truth for the exchange rate. Minting (
`deposit`
) and burning (
`withdraw`
) functions in the Vault use the current exchange rate to calculate how many LRT tokens to mint or how much underlying asset to return. All reward accrual is centralized in the Vault's state, keeping the LRT token logic simple and gas-efficient for transfers.
Developers must also design for
reward distribution latency
. Rewards from EigenLayer AVSs or other protocols may not be instantly liquid or claimable. The system needs a strategy for handling pending or unrealized rewards—often by estimating their value and incorporating them into the exchange rate cautiously, or by implementing a claim-and-distribute cycle managed by the protocol's operators. Transparency about which rewards are realized versus estimated is crucial for user trust. Audited code for this logic, like that found in
EigenLayer's official documentation
and reference implementations, is essential.
Finally, consider
integration points for DeFi
. A well-designed accrual system allows the LRT to be seamlessly used as collateral in lending markets or within liquidity pools. Lending protocols like Aave or Compound need a reliable price feed for the LRT, which is derived from its underlying assets and the current exchange rate. Providing a robust Chainlink price oracle or a secure on-chain calculation (like a TWAP from a deep liquidity pool) is a key component of the overall design, enabling the LRT's utility beyond simple holding.
LRT Protocol Feature Comparison
Comparison of technical design choices for building a Liquid Restaking Token (LRT) system.
Core Feature / Metric
Native Staking Pool
LRT-as-a-Service (LRTaaS)
Custom Smart Contract Suite
Development Complexity
Low
Medium
High
Time to Launch
2-4 weeks
1-2 weeks
8-12 weeks
Custody of Staked Assets
Protocol
User / LRTaaS Provider
Protocol
Native Restaking Support (e.g., EigenLayer)
Avg. Protocol Fee on Yield
15-20%
5-10%
0-5%
Validator Node Operation
Required
Not Required
Required
Maximum Customizability
Low
Medium
High
Example Protocols
Lido, Rocket Pool
EigenLayer, Kelp DAO
Ether.fi, Renzo Protocol
Launching a Liquid Restaking Token (LRT) System
A technical guide to building a Liquid Restaking Token (LRT) system, from smart contract architecture to DeFi composability.
A
Liquid Restaking Token (LRT)
system allows users to deposit their staked ETH (e.g., stETH, rETH) or native ETH into a protocol that delegates it to a network of
Actively Validated Services (AVS)
on EigenLayer. In return, users receive a liquid, tradable token representing their restaked position and its accrued rewards. This unlocks capital efficiency by transforming a locked, illiquid asset into a fungible DeFi primitive. The core technical challenge is building a secure vault that manages deposits, AVS delegation, reward accrual, and token minting/burning.
The system architecture typically involves three main smart contracts. First, a
Vault Contract
holds the deposited assets and manages the EigenLayer staking interface, including calls to
`depositIntoStrategy`
and
`queueWithdrawal`
. Second, an
LRT Token Contract
(often an ERC-20 with rebasing or reward-bearing mechanics) is minted to depositors. Third, a
Coordinator/Oracle Contract
tracks rewards accrued from AVSs and updates the LRT's exchange rate. Security is paramount; the vault must implement robust access controls, withdrawal queues, and slashing event handlers to protect user funds.
To enable DeFi integrations, the LRT must be designed for maximum composability. This means implementing standard ERC-20 interfaces and considering
ERC-4626
for vault standardization. Key integrations include using the LRT as collateral in lending markets like Aave or Compound, as a liquidity pair in DEX pools on Uniswap V3, or within yield aggregators. The contract should emit standard events for transfers and approvals, and the token's value accrual mechanism (whether via rebasing or increasing exchange rates) must be clearly documented for integrators.
A critical implementation step is the reward distribution mechanism. Rewards from AVS operators are often claimed in ETH or a separate ERC-20 token. The coordinator contract must periodically call EigenLayer's reward functions, convert rewards if necessary, and update the LRT's internal accounting. One common pattern is to increase the
`sharesToAssets`
exchange rate for the LRT vault, making each token redeemable for more underlying assets over time. This logic must be gas-efficient and resistant to manipulation.
Before mainnet launch, rigorous testing and auditing are non-negotiable. Develop a comprehensive test suite using Foundry or Hardhat that simulates the full lifecycle: deposits, AVS delegation, reward accrual, slashing scenarios, and withdrawals. Fork mainnet to test against live EigenLayer contracts. Engage multiple audit firms to review the vault's asset custody, reward math, and upgradeability patterns. A clear, verifiable on-chain strategy for initial AVS selection and operator delegation is also essential for user trust.
Security Considerations and Audits
Launching a Liquid Restaking Token (LRT) system introduces unique security vectors beyond standard DeFi protocols. This guide addresses critical developer FAQs on securing deposits, managing validator risk, and navigating the audit process.
What are the core security risks for an LRT system?
LRT systems face a multi-layered threat model. The primary risks are:
Smart Contract Risk
: Vulnerabilities in the LRT token, deposit/withdrawal logic, or reward distribution mechanisms.
Operator/Node Risk
: The actions of the node operators delegated with the underlying ETH. Malicious or slashed operators can lead to loss of staked principal.
Oracle Risk
: Reliance on price feeds for the LRT and its underlying assets (e.g., stETH, ETHx). Manipulation can break peg mechanics.
Strategy Risk
: The specific EigenLayer AVS (Actively Validated Service) strategies chosen. A buggy or exploited AVS can lead to slashing.
Liquidity & Peg Risk
: The LRT's ability to maintain its peg to the underlying restaked ETH, especially during market stress or mass withdrawals.
A secure architecture must isolate and mitigate each layer, often using modular design and circuit breakers.
How do I design secure deposit and withdrawal flows?
The deposit/withdrawal mechanism is the most critical user-facing component. Key design principles include:
Use a Queue for Withdrawals
: Implement a withdrawal queue (e.g., 7-day delay) to prevent bank runs and give the protocol time to unbond assets from EigenLayer. This is a non-custodial delay, not a pause.
Validate All Inputs
: Rigorously check amounts, token approvals, and user addresses. Use OpenZeppelin's
`SafeERC20`
for transfers.
Implement Rate Limiting
: Cap large, single-block deposits or withdrawals to mitigate flash loan attacks on peg stability.
Clear State Management
: Ensure the contract's internal accounting of user shares versus total pooled assets is always synchronized and cannot be manipulated.
Example Flow
:
```
solidityCopyfunction deposit(uint256 amount) external nonReentrant {
    require(amount > 0, "Zero amount");
    IERC20(stETH).safeTransferFrom(msg.sender, address(this), amount);
    _mintShares(msg.sender, amount); // Mints LRT tokens based on current share price
    _queueForRestaking(amount); // Sends to EigenLayer strategy manager
}
```
Why is slashing risk different for LRTs vs. solo staking?
In solo staking, slashing penalties (up to 1 ETH) affect only the individual validator. In an LRT system, slashing is
socialized
across all LRT holders.
If a node operator running for your LRT protocol gets slashed, the penalty is deducted from the total pool of restaked ETH backing the LRT tokens. This reduces the backing per token for
all
holders, not just those who delegated to that operator.
Mitigation requires
:
Diversification
: Delegating stake across multiple, reputable node operators to limit exposure to any single fault.
Operator Due Diligence
: A rigorous, ongoing vetting process for operators based on historical performance and security practices.
Slashing Insurance
: Some protocols allocate a portion of rewards to an insurance fund to cover potential slashing events, protecting the token's peg.
Transparent Reporting
: Real-time dashboards showing operator performance and any slashing events.
What should a comprehensive LRT audit cover?
A thorough audit must examine more than just the core token contract. Engage auditors to review the
entire system
:
Core Protocol
: LToken mint/burn logic, share price calculation, fee accrual, and admin functions.
Strategy Manager
: The contracts that interact with EigenLayer's
`StrategyManager`
and
`DelegationManager`
to deposit, queue, and withdraw restaked ETH.
Oracle Integration
: The security and decentralization of price feeds for calculating Total Value Locked (TVL) and share price.
Governance & Access Control
: Timelocks, multi-sig configurations, and role-based permissions (e.g., who can add new strategies or operators).
Upgradeability
: Risks associated with proxy patterns (Transparent vs. UUPS) and the upgrade process.
Recommended Firms
: Consider specialized Web3 auditors like Trail of Bits, OpenZeppelin, Quantstamp, or Code4rena for a public contest. Budget for multiple audit rounds; a single audit is insufficient for mainnet launch.
How do I handle oracle price feeds securely?
LRT share price (
`totalAssets / totalSupply`
) must be resistant to manipulation. Avoid using a single DEX pool as the sole oracle.
Best Practices
:
Use a Time-Weighted Average Price (TWAP)
: Pull prices from a major DEX like Uniswap V3 over a significant window (e.g., 30 minutes) to smooth out short-term volatility and mitigate flash loan attacks.
Employ a Decentralized Oracle Network
: Use Chainlink's Proof of Reserve or a custom data feed that aggregates prices from multiple sources.
Circuit Breakers
: Implement logic to halt mints/withdrawals if the reported price deviates beyond a threshold (e.g., 5%) from a secondary reference.
Sanity Checks
: Compare the calculated TVL against the sum of assets reported by EigenLayer strategies.
Insecure Example (Vulnerable to Manipulation)
:
```
solidityCopy// UNSAFE: Instantaneous spot price
uint256 spotPrice = IUniswapPool(pair).getReserves();
```
What are the key considerations for protocol governance and upgrades?
Post-launch governance controls the treasury, fee parameters, and critical upgrades.
Use a Timelock
: All privileged actions (e.g., changing fee rates, adding strategies) should be executed through a timelock contract (minimum 24-72 hours). This gives users time to react to malicious proposals.
Gradual Decentralization
: Start with a multi-sig (e.g., 5/9 Gnosis Safe) controlled by founding team and advisors, with a clear roadmap to transfer control to a token-based DAO.
Transparent Upgrade Path
: If using upgradeable proxies (like UUPS), ensure the implementation contract's source is verified and changes are clearly communicated. Consider a "security council" for emergency upgrades in case of critical bugs.
Fee Management
: Governance should control protocol fee parameters (typically 5-10% of rewards), but changes should be bounded to prevent economic attacks on the LRT peg.
How do I test the system before mainnet launch?
A rigorous testing regimen is mandatory.
Unit Tests
: Cover all contract functions with >95% line coverage using Foundry or Hardhat. Test edge cases for deposits, withdrawals, and fee calculations.
Fork Testing
: Deploy and test your contracts on a forked mainnet environment (using Foundry's
`cheatcodes`
or Tenderly). Simulate interactions with the real EigenLayer contracts and stETH.
Integration Tests
: Test the full flow from user deposit -> EigenLayer restaking -> reward accrual -> user withdrawal.
Slashing Simulation
: Write tests that simulate a node operator being slashed and verify the protocol correctly handles the loss socialisation and share price adjustment.
Invariant Testing
: Use Foundry's invariant testing to assert system-wide properties always hold, e.g., "total assets >= sum of all user shares."
Testnet Deployment
: Deploy to Goerli or Holesky, run a bug bounty program, and conduct a closed beta with real users.
Development Resources and Tools
Key tools, protocols, and frameworks used to design, deploy, and secure a Liquid Restaking Token (LRT) system on Ethereum and EigenLayer-based infrastructure.
EigenLayer Core Contracts and AVS Framework
EigenLayer provides the
core smart contracts and middleware
required for restaking ETH and liquid staking tokens into Actively Validated Services (AVSs). Any LRT system built on EigenLayer must integrate with these contracts to handle delegation, slashing, and reward attribution.
Key components you will work with:
DelegationManager
: Tracks staker to operator delegation relationships
Strategy contracts
: Define accepted assets such as stETH, rETH, or native ETH
AVS registration flow
: Required if your LRT routes stake into custom services
Slashing conditions
: Enforced at the EigenLayer protocol level
Developers should study how existing LRTs like Ether.fi and Renzo wrap EigenLayer positions while maintaining ERC-20 liquidity. Testing against EigenLayer's Holesky deployments is recommended before mainnet integration.
Learn more
LRT Smart Contract Architecture
An LRT system typically uses a
modular smart contract design
to separate accounting, deposits, withdrawals, and operator delegation logic. This reduces upgrade risk and simplifies audits.
Common contract modules include:
ERC-20 LRT token
: Represents user claims on restaked assets
Deposit manager
: Handles inbound ETH or LSTs and mints LRTs
Withdrawal queue
: Manages delayed exits due to EigenLayer unbonding
Operator registry
: Maps stake to validators or AVS operators
Most teams rely on
OpenZeppelin Contracts v5.x
for ERC-20, access control, and upgradeable proxy patterns. Pay close attention to reentrancy surfaces around withdrawal accounting and reward distribution, especially when wrapping rebasing assets like stETH.
Learn more
Oracle and Accounting Infrastructure
Accurate pricing and accounting are critical for LRTs because user balances depend on
restaked principal, rewards, and slashing risk
. Most implementations require both onchain and offchain data pipelines.
Typical components:
Chainlink price feeds
for ETH and major LSTs
Custom oracles
to report EigenLayer reward rates and penalties
Share-based accounting
to handle rebasing and partial slashing
The Graph subgraphs
for indexing deposits, withdrawals, and operator performance
LRT teams often publish transparent accounting dashboards to build trust with integrators. Any oracle delay or mispricing can lead to incorrect mint or burn rates, so redundancy and conservative update thresholds are standard practice.
Learn more
Validator and Operator Coordination Tools
Liquid restaking introduces additional complexity at the validator layer. LRT protocols must coordinate with
professional node operators
to manage uptime, key custody, and slashing risk across multiple AVSs.
Widely used coordination tools include:
SSV Network
for distributed validator technology
Obol
for cluster-based validator setups
Custom operator scoring systems
based on performance and fault history
From a protocol perspective, you should implement stake caps per operator and automated rebalancing logic to avoid concentration risk. Operator onboarding and removal must be permissioned and auditable to protect LRT holders.
Learn more
Testing, Auditing, and Risk Tooling
LRT systems combine staking, DeFi, and middleware risk. Rigorous testing and third-party review are mandatory before mainnet launch.
Standard tooling stack:
Foundry
for unit, fuzz, and invariant testing
Slither
for static analysis and vulnerability detection
Echidna
for property-based testing of accounting logic
Formal audits
from firms with EigenLayer experience
Teams should simulate extreme scenarios such as correlated slashing, oracle downtime, and mass withdrawals. Many LRT failures stem from accounting edge cases rather than validator faults, making invariant testing especially valuable.
Learn more
Frequently Asked Questions
Common technical questions and troubleshooting for developers building Liquid Restaking Token (LRT) systems on EigenLayer and other AVS networks.
What is the core technical architecture of an LRT system?
An LRT system is a multi-contract architecture that sits atop a restaking platform like EigenLayer. The core components are:
Deposit/Withdrawal Vaults
: ERC-4626 compliant contracts that accept native ETH or Liquid Staking Tokens (LSTs) like stETH, minting LRTs in return.
Operator Management Module
: Handles delegation of the underlying restaked assets to one or more
Actively Validated Services (AVSs)
via EigenLayer's delegation manager.
Rewards Accumulator & Distributor
: A system (often a Merkle distributor) that collects rewards from AVS operators and distributes them to LRT holders, typically through a rebasing mechanism or a claimable rewards pool.
Oracle/Price Feed
: A critical off-chain or on-chain component that calculates the LRT's exchange rate (total value of underlying assets / total LRT supply), which increases as AVS rewards accrue.
The LRT itself is an ERC-20 token representing a claim on a basket of restaked assets and their accrued rewards.
How do I calculate and update the exchange rate for my LRT?
The LRT exchange rate (
`assetsPerShare`
) is the most critical metric. It's calculated as:
```
solidityCopyexchangeRate = totalAssets() / totalSupply()
```
Where
`totalAssets()`
is the sum of:
The value of the restaked assets held in EigenLayer strategies.
The balance of any native rewards (ETH) or ERC-20 tokens accrued from AVSs.
Any pending withdrawals from EigenLayer.
Updating this rate requires an oracle.
You cannot trust an on-chain call to EigenLayer alone due to the multi-block reward settlement process. Common patterns:
Off-Chain Oracle
: A trusted operator or DAO multisig submits a signed price update based on off-chain calculations from EigenLayer and AVS data.
On-Chain Verifiable Oracle
: Use a system like Chainlink Functions or a zk-proof to verify the state of EigenLayer strategies.
Failure to update the exchange rate accurately leads to the LRT trading at a discount or premium to its real backing.
Why is my LRT's Total Value Locked (TVL) not updating on DeFiLlama?
DeFiLlama and other TVL aggregators track value by calling a standard method on your vault contract. The most common issues are:
Missing or Incorrect
`totalAssets()`
Implementation
: Your primary deposit vault must implement the ERC-4626
`totalAssets()`
function. It must return the
current underlying asset value
in wei, not the LRT token amount.
Unsupported Asset Type
: If you accept LSTs like stETH, ensure the price adapter for that asset is listed on DeFiLlama's GitHub. You may need to submit a PR.
Oracle-Dependent TVL
: If
`totalAssets()`
relies on an oracle price that isn't constantly updated on-chain (e.g., only updated weekly by a DAO), the TVL will appear stale. Consider implementing a fallback or a more frequent update mechanism for the oracle.
To debug, call
`totalAssets()`
on your vault contract directly via Etherscan and verify it returns a sensible, up-to-date number in wei.
How should I structure rewards distribution to LRT holders?
There are two primary models, each with trade-offs:
1. Rebasing/Synthetic Model
Rewards are automatically compounded by increasing the LRT's exchange rate.
Users see their token balance remain static, but its underlying value grows.
Pros
: Simple user experience, no claim action needed.
Cons
: Complex accounting, tax implications in some jurisdictions, requires constant exchange rate updates.
2. Claimable Rewards Model
Rewards are accumulated in a separate contract (e.g., a MerkleDistributor).
Users must periodically claim their portion of the rewards (often in a separate token like ETH).
Pros
: Clear separation of principal and yield, easier for integrations with other DeFi protocols.
Cons
: Poor UX if claims are frequent, gas costs for users.
Many protocols use a hybrid: rebasing for native ETH rewards from consensus/execution layers and a claimable pool for ERC-20 rewards from AVSs.
What are the key security risks when integrating with AVS operators?
Integrating with AVS operators introduces unique slashing and operational risks:
Operator Slashing Risk
: If an operator you delegate to is slashed by an AVS for malicious or faulty behavior,
your LRT's underlying assets can be penalized
. You must implement a robust operator selection strategy, potentially using a DAO or a whitelist of high-reputation operators.
AVS Contract Risk
: The smart contracts of the AVS itself may have vulnerabilities. Your system is exposed to these bugs through delegation.
Withdrawal Delay Risk
: EigenLayer imposes a withdrawal queue (currently 7 days). Your system must account for this illiquidity period and cannot allow instant redemptions of the full underlying amount.
Oracle Manipulation
: As the LRT price depends on an oracle, a compromised or manipulated oracle can bankrupt the system.
Mitigation
: Use a multi-operator strategy to diversify slashing risk, conduct audits on AVS contracts you integrate with, and implement timelocks or circuit breakers for critical functions like oracle updates.
How do I handle withdrawals with EigenLayer's queue?
You cannot fulfill a user's withdrawal request instantly if the assets are actively restaked. You must design a withdrawal flow that respects EigenLayer's
7-day withdrawal queue
. A standard pattern is:
Request Withdrawal
: User initiates withdrawal, burning their LRTs. Their share of assets is marked as "pending."
Queue Withdrawal on EigenLayer
: Your protocol calls EigenLayer's
`queueWithdrawal()`
for the corresponding strategies. This starts the 7-day challenge period.
Fulfill After Delay
: After 7 days, anyone can call
`completeQueuedWithdrawal()`
to move the assets from EigenLayer back to your vault.
Distribute to User
: The user (or a relayer) can then claim their underlying assets from your vault.
To improve UX, many LRTs implement:
Secondary Market Liquidity
: Allow users to sell their LRTs on a DEX instead of waiting.
Withdrawal Reserve
: Maintain a small pool of unstaked assets to fulfill small, instant withdrawals.
Batch Processing
: Periodically complete all queued withdrawals in a single transaction to save gas.
What are the gas optimization strategies for LRT deposits?
Gas costs are a major UX barrier. Key optimizations include:
ERC-4626 Standard
: Adhering to the ERC-4626 standard allows integrators (wallets, DEXs) to use generalized tooling, reducing integration gas.
Batch Deposits/Withdrawals
: Aggregate multiple user operations into a single transaction using a relayer or a permit2-style signature scheme.
Minimize Storage Writes
: Cache the exchange rate in storage and only update it when the delta exceeds a minimum threshold (e.g., 0.1%), not on every deposit/withdrawal.
Optimize Operator Delegation
: Instead of delegating/undelegating for each user action, manage delegation at the protocol level in large chunks and rebalance periodically.
Use Immutable Variables
: Store constants like EigenLayer strategy addresses as
`immutable`
variables in the contract constructor.
LZ4 Compression for Calldata
: If using a rollup, ensure any off-chain data (like Merkle proofs for rewards) is compressed.
Profile your contract's gas usage with tools like Hardhat Gas Reporter and focus on optimizing the hottest paths:
`deposit()`
and
`withdraw()`
.
Where we can help
Production systems our engineers design, build and run, scoped to what you are working on.
All services
Token Launch and Tokenomics Design
Design sustainable token economies with carefully modeled supply mechanics, vesting, and emissions.
Liquid Staking Protocol Development
Unlock asset liquidity with custom Liquid Staking Token (LST) protocols.
Mobile Staking & Restaking Interfaces
Let users manage their stakes and rewards on the go.
What clients say
I've been working with Chainscore Labs for last 3+ years, they've consistently delivered with strong ownership across multiple projects. The team is reliable and detail-oriented.
Lee Erswell
CEO, Telos Foundation
“
As a team they have very strong knowledge & experience of crypto, exchanges, web3 infrastructure, performance, and the operational details needed to run a production-grade product.
”
Rorrie Crocker
CTO, TelosX
“
ChainScore has been a dependable engineering partner across protocol, product, and delivery work. Communication is clear and ownership is consistent.
”
Chris
Founder, Tekika
Start with a 30-minute call
Tell us what you are building. An engineer replies within 24 hours.
Start a project
Book a call
01
Send a brief
A few lines on what you are building and where you need help.
02
Schedule a call
We map your system, constraints and risks on a 30-minute call.
03
Get an honest plan
A clear recommendation on architecture, scope and timeline, even if it means not working together.
Chains and stacks we build on
Smart contracts, DeFi, wallets, tokenization and infrastructure across the ecosystems teams choose today, plus other networks on request.
Discuss your chain
EVM ecosystems
Ethereum
Arbitrum
Optimism
Polygon
Avalanche
BNB Chain
Mantle
Cronos
Telos
Fantom
Ethereum
Arbitrum
Optimism
Polygon
Avalanche
BNB Chain
Mantle
Cronos
Telos
Fantom
Non-EVM ecosystems
Solana
Sui
Aptos
NEAR
TON
Hedera
Stellar
Bitcoin
XRP Ledger
Internet Computer
Solana
Sui
Aptos
NEAR
TON
Hedera
Stellar
Bitcoin
XRP Ledger
Internet Computer
App & enterprise chains
Hyperledger Fabric
Hyperledger Besu
R3 Corda
Polkadot
Cosmos
Cardano
Algorand
Tempo
Hyperledger Fabric
Hyperledger Besu
R3 Corda
Polkadot
Cosmos
Cardano
Algorand
Tempo
Languages
Solidity
Rust
Go
TypeScript
Python
C++
WebAssembly
Solidity
Rust
Go
TypeScript
Python
C++
WebAssembly
Tooling & infrastructure
OpenZeppelin
Chainlink
Ethers
WalletConnect
Alchemy
IPFS
Docker
Kubernetes
Grafana
OpenZeppelin
Chainlink
Ethers
WalletConnect
Alchemy
IPFS
Docker
Kubernetes
Grafana
Have a blockchain project in mind?
Send a short brief, then pick a time for a 30-minute call.
Start a project