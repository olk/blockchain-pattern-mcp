---
title: 'SoK: Liquid Staking Tokens (LSTs)and Emerging Trends in Restaking'
id: sok-liquid-staking-tokens-lstsand-emerging-trends-in-restaking
tags:
- liquid-restaking
created: '2026-10-24T10:32:39.705077Z'
source: https://arxiv.org/html/2404.00644
source_domain: arxiv.org
fetched_at: '2026-10-24T10:32:39.703451Z'
fetch_provider: builtin
status: draft
type: note
tier: institutional
content_type: paper
deprecated: false
---

SoK: Liquid Staking Tokens (LSTs)and Emerging Trends in Restaking
Skip to main content
Title:
Content selection saved. Describe the issue below:
Description:
License: CC BY 4.0
arXiv:2404.00644v3 [cs.CR] 26 Dec 2024
SoK: Liquid Staking Tokens (LSTs)
and Emerging Trends in Restaking
Krzysztof Gogol
Affiliation:
University of Zurich
Email:
gogol@ifi.uzh.ch
Yaron Velner
Affiliation:
Risk DAO
Email:
yaron@riskdao.org
Benjamin Kraner
Affiliation:
University of Zurich
Claudio Tessone
Affiliation:
University of Zurich
Affiliation:
UZH Blockchain Center
Abstract
Liquid staking and restaking represent recent innovations in Decentralized Finance (DeFi) that garnered user interest and capital. Liquid Staking Tokens (LSTs), tokenized representations of staked tokens on Proof-of-Stake (PoS) blockchains, are the leading staking method. LSTs offer users the ability to earn staking rewards while maintaining liquidity, enabling seamless integration into DeFi protocols and free tradeability. Restaking builds upon this concept by allowing staked tokens, LSTs or native Bitcoin tokens to secure additional protocols and PoS chains for supplementary rewards.
Liquid Restaking Tokens (LRTs) unlock liquidity of restaked assets.
This Systematization of Knowledge (SoK) establishes a comprehensive framework for the technical and economic models of liquid staking protocols. Using this framework, we systematically compare protocols mechanics, including node operator selection, staking reward distribution, and slashing. Our empirical analysis of token performance reveals that protocol design and market dynamics impact token market value.
We further present the recent developments in restaking and discuss associated risks and security implications. Lastly, we review the emerging literature on liquid staking and restaking.
Index Terms:
Liquid Staking, Liquid Staking Token (LST), Restaking, Decentralized Finance
I
Introduction
Ethereum
[
1
]
, the largest Proof-of-Stake (PoS) blockchain by market capitalization and staking volume
[
2
]
, transitioned from Proof-of-Work (PoW) to PoS through ”The Merge” upgrade in 2022-2023
[
3
]
. This transition reduced Ethereum’s energy consumption by 99.99%
[
4
]
and enabled users to stake Ether (ETH) to participate in transaction validation, network maintenance, and earn staking rewards.
While staking offers consistent rewards
[
5
]
, it locks tokens, limiting liquidity. Users can stake tokens in PoS blockchain through various means: running their own validator nodes, using centralized exchanges, staking platforms, investment products like ETFs, or via
Liquid Staking Tokens
(LSTs)—tokenized representations of staked token. LSTs have become the dominant staking method for ETH, representing 37% of total staked ETH, surpassing centralized exchanges (28%) and staking pools (15%)
[
6
]
at the end of 2023.
LSTs enhance flexibility by allowing tokens to accumulate staking rewards while remaining tradable and usable in decentralized finance (DeFi) protocols
[
7
]
. Key benefits include: (i) enabling trading and transfers, (ii) serving as dominant collateral in DeFi lending
[
8
]
, (iii) supporting the minting of decentralized stablecoins, (iv) facilitating liquidity provision in automated market makers (AMMs), and (v) multiplying staking rewards by leveraging LSTs. Moreover, some liquid staking protocols (LSPs) lower the validator threshold, allowing users to operate validators with as little as 4 or 8 ETH instead of the standard 32 ETH.
Consequently, liquid staking has emerged as the largest DeFi category, with $58 billion in Total Value Locked (TVL). Lido
[
9
]
, the first protocol offering LSTs, became the largest DeFi protocol by TVL
[
10
]
. However, Lido’s 32% share of the total staked ETH in 2023 raised concerns about the risks of centralization of the Ethereum network.
Protocols implementing liquid staking differ in governance and design, including validator operations, reward distribution, and slashing mechanisms. For instance, centralized models like Lido, which relies on 30 node operators, contrast with decentralized approaches such as Rocket Pool, which boasts over 3,000 operators
[
11
]
. Distributed Validator Technology (DVT)
[
12
]
further enhances security by distributing validator keys across multiple operators, mitigating centralization risks.
Restaking
, introduced by EigenLayer
[
13
]
, builds upon staking by enabling staked tokens or LSTs to secure additional applications, known as
Actively Validated Services
(AVSs), while earning extra rewards. Typical AVS use cases include data availability layers, bridges, and oracle services. With TVL exceeding $15 billion, EigenLayer is the third largest DeFi protocol
[
10
]
.
Recently, restaking was extended to
cross-chain security
, in which tokens staked on one PoS chain (the provider chain) are restaked to secure another PoS chain (the consumer chain). This approach, also called
mesh security
, was first proposed for the Cosmos ecosystem
[
14
,
15
]
.
Another form of cross-chain security is
Bitcoin staking
, introduced by the Babylon protocol
[
16
]
. Similarly to Ethereum restaking and Cosmos mesh security, Bitcoin staking allows BTC holders to secure other protocols, including staking on PoS chains. Notably, cross-chain restaking, including Bitcoin staking, provides slashable security guarantees without bridging tokens to the consumer PoS chain. Babylon Protocol is currently the second largest restaking protocol with TVL of more than $5 billion
[
10
]
.
Liquid Restaking Tokens
(LRTs) extend the concept of restaking, unlocking liquidity for tokens used as collateral in AVS or restaked at consumer PoS chains. Both restaking and liquid restaking have grown in popularity, with TVL reaching $25 billion and $15 billion, respectively.
Although LSTs and LRTs improve user rewards, they also introduce additional risks. Furthermore, as pegged tokens, their market values oscillate around the total value of staked or restaked tokens and are vulnerable to temporary depegging, a risk empirically examined in this study.
Contribution
This work presents a systematic study of liquid staking protocols, including emerging solutions for Ethereum restaking, Bitcoin staking and cross-chain security. It introduces a taxonomy of liquid staking protocols and tokens and empirically examines their impact on token value. The analyses in this study are based on whitepapers, technical documentation, and GitHub repositories of major liquid staking and restaking protocols. The focus of the liquid staking analysis is on Ethereum, which accounts for 91% of the liquid staking market. The restaking study is centered on EigenLayer and Babylon protocols, which together represent over 82% of the restaking market. For context and comparison, we also mention complementary approaches such as Mesh Security on Cosmos.
This work makes the following key contributions:
Generalizing Mechanisms and Taxonomy
We generalize the mechanisms and economics of liquid staking, protocols and tokens. This includes a summary of their key properties, which establishes a taxonomy for node operations, reward distribution, and token models. We discuss and systematize the risks related to liquid staking from the perspective of token holders, DeFi users, and underlying PoS chains.
Positioning Within DeFi
We position liquid staking tokens within the broader taxonomy of Decentralized Finance (DeFi) and pegged tokens, examining their relationships and interactions with other DeFi protocols. The analysis includes limitations and empirical testing of LST performance in tracking staking rates, linking performance to architectural decisions. LSTs operate similarly to stablecoins and wrapped tokens in maintaining their peg.
Pegged Token Empirical Analysis
Our analysis reveals that while LST market prices track staking rewards with comparable accuracy, temporary de-pegs occur during extreme market events (e.g., FTX insolvency or Terra/Luna crash). Decentralized LSTs experience upward de-pegs when insufficient node operators are available to run validators. Importantly, not all price disparities between market prices (at DEXs) and protocol prices (based on staked reserves) lead to arbitrage opportunities due to the underlying architecture decisions.
Literature Review and Future Directions
We provide a review of the literature summarizing current research priorities on liquid staking and restaking.
Paper Organization
Section
II
provides a brief overview of the Proof-of-Stake (PoS) mechanism, with essential background to understand how stake rates are determined in Ethereum.
Section
III
establishes a taxonomy of Liquid Staking Tokens (LSTs), and introduces Distributed Validator Technology (DVT) as a solution to enhance protocol resilience.
In Section
IV
, the paper empirically analyzes the major LSTs protocols.
Section
V
presents the recent related developments in the area of restaking, including Bitcoin staking and cross-chain restaking and Liquid Restaking Tokens (LRTs).
Section
VI
provides a discussion of the empirical results and associated risks.
Section
VII
summarizes related work, while Section
VIII
summarized and provides the conclusions of this study.
Appendix
-A
evaluates the efficacy of DVT in mitigating security vulnerabilities in PoS consensus arising from liquid staking.
II
Background
This section provides an overview of the Proof-of-Stake (PoS) consensus mechanism, the calculation of staking rewards, and Ethereum’s transition to PoS through the upgrade process known as
The Merge
.
II-A
Proof-of-Stake Consensus
Proof-of-Work (PoW) and Proof-of-Stake (PoS) are the two primary consensus mechanisms used in blockchain networks to validate transactions and achieve agreement on the ledger’s state.
In PoW, introduced by Bitcoin
[
17
]
, miners compete to solve complex mathematical puzzles, expending significant computational power and energy. The first miner to solve the puzzle is rewarded with newly minted cryptocurrency and transaction fees, and their validated block is added to the blockchain. The security of PoW relies on the assumption that the majority of computational power in the network is controlled by honest participants, preventing double-spending and tampering with the blockchain’s history.
In contrast, PoS offers an energy-efficient alternative. Validators in PoS blockchains create new blocks, attest proposed blocks and secure the network. They are required to lock a certain amount of native tokens and ”stake” them as collateral, currently 32 ETH in the Ehtereum blockchain. Unlike miners in PoW, validators in PoS are guaranteed rewards over time, provided they fulfill their duties. Validators are penalized for inactivity, missed proposals, or malicious behavior through a process called
slashing
.
II-B
Ethereum Staking
Staking Ether (ETH) involves participating in Ethereum’s PoS consensus mechanism by locking a minimum of 32 ETH as collateral in a validator. During staking, validators deposit ETH into a smart contract for a specified period, actively engaging in block validation and consensus-related tasks. This process ensures the security of the Ethereum network, as the PoS mechanism assumes that most participants act honestly to protect their staked assets.
Validators are incentivized to adhere to protocol rules and act in the network’s best interest through the promise of rewards. These rewards can be classified into two categories: indigenous rewards, which are intrinsic to Ethereum’s PoS design, and exogenous rewards, which arise from external opportunities like Maximal Extractable Value (MEV)
[
18
]
. Figure
1
illustrates the historical annualized staking rewards on the Ethereum blockchain, showcasing the incentives available to validators for their contributions.
Fig. 1
:
Annualized historical staking rewards for Ethereum during its transition from PoW to PoS, concluded in the Shanghai Upgrade (Data source: ETH.STORE).
Indigenous Staking Rewards
Indigenous rewards are specific to Ethereum’s PoS mechanism and are guaranteed to validators provided they fulfill their assigned duties. These rewards include attestation, block proposal, sync committee participation, slashing rewards, and priority fees
[
19
]
. The Ethereum PoS protocol calculates these rewards based on key factors such as the participation rate, total staked ETH, epoch length, and network inflation
[
20
]
.
Participation Rate
Also referred to as the effective balance, this represents the actively staked ETH by a validator. Validators with higher effective balances are more likely to be chosen for block validation and earn rewards.
Total Staked ETH
The aggregate ETH staked across the network determines a validator’s share of the overall stake and their probability of selection.
Epoch Length
Staking rewards are distributed at the end of epochs, which are time intervals of approximately 6.4 minutes. The duration and frequency of these epochs directly influence reward distribution.
Network Inflation
Staking rewards are influenced by the inflation rate, which dictates the minting of new ETH tokens and their distribution to validators. This rate dynamically adjusts based on network parameters and rules.
Exogenous Staking Rewards
An additional source of revenue for validators is Maximal Extractable Value (MEV). MEV refers to the re-ordering transaction in the block by the validator to generate profit. Various forms of MEV exist e.g. front-running and back-running, and the revenue comes from the arbitrage opportunities at DEX, liquidations at lending protocols, or sandwich attacks
[
21
,
18
]
. Validators participate in MEV auctions and compete with other validators to win the MEV rewards. These rewards are not deterministic and independent of the Ethereum PoS mechanism and, consequently, are referred to as exogenous rewards.
Staking and Unstaking Queues
Ethereum PoS introduces
unstaking queues
for validators to ensure network stability. The length of the activation and exit queues depends on several factors, including the number of validators joining or exiting, the total number of active validators in the network, and the churn limit.
A maximum of 16 validators per block can partially withdraw their staked ETH. Full withdrawals, however, involve a multi-step process comprising an
exit queue
and a
withdrawal delay
. In the best-case scenario, the minimum time required to clear the exit queue is 5 epochs, approximately 32 minutes
[
22
]
.
II-C
The Merge
Throughout 2022 and 2023, Ethereum transitioned from the PoW to the PoS consensus mechanism
[
3
]
. This upgrade, referred to as Ethereum 2.0 or ”The Merge,” was aimed at improving the network’s scalability, security, and sustainability. As part of this process, the Beacon Chain, which serves as the PoS component of Ethereum 2.0, was successfully integrated into the Ethereum mainnet. Initially deployed as a separate PoS chain, the Beacon Chain has now been unified with the primary Ethereum network.
Ethereum PoW and Ethereum PoS differ fundamentally in their operation. PoW is resource-intensive, relying on miners to expend significant computational power and energy to solve complex puzzles. In contrast, PoS is far more energy-efficient, selecting validators to propose and attest to blocks based on the amount of ETH they stake as collateral. While PoW miners compete to solve puzzles and secure rewards, Etehreum validators are guaranteed periodic rewards, provided they fulfill their roles.
Additionally, Ethereum PoS offers enhanced scalability compared to PoW, as it is not constrained by hardware or energy demands, enabling more efficient transaction processing and higher throughput.
Within the Ethereum blockchain, malicious actors with dishonest intentions constantly seek vulnerabilities. This selection presents the potential attack vectors on Ethereum’s security and outlines the minimum defensive thresholds of staked ETH to guard against these threats.
II-D
Attacks on Ethereum Consensus
It is a common misconception that a successful attacker on the Ethereum blockchain can mint new ETH tokens or steal tokens from user accounts. These actions are inherently impossible due to the strict requirements enforced by the Ethereum protocol. Every transaction on Ethereum must satisfy specific conditions, including being signed by the sender’s private key and having a sufficient balance. Transactions failing to meet these criteria are automatically rejected by the network.
Instead, attackers typically target vulnerabilities related to block reorganization (reorgs), double finality, and finality delays
[
23
,
24
]
. These exploits aim to undermine the consensus process and the integrity of the blockchain’s state, rather than directly altering account balances or token issuance.
Reorg
Reorganization, or ”reorg,” refers to the rearrangement of blocks, involving the addition or removal of blocks from the canonical chain. There are two primary types: ex-ante and ex-post reorgs. In an ex-ante reorg, an attacker replaces a block from the canonical chain before it has been finalized. This enables manipulations such as double-spending or transaction reordering for MEV exploitation. An ex-post reorg, on the other hand, involves removing a verified block from the canonical chain, a task that requires control of over two-thirds of the staked ETH. The most extreme form of ex-ante reorg, known as finality reversion, becomes feasible when an attacker controls more than
1
3
\frac{1}{3}
of the total staked ETH, crossing the threshold of economic finality.
Finality Delay
Finality delay occurs when an attacker with control over at least one-third of staked ETH prevents the Ethereum network from finalizing blocks. In Ethereum PoS, each block requires attestation by two-thirds of the staked ETH to reach finality. If one-third or more of the staked ETH is maliciously attesting or failing to attest, the supermajority required for finality cannot be achieved. After four epochs of failed finalization, validators that fail to attest or act maliciously are progressively slashed until their collective stake drops below the one-third threshold, restoring the supermajority. While this attack disrupts the network, it provides limited direct benefits to the attacker unless tied to specific financial incentives for disruption.
Double Finality
Double finality occurs when two forks of the Ethereum blockchain simultaneously reach finality, leading to a permanent chain split. This scenario is theoretically possible if an attacker controlling 34% of the staked ETH performs double-voting, where the attacker simultaneously votes for two conflicting forks. This action results in the attacker’s validators being slashed with the highest penalties, making the attack costly. Resolving such a chain split would require significant off-chain coordination by the Ethereum community.
51% Attack
Attackers controlling more than 51% of the total staked ETH can split the Ethereum blockchain into two forks of equal size and gain control over the fork choice algorithm. While they cannot alter historical transactions, they can control future blocks by directing their majority votes toward a preferred fork. This allows them to censor specific transactions and reorder blocks to extract MEV rewards, effectively controlling the blockchain’s operation.
66% Attack
Attackers with over 66% of the total staked ETH can exert full control over the blockchain. They can finalize their preferred fork using the dishonest supermajority, enabling them to perform ex-post reorgs to alter historical blocks and execute finality reversions to control future ones. Such an attack undermines both the integrity and security of the Ethereum network.
The influence of an attacker over new blocks increases with the amount of staked ETH they control. Table
I
outlines the minimum thresholds of staked ETH required to execute various types of attacks on the Ethereum network. The primary defense against such attacks lies in their associated cost. Any significant portion of staked ETH used in malicious activities would ultimately be slashed, especially after the social layer of Ethereum aligns with the honest minority fork.
TABLE I
:
Thresholds of Staked ETH Required for Various Ethereum Attack Scenarios
[
23
,
24
]
Staked ETH
Attack Type
33%
Delay finality
34%
Cause double finality
51%
Censorship and control over blockchain’s future
66%
Censorship and control over blockchain’s future and past
III
Liquid Staking
Liquid Staking Tokens (LSTs) are tokenized representations of staked tokens
[
25
]
. Liquid Staking Protocols (LSPs) are smart contracts that facilitate the minting and burning of LSTs. To function effectively, LSPs must manage validators, distribute staking rewards, and handle staking exit queues, among other operational challenges.
Each LST has two distinct prices: the
market price
, at which the LST is traded on centralized or decentralized exchanges, and the
protocol value
(also referred to as the fair or reserve value), which is the price at which the LSP mints or burns new LSTs. Arbitrageurs play a crucial role in aligning these two prices, ensuring price stability and market efficiency.
This section introduces the architecture of LSPs, presents a related taxonomy, explores the token models of LSTs, and explains in detail how arbitrageurs maintain the peg between market price and protocol value. Finally, it summarizes the application of LSTs in DeFi and analyzes their compatibility with DeFi protocols.
III-A
Architecture
The high-level architecture of Liquid Staking Protocols (LSPs) is illustrated in Figure
2
. It consists of validators, node operators, and the staking pool. The flow of ETH, staking reward distributions, slashing penalties, and exit queues are all managed automatically by the smart contracts of the LSP. Additionally, LSPs operating with staked ETH rely on a network of oracles to synchronize the state between Ethereum’s Beacon Layer and Execution Layer.
Fig. 2
:
Overview of the Liquid Staking Protocol (LSP) architecture, including its key components: validators, node operators, staking pools, and oracle operators.
Validators
Validators are responsible for maintaining the consistency and security of the PoS blockchain. Their duties include monitoring incoming transactions, attesting to new block proposals, and verifying the legitimacy of transactions within these blocks. Periodically, validators propose new blocks. Unlike PoW miners, who compete for block rewards, validators are guaranteed rewards if they fulfill their duties. However, failure to meet obligations, such as missing an attestation or block proposal, results in penalties known as
slashing
.
The Staking Pool
The staking pool handles user deposits and withdrawals, as well as the distribution of staking rewards. Users mint LSTs by depositing ETH into the staking pool, while burning LSTs allows users to withdraw ETH from the pool. The LSP allocates staked ETH to node operators in a randomized manner, ensuring fairness.
Node Operators
Node operators manage the infrastructure required to run validators. This includes maintaining hardware, performing software updates, monitoring performance and security, and ensuring uptime. In return for their contributions, node operators receive staking rewards. These rewards are periodically transferred from validators to the staking pool in a process known as
skimming
.
Oracle Operators
Oracle operators responsible for synchronizing the state between Ethereum’s Beacon Layer and Execution Layer. Since these two layers lack native communication, LSPs rely on a network of oracles to ensure consistent and regular state synchronization.
III-B
Taxonomy by Node Operator Selection
LSPs adopt different approaches for approving new node operators, mainly using a permissioned (whitelisting by DAO) or permissionless (with collateral) models.
Whitelisting
In the
permissioned model
, the protocol only includes trusted node operators in its network. For instance, Lido
[
9
]
employs a DAO governance mechanism, where the addition of a new node operator is determined through a DAO vote.
Whitelisting
In contrast, the
collateral-based approach
allows for a permissionless network of node operators. Here, operators must post collateral to ensure the proper performance of their validators. This model is utilized in protocols like Rocket Pool
[
19
]
- 8ETH, and Stader
[
26
]
- 4 ETH.
Furthermore, some LSP make the list of their validators visible, ensuring transparency, while others do not disclose this information, prioritizing operational privacy.
Fig. 3
:
Taxonomy of Liquid Staking Protocols (LSPs) bases on the collaboration models with validators, showcasing differences in node operator approval mechanisms, validators visibility or applications of Distributed Validator Technology (DVT).
Distributed Validator Technology
Distributed Validator Technology (DVT)
[
12
]
is a novel approach designed to enhance the security and resilience of validators by distributing key management and signing responsibilities among multiple node operators. Its primary objective is to mitigate risks associated with a single point of failure, where one node operator holds the private keys for a validator. In the DVT model, the complete private key is never concentrated on a single machine; instead, it is distributed across multiple node operators organized into a cluster. This ensures that the validator can continue operating even if certain nodes within the cluster go offline (
liveness
) or if some node operators act maliciously (
fault tolerance
).
Fig. 4
:
Comparison of Validator Key Management with and without Distributed Validator Technology, highlighting enhanced security and resilience.
Validators generate two sets of public-private key pairs: one for participating in consensus protocols and another for accessing withdrawal funds. While withdrawal keys can be securely stored in cold storage, validator private keys must remain online continuously. A compromise of the validator private key could enable an attacker to control the validator, leading to slashing penalties or the loss of staked ETH. DVT provides a robust solution to this vulnerability.
With DVT, LSPs’ node operators can participate in staking while ensuring the validator’s private key remains securely stored in cold storage. This is achieved by encrypting the original complete validator key and dividing it into key shares. These key shares are stored online and distributed across multiple nodes, enabling the distributed operation of the validator. The full, original master validator key remains securely stored offline.
When validator management is distributed across multiple operators and machines, it becomes resilient to individual hardware or software failures, significantly reducing downtime risk. Additional resilience can be achieved by employing diverse hardware and software configurations across the nodes within a cluster. In the event of a node operator failure within a cluster, the remaining nodes ensure the validator continues operating seamlessly.
LSPs define policies for distributing key shares among node operators, considering factors such as random allocation or prioritization of smaller nodes. The potential risks and implications of these policies are analyzed in Appendix
-A
.
Impact on Ethereum Security
In the permissionless model of node operators, anyone can set up validator for LSPs. Annonymous node operators are only required to deposit collateral, with the remaining ETH supplied by the staking pool of the LSP. This reduces the amount of ETH attackers need to operate a validator, as they only need to cover the collateral requirements set by the LSP. Consequently, this leads to a decreased attack threshold for compromising the Ethereum network, as shown in Table
II
.
Further reductions in the attack threshold are possible with naively implemented DVT, particularly without random key distribution. If only 2/3 of the key shares are required to operate a validator and node operators can select their key shares, the attack threshold decreases further by a factor of 2/3. However, LSPs can mitigate this risk by implementing random distribution of key shares to validator private keys among node operators.
TABLE II
:
Ethereum minimum security attack thresholds with varying collateral to operate a validator, without and with DVT.
Collateral
Threshold (%)
Threshold with DVT (%)
32 ETH
33.00
22.00
16 ETH
16.50
11.00
8 ETH
11.00
7.30
4 ETH
4.13
2.75
1 ETH
1.03
0.69
III-C
Taxonomy by Token Models
One of the most significant aspects of Liquid Staking Tokens (LSTs) is their token model, which determines how staking rewards (and slashing penalties) are distributed among token holders. There are two major types of LST token models:
rebase
and
reward-bearing
. A third model, the
dual token model
, is becoming increasingly obsolete.
Fig. 5
:
Taxonomy of Liquid Staking Tokens categorized by staking reward redistribution models and blockchain network deployment. The dual-token model is becoming obsolete.
Rebase Tokens
Rebase-LSTs maintain a 1:1 peg to ETH, with the protocol periodically increasing the token supply to reflect the staking rewards earned. An example of a rebase LST is
stETH
, minted by Lido. Lido regularly increases the balance of stETH held by users to mirror the additional ETH earned as staking rewards. The primary advantage of rebase LSTs is their straightforward design. However, they face notable limitations, including restricted compatibility with most DeFi protocols—especially decentralized exchanges (DEXs) and lending platforms—and the inability to bridge to other blockchains. These limitations are discussed further in subsequent subsections.
Reward-Bearing Tokens
Reward-LSTs continuously increase in value to reflect the accumulation of staking rewards, rather than maintaining a 1:1 peg to ETH. This design allows their value to grow relative to ETH over time. Reward-LSTs are fully compatible with DeFi and can be bridged across blockchains. Many projects adopt this model, including RocketPool
[
19
]
, Stader
[
26
]
, and CoinBase Wrapped Staking
[
27
]
. Some LSPs, like Lido, DIVA
[
28
]
, and Binance
[
29
]
, offer both rebase and reward-bearing tokens.
Dual Token Model
The dual token model separates the asset token from the staking rewards it generates. For example, StakeWise in its initial desing
[
30
]
issued two tokens:
sETH2
, which maintains a 1:1 peg to ETH, and
rETH2
, which accumulates value based on staking rewards. The primary drawback of this model is the fragmentation of liquidity between the two separate tokens, which complicates usability and integration within DeFi ecosystems. Consequntly, this token model is disappearing.
Native vs. Bridged Tokens
Layer-2 blockchains (L2s) are becoming increasingly popular due to their ability to leverage Ethereum’s security while offering significantly lower gas fees compared to the Ethereum mainnet
[
31
,
32
]
. LSTs available on L2s are often bridged tokens originating from the Ethereum mainnet. In this model, the bridge locks LST tokens on the Ethereum mainnet and mints equivalent wrapped tokens on the L2 chain. While effective, this approach is vulnerable to bridge hacking attacks and is limited to supporting only reward-based LSTs
[
33
]
. Moreover, only reward-based LSTs are capable of being bridged.
An alternative approach employs native tokens on L2 networks. Unlike bridged tokens, native LSTs directly represent tokenized staked assets on the Ethereum mainnet without requiring wrapping. Achieving native LSTs on L2s involves implementing proof-of-storage protocols that provide L2 networks with reliable information about the state of assets on the Ethereum mainnet. This ensures a seamless and efficient connection between the two layers, improving security and usability
[
34
]
.
III-D
LSTs as DeFi Pegged Tokens
Each LST is associated with a
protocol value
, also known as fair value, peg value, or reserve value. This value is calculated by dividing the total reserves, including staked ETH and protocol reserves, by the number of tokens in circulation. The
market value
of an LST is the price at which it is traded on DEXs or CEXs. Discrepancies between the protocol value and market value may arise due to market inefficiencies, creating arbitrage opportunities.
There are two primary methods to acquire LSTs:
•
Purchase LSTs on a DEX or CEX at the market price.
•
Mint LSTs directly from the LSP at the fair value.
The processes for minting and burning LSTs are detailed in Algorithms
1
and
2
, respectively. Users who mint LSTs, referred to as Depositors or Stakers, deposit ETH into the staking pool of the LSP in exchange for LSTs. The value of the newly minted LSTs matches the value of the deposited ETH, maintaining the protocol value. Once enough ETH is accumulated in the staking pool to create a new validator, the LSP distributes ETH to randomly selected node operators. These node operators create a new validator and stake the ETH.
In permissionless LSPs, node operators must provide collateral (e.g., 4 ETH or 8 ETH) to create a new validator. The remaining ETH required to meet the 32 ETH threshold is supplied by the staking pool. If no node operators are available to provide the collateral, LSTs for Depositors may be acquired on DEXs.
The timing of staking rewards depends on the LSP implementation. For example, in Lido, staking rewards are collected within 24 hours of depositing ETH, regardless of whether the ETH has been staked. This approach spreads the risk of staking queues among all LST holders.
Algorithm 1
Minting LST by LSP
1:
Collect
ETH from the Depositor into the staking pool.
2:
Mint
new LSTs equivalent to the value of the deposited ETH and provide them to the Depositor.
3:
When sufficient ETH accumulates in the staking pool, distribute it to a randomly selected node operator to
stake
by creating a new validator.
Similarly, there are two methods to redeem LSTs:
•
Sell LSTs on a DEX or CEX at the market price.
•
Burn LSTs directly within the LSP for a fair price.
If sufficient ETH is available in the staking pool, there is no need to unstake ETH, as described in Algorithm
2
. After burning LSTs, the equivalent value of ETH is paid to the Depositor. If the staking pool lacks sufficient ETH, the LSP requests node operators to unstake ETH. The unstaked ETH is then allocated to the staking pool to pay the Depositor. Depending on the implementation, LSPs may or may not have mechanisms to force node operators to unstake ETH. Exit queues for unstaking ETH could further delay the redemption process for Depositors.
Algorithm 2
Burning LST by LSP
1:
Collect
LSTs from the Depositor and exchange them for an equivalent value of ETH from the staking pool, if available.
2:
Burn
the collected LSTs.
3:
If the staking pool lacks sufficient ETH, request node operators to
unstake
ETH equivalent to the value of the collected LSTs.
Arbitrage Opportunities
Market inefficiencies can lead to disparities between the protocol value and market value of LSTs. Arbitrage strategies aim to exploit these differences to equalize the protocol and market values, as outlined in Algorithms
3
and
4
.
When the protocol value of LSTs exceeds the market price, arbitrageurs can profit by purchasing LSTs on a DEX at the lower market price and then burning them within the LSP to redeem the higher protocol value.
Algorithm 3
Arbitrage Strategy for Market Price
<
<
Protocol Price
1:
Buy
undervalued LSTs on a DEX at the market price.
2:
Burn
the LSTs at the LSP to redeem the protocol price.
Conversely, when the market price of LSTs exceeds the protocol value, arbitrageurs mint LSTs within the LSP at the protocol price and sell them on a DEX at the higher market price.
Algorithm 4
Arbitrage Strategy for Market Price
>
>
Protocol Price
1:
Mint
LSTs at the LSP for the protocol price.
2:
Sell
the minted LSTs on a DEX at the market price.
It must be noted, however, that not every price disparity creates an arbitrage opportunity. Some discrepancies persist due to scalability limitations of LSPs. For example, LSPs with permissioned node operators may face challenges in attracting sufficient operators to handle new incoming tokens. Factors such as transaction costs on DEXs, gas fees, and staking or unstaking queues contribute to these discrepancies persisting over time, as empirically studied in later sections of this work.
III-E
Liquid Staking Tokens in DeFi
Decentralized Finance (DeFi), blockchain-based financial services
[
35
,
7
,
36
]
, offers an extensive array of services, including trading, lending, and digital asset management
[
37
]
.
The advantage of LSTs over native staking is the fact that they can be freely transferred and used in various DeFi protocols. Reward-based LSTs are more popular in DeFi because rebase tokens are not widely compatible with most protocols, as explained below. This section further presents the main uses of reward-based LSTs in DeFi.
Trading
Automated Market Markers (AMMs) that are the backbone of DEX allow and trade, list or provide liquidity to any token pairs
[
38
]
.
LSTs can be traded on DEXs and CEXs at market prices at any time without exit queues that are an inherent component of native staking. However, the market price of LST on the exchange may differ from the protocol prices. This price dispcrepancies might lead to the arbitrage opportunities, presented earlier in this chapter.
Most AMM-based DEXs, including the largest DEX - Uniswap, do not support trading of rebase LSTs
[
33
]
. These tokens can be traded on Curve DEX
[
33
]
. Table
III
depicts how LSTs should be listed at AMM-DEX in order to minimize trading fees and optimize capital efficiency
[
39
]
.
TABLE III
:
Optimal AMMs for Trading Pairs with Various LST Types Based on Capital Efficiency. Concentrated Liquidity Market Maker (CLMM)
[
40
]
Requires Periodic Rebalancing
[
39
]
.
Token 1
Token 2
AMMs
rebase-LST
ETH
Stableswap
[
41
]
rebase-LST
rebase-LST
Stableswap
reward-LST
ETH
Cryptoswap
[
42
]
, CLMM(*)
reward-LST
reward-LST
Cryptoswap, CLMM(*)
Collateral in Lending
LSTs can be used as collateral in DeFi lending protocols to borrow other tokens
[
43
]
. Reward-based LSTs are particularly favored as their value appreciates over time due to staking rewards, making them a dominant collateral asset in DeFi, surpassing ETH
[
8
]
. Rebase-LSTs, however, are not used as collateral because staking rewards would need to be divided between the borrower and the lender. In contrast, for reward-LSTs, all staking rewards accrue to the collateral provider.
Leveraging
Algorithm 5
Leveraging Strategy for LSTs
1:
Deposit
LSTs as collateral in a lending protocol.
2:
Borrow
ETH against the collateralized LSTs.
3:
Buy
additional LSTs using the borrowed ETH on a DEX.
4:
Repeat
steps 1-3 to increase leverage, ensuring the collateralization ratio remains above the protocol’s liquidation threshold.
LSTs can be leveraged in lending protocols
[
44
,
45
,
46
]
through a process known as
looping
[
47
]
. This strategy, depicted in Algorithm
5
, involves using LSTs as collateral to borrow ETH, which is then used to purchase additional LSTs.
Algorithm 6
Leveraging LSTs Strategy with Flash Loan
1:
Borrow
a flash loan in ETH from a lending protocol.
2:
Buy
LSTs with the borrowed ETH on a DEX.
3:
Deposit
the purchased LSTs as collateral in a lending protocol.
4:
Borrow
ETH against the collateralized LSTs.
5:
Repay
the flash loan using the borrowed ETH.
The more capital-efficient leveraging method applies flash loans. In this strategy, presented in Algorithm
6
a flash loan is used to purchase LSTs, lock them as collateral in a lending protocol, borrow ETH, and repay the loan. According to emirical research, most LST leveraging strategies gained higher returns compared to native staking
[
48
]
.
However, the DeFi leverage is exposed to liquidation risks
[
44
,
45
,
46
]
.
Providing Liquidity to AMM-DEX
LSTs can be utilized in liquidity provision to AMM-based DEXs
[
49
,
50
]
. In LST-ETH liquidity pools, part of the LSTs is converted to ETH, meaning only a fraction of the liquidity pool earns staking rewards. High trading volumes and corresponding swap fees are necessary to compensate for missed staking opportunities. Since future LST prices can be estimated based on the current staking rate, LSTs are frequently traded in AMMs with concentrated liquidity models, such as Uniswap v3. However, provided liquidity to AMM pool with LSTs does not always provide higher rewards than native staking due to impermanent loss
[
49
,
50
]
. The topic of profitability of various DeFi strategies with LSTs is further discussed in Section
VII
, as empirical research showed that most of LP-strategies involving LSTs leads to the lower returns than native staking
[
39
,
48
]
.
Collateral for Stablecoins
Decentralized stablecoins are DeFi tokens that maintain their value pegged to a fiat currency or commodity thanks to the on-chain assets that backed them
[
51
,
52
]
.
LSTs, as well as LP-positions in AMMs including LSTs, can be provided as collateral to mint decentralized stablecoins
[
53
,
54
]
. The appreciating value of LSTs, driven by staking rewards, reduces the liquidation risk of the collateral over time, enhancing stability and efficiency in stablecoin systems.
Operating a Validator with Less than 32 ETH
Operating an Ethereum validator typically requires a deposit of 32 ETH. However, with LSPs, it is possible to operate a validator with only 4 ETH
[
55
]
or 8 ETH
[
19
]
, with the remaining ETH provided by the staking pool of the LSP.
The risks inherent in LST-based DeFi, particularly in scenarios where LST de-pegs result in liquidations
[
56
]
, are becoming increasingly prominent in the literature and are discussed in Section
VII
.
IV
Comparison of Liquid Staking Protocols
Liquid staking is the largest category among DeFi protocols by TVL and the preferred method of staking for users. Currently, 37% of all staked ETH is held via Liquid Staking Tokens (LSTs). Table
IV
lists the major Liquid Staking Protocols (LSPs), their total value locked (TVL), market share within the broader ETH staking market, and other relevant metrics.
TABLE IV
:
Overview of major Liquid Staking Protocols (LSPs), highlighting total value locked (TVL), market share of total staked ETH, governance (Gov.) token and associated metrics.
Protocol
TVL ($B)
Market (%)
LSTs
Gov. Token
Nodes
Validators
Fees (%)
Lido
[
9
,
57
]
32.49
28.00
stETH, wstETH
LDO
29
276k
10
Rocket Pool
[
19
]
2.48
2.19
rETH
RPL
3088
25k
20
Binance Staked ETH
[
58
]
5.91
5.16
bETH, wbETH
-
-
-
10
Frax Ether
[
59
]
0.42
0.38
sfrxETH
-
-
7k
10
CoinBase Wrapped ETH
[
27
]
0.59
0.51
cbETH
-
-
-
25
StakeWise
[
30
]
0.49
0.39
sETH2, rETH2
SWISE
4
3k
10
Stader
[
26
]
0.69
0.60
ETHx
SD
109
718
10
Swell
[
60
]
0.24
0.18
swETH
SWELL
8
-
10
Liquid Collective
[
61
]
0.35
0.28
lcETH
-
-
-
10
Ankr
[
62
]
0.05
0.01
ankrETH
ANKR
-
-
10
DIVA
[
28
]
0.03
0.01
divETH, wdivETH
DIVA
-
-
10
Lido is the dominant LSP, accounting for over 31% of staked ETH, with a TVL of $14.44 billion. It operates through 29 node operators who collectively manage approximately 276,000 validators—an average of 9,500 validators (1.07% of total staked ETH) per Lido node operator. In contrast, RocketPool, with 3,088 node operators, demonstrates a significantly more decentralized structure, with each operator managing an average of eight validators.
In the subsequent sections, we analyze the design decisions of various LSPs and empirically study the stability of their peg to ETH staking rewards. This section concludes with a comparative analysis of the historical performance of LSTs against native staking.
IV-A
Major Liquid Staking Protocols
This section discusses the architecture of major Liquid Staking Protocols (LSPs). The selected protocols were chosen based on the value of staked ETH
[
10
]
and represent all previously described mechanisms. A summary of the design decisions for these LSPs is presented in Table
V
.
TABLE V
:
Taxonomy of Liquid Staking Protocols (LSPs) comparing permissionless (open) access to operate a validator, collateral requirements to run operate a validator and visibility of validator sets.
Protocol
Permissionless
Collateral
Visibility
Lido
✗
-
✓
Rocket Pool
✓
8 ETH
✓
Coinbase Wrapped ETH
✗
-
✗
Binance Staked ETH
✗
-
✗
Frax Ether
✗
-
✓
Ankr
✗
-
✓
StakeWise
✗
-
✓
Stader
✓
4 ETH
✓
Swell
✗
-
✓
Liquid Collective
✗
-
✓
DIVA
✓
1 ETH
✓
Only RocketPool, Stader, and DIVA maintain a permissionless network of node operators, requiring collateral from each operator to manage validators. Consequently, RocketPool and Stader have the highest number of node operators, with over 3,000 and 100, respectively, followed by Lido with 29 nodes. Lido approves its node operators via a DAO vote.
Another key differentiation between LSPs lies in private key management. Only DIVA supports the Distributed Validator Technology (DVT) model, where each validator’s private key is divided among multiple node operators, ensuring no single operator has complete control over a validator. In contrast, RocketPool, Stader, Lido, and other LSPs give each node full control over their respective validators.
Lido
Launched in December 2020, Lido was the first LSP. It operates as a decentralized autonomous organization (DAO) governed by Lido governance token holders. Key protocol decisions, including fee structures, staking parameters, and upgrades, are made through community voting. Lido selects its node operators based on their track record and reputation via a DAO vote. The protocol provides real-time monitoring of validator performance and staking metrics. Lido issues two LSTs for staked ETH:
stETH
, which distributes staking rewards via the rebase model, and
wstETH
, which operates as a reward-based token. According to CoinGecko,
stETH
is the 8th largest cryptocurrency by market capitalization. Lido’s market share of 31% in staked ETH raises concerns about its impact on Ethereum blockchain security, discussed in the next section.
RocketPool
Founded in 2016 and launched in 2021, RocketPool provides
rETH
, a reward-based token. The protocol is permissionless, allowing any node operator to join the network by providing the required collateral. After the Atlas upgrade in 2023, node operators can choose between 8 ETH or 16 ETH as collateral for each validator, with the remaining 24 ETH or 16 ETH, respectively, supplied by RocketPool’s staking pool. Additionally, the protocol requires a 10% deposit of governance tokens (RPL) proportional to the ETH provided by the staking pool.
Stader
Stader is another example of an LSP with a permissionless setup for node operators. The required collateral for node operators is just 4 ETH, significantly lower than RocketPool’s 8 ETH.
Stakewise
Stakewise operates a dual-token model:
sETH2
, pegged to ETH, and
rETH2
, which accumulates staking rewards. However, Stakewise has announced plans to phase out the dual model in favor of a reward-based LST.
Frax
Frax offers a reward-based LST called
sfrxETH
, which is minted after depositing
frxETH
, an ETH wrapper with a 1:1 value to ETH. Unlike rebase-based LSTs,
frxETH
is an ERC20 representation of ETH.
Liquid Collective
Liquid Collective focuses on institutional customers by providing transparency around node operators. Mandatory anti-money laundering (AML) checks for users and operators ensure regulatory compliance.
DIVA
The DIVA protocol utilizes Distributed Validator Technology (DVT) to operate Ethereum validators. Node operators use DVT Key Shares instead of validator private keys. Each validator is managed by 16 DVT Key Shares, with node operators locking one
divETH
collateral per key share. The remaining 16 ETH required to run a validator is provided by DIVA’s staking pool. Key shares are generated using Multi-Party Computation (MPC) technology, ensuring that private keys are never reconstructed, eliminating single points of failure.
Binance and Coinbase
These leading centralized exchanges (CEXs) offer native staking services to their customers and have launched their own LSTs. Unlike permissionless or DAO-based LSPs, the selection of node operators is a centralized process managed internally by the exchanges and the set of node operators and validators is private.
IV-B
Empirical Analysis
This section examines the performance of LSTs compared to native staking of ETH. To determine daily LST performance, market price data was sourced directly from Uniswap
[
40
]
. The analysis considers the allocation of one ETH, either to LSTs or to native staking. For staking rewards, it is assumed that rewards are claimed and re-staked daily. Staking yield rates fluctuate, as shown in Figure
1
, and vary among validators. Historical staking rates were obtained from the Ethereum Explorer to ensure accuracy.
Rebase-LSTs maintain a 1:1 peg to ETH. Historically, their market values (Figure
6(a)
) have temporarily deviated from the peg, especially during periods of market turmoil. The historical performance of reward-LSTs is depicted in Figure
6(c)
, which shows the compounded daily returns of reward-LSTs compared to directly staking ETH.
LST Classification
Table
VI
presents the taxonomy of the major LSTs that were empirically analyzed in this study, with most tokens operating in the reward-based model and naively launched on Ethereum. The differentiations between rebase and reward models for staking reward distribution is crucial for correct empirical analysis of the tokens.
TABLE VI
:
Token taxonomy for Liquid Staking Tokens (LSTs) with staking reward distribution models supported blockchains. The analyzed tokens are naively minted only on Ethereum and bridged to other blockchain.
Protocol
LST
Model
Blockchain
Lido
stETH
Rebase
Ethereum
Lido
wstETH
Reward
Ethereum, Arbitrum,
Optimism, Polygon
Rocket Pool
rETH
Reward
Ethereum, Optimism,
Arbitrum
Coinbase
cbETH
Reward
Ethereum
Binance
bETH
Rebase
Ethereum
Binance
wbETH
Reward
Ethereum
Frax
sfrxETH
Reward
Ethereum
Ankr
ankrETH
Reward
Ethereum
StakeWise
sETH2
Dual
Ethereum
rETH2
Stader
ETHx
Reward
Ethereum
Swell
swETH
Reward
Ethereum
Liquid Collective
lcETH
Reward
Ethereum
DIVA
divETH
Rebase
Ethereum
DIVA
wdivETH
Reward
Ethereum
Dispersion Analysis
The dispersion analysis of ETH LSTs is presented in Figure
7
. This analysis highlights:
(i) The distribution of daily return differences between reward-LSTs and daily staking rewards.
ii) The deviation from the target value of 1 ETH for rebase-LSTs.
The analysis of Figure
7
indicates that fees charged by LSPs introduce a negative shift in the distribution, while additional MEV rewards shift the distribution rightward. As a result, the overall returns for LSPs are slightly negative, with a negative median return. Among LSTs, cbETH - centralized LST issued by Coinbase - exhibits the lowest tracking error, whereas ankrETH demonstrates the highest deviation. After the Shanghai upgrade, which enabled ETH unstaking, deviations from the staking rate significantly decreased.
(a)
Market values of rebase LSTs (stETH from Lido, bETH from Binance, and sETH2 from StakeWise) during Ethereum’s transition from PoW to PoS, concluded in the Shanghai Upgrade. ETH serves as the reference currency.
(b)
Market values of rebase LSTs (stETH from Lido, bETH from Binance, and sETH2 from StakeWise) after the Shanghai upgrade. ETH serves as the reference currency.
(c)
Market values of major reward-based LSTs during Ethereum’s transition from PoW to PoS, concluded in the Shanghai Upgrade. The dotted line represents the cumulative staking rewards over time.
Fig. 6
:
Historical performance of Liquid Staking Tokens (LSTs). (a) Rebase LSTs’ market values since inception, using ETH as the reference currency. (b) Rebase LSTs’ market values after the Shanghai upgrade, with ETH as the reference currency. (c) Reward-based LSTs’ market values since inception, highlighting cumulative staking rewards with a dotted line.
Fig. 7
:
Dispersion analysis of rebase LSTs (top row) and reward-LSTs (bottom row), comparing data since token inception (left column) and after the Shanghai upgrade (right column). For rebase LSTs, the analysis measures the difference between the LST market price and the target value of 1 ETH. For reward-LSTs, it evaluates the difference between daily LST returns and the staking rate.
Impact of Terra and FTX Collapses
The crypto market faced severe disruptions in 2022 due to adverse conditions. The collapse of the algorithmic stablecoin UST on May 7, 2022, led to the Terra blockchain’s downfall, causing widespread market turmoil. Later, on November 2, 2022, the centralized exchange FTX became insolvent, freezing customers’ digital assets.
During the period between the Terra collapse and FTX insolvency, both
stETH
and
rETH
underperformed compared to traditional staking. However, following the FTX collapse,
rETH
outperformed traditional staking as investors preferred decentralized protocols over centralized ones. Rocket Pool, known for its permissionless validator selection, is considered more decentralized than Lido, which relies on a whitelist approved through DAO voting.
Peg Analysis
Fig. 8
:
Divergence of the rETH market price from its reserve value during the period between the FTX insolvency and the Shanghai upgrade.
Prior to the Shanghai upgrade, the inability to unstake ETH caused deviations between market and fair (peg) values. Figure
8
illustrates the market and peg values for
rETH
, the LST of Rocket Pool. Between the Terra-Luna collapse on May 7, 2022, and the FTX insolvency on November 2, 2022,
rETH
was undervalued relative to its peg. If unstaking had been possible, arbitrageurs could have equalized the market and peg values.
After the FTX collapse and until January 2023,
rETH
was overpriced. This created arbitrage opportunities, as outlined in Algorithm
4
. Arbitrageurs could mint
rETH
at the Rocket Pool protocol for the protocol price and sell it on DEXs, such as Uniswap, at a higher market price. This overpricing reflected market aversion to centralized protocols post-FTX.
Before the Atlas upgrade in early 2023, Rocket Pool required 16 ETH in collateral from node operators to set up a validator
[
19
]
. This limitation on creating new validators contributed to the upward de-peg of
rETH
prices in 2022 and 2023.
V
Restaking
While liquid staking allows for the transferability of staked ETH and its use in DeFi, restaking extends this concept by enabling the same staked ETH to secure multiple protocols simultaneously. The protocols secured by restaking include oracles, data availability (DA) layers, bridges, decentralized sequencers of layer-2 (L2) blockchains, among others. This section explores the mechanics of Ethereum restaking, Bitcoin staking, cross-chain security, and the emerging concept of Liquid Restaking Tokens (LRTs), analogously to LSTs designed for trading and DeFi integration.
V-A
Ethereum Restaking
Restaking enables users to utilize their staked ETH to secure both the Ethereum network and additional protocols. There are two primary types of Ethereum restaking: i) native restaking utilize the staked ETH, or other staked tokens of PoS blockchains, and ii) liquid restaking that utylize as collateral LSTs.
Native Restaking
Native restaking, as pioneered by EigenLayer
[
13
]
, is available only to users who operate Ethereum validator nodes. This process is facilitated by smart contracts that manage staked assets under a validator’s node and provide crypto-economic security for restaking protocols. Validators opting for native restaking are required to install additional software for the restaking module and agree to restaking terms, including additional slashing conditions. These validators secure Actively Validated Services (AVSs) such as data availability layers, bridges, and oracles.
Liquid Restaking
Liquid restaking use LSTs, allowing users to stake their LSTs with a restaking validator and receive another token representing their stake. These tokens can then be further restaked on resatking protocols like EigenLayer. Liquid restaking simplifies participation in restaking for users who do not run validator nodes.
V-B
Liquid Restaking Tokens
Liquid restaking protocols, such as Ether.Fi, act as intermediaries, managing validator operations and AVS selection on behalf of users. These protocols issue
Liquid Restaking Tokens
(LRTs), which accrue interest and can be freely traded or integrated into DeFi to earn additional yields. LRTs allow users to easily enter and exit restaking positions while increasing leverage by reinvesting into DeFi protocols. The platforms simplify the setup process and enhance accessibility for users who wish to participate in restaking without technical expertise. The architecture, token modesl, and peg mechanism of LRTs protocols is the same as that of LSTs presented in the previous sections.
V-C
Cross-Chain Security
Cross-chain security enhances the economic security of PoS chains by enabling the staking of remote crypto assets in addition to native tokens. For example, cross-chain staking allows assets like BTC or staked ETH to secure other PoS chains.
Cross-chain security, also called
mesh security
, was first proposed for the Cosmos ecosystem
[
14
,
15
]
, in which tokens staked on one PoS chain (the provider chain) are restaked to secure another PoS chain (the consumer chain). Mesh security allows the consumer chain to avoid high inflation rates of the native tokens - the approach that was used historically in order to attract stakers of their native tokens.
V-D
Bitcoin Staking
Bitcoin staking is a form for cross-chain security, in which native BTC tokens are used to secure PoS chains.
In this model, native BTC holders lock their tokens on the Bitcoin network using a Bitcoin Staking script for a predetermined period, gaining voting power in a consumer PoS protocol. This process ensures that BTC stakers earn PoS staking rewards. Finality providers, acting as delegates, use the voting power of staked BTC to secure the PoS chain. If a finality provider attacks the system, the associated BTC is slashed, discouraging malicious behavior.
Whereas Bitcoin staking can be achieved by using bridged BTC tokens, remote Bitcoin staking, pioneered by the Babylon Protocol
[
16
]
, does not require additional trust assumptions. BTC remains locked in a contract on the Bitcoin chain, with protocol violations reported back for slashing. This approach, while trustless, is limited by Bitcoin’s lack of a Turing-complete smart contract layer, requiring new solutions using Bitcoin’s scripting language.
V-E
Comparison of Restaking Protocols
Restaking and liquid restaking represent emerging advancements in the DeFi space, garnering significant user attention and capital. Collectively, restaking protocols boast a TVL of over $25.2 billion, with the majority concentrated in three major protocols: EigenLayer ($15.07 billion), Babylon Protocol ($5.5 billion), and Symbiotic ($2.2 billion)
[
63
]
. Notably, EigenLayer is the third-largest DeFi protocol by TVL. A brief overview of these protocols is given in Table
VII
.
TABLE VII
:
Overview of major restaking protocols, highlighting total value locked (TVL), underlying assets, Actively Validated Services (AVS), Governance (Gov.) Token and associated metrics.
Protocol
Reference
TVL ($B)
Underlying Assets
Restaking Rewards
Gov. Token
AVS
EigenLayer
[
13
]
15.07
Staked ETH, LSTs, EIGEN
EIGEN token
EIGEN
Oracles, DA Layers
Babylon Protocol
[
16
]
5.52
BTC
Directly to BTC Wallet
-
PoS Chain Security
Symbiotic
[
64
]
2.22
ERC-20s incl LSTs, wBTC
ERC-20 for each vault
-
Permissionless
EigenLayer
On EigenLayer
[
13
]
, stakers can lock withdrawal credentials for natively staked ETH in an Eigenpod or send LSTs, EIGEN tokens, and soon ERC-20 tokens to a strategy contract. In all cases, they receive shares representing their stake, which can be delegated to a node operator. Stakers must delegate their entire restaked balance to a single operator. Operators use these shares to secure AVSs by opting into the AVS middleware if they meet the AVS requirements. While EigenLayer initially vetted operators, it plans to allow permissionless operator registration in the future. However, specific AVSs may require an additional whitelisting process.
EigenLayer’s governance token is EIGEN, which is also used to pay rewards from restaking to the stakers.
Babylon Protocol
The Babylon Protocol
[
16
]
introduces Bitcoin staking, enabling Bitcoin liquidity to secure PoS chains. By integrating Bitcoin into the staking ecosystem, Babylon eliminates the need for bridging tokens, ensuring slashable guarantees while maintaining high security and reducing systemic risks.
Currently, there are no rewards for staking in Babylon, as it is in a locking-only phase without an active PoS chain. There are no PoS staking rewards or participation incentives during this phase. Babylon’s governance token is yet to be launched.
Symbiotic
Symbiotic
[
64
]
is a generalized, permissionless protocol. It offers a framework for developers to build their own restaking implementation and operator set.
Symbiotic allows anyone to create a node operator set, define assets to be used as collateral, and establish the purpose of the staking, such as securing AVSs. Slashing and reward distribution mechanisms are customizable and permissioned. Stakers deposit tokens into a default collateral contract and receive asset-specific collateral tokens. These tokens can then be sent to various vaults, each with its own restaking setup.
Each vault manages accounting, deposits, withdrawals, delegation strategies, reward distribution, and slashing mechanisms. Networks define their own criteria for accepted collateral, operator selection, and slashing conditions.
Symbiotic mints ERC-20 tokens representing restaking assets for each configured setup. Its governance token has yet to be launched.
VI
Discussion
With over 10 million ETH staked via Liquid Staking Tokens (LSTs), they have emerged as the preferred method of staking ETH, accounting for 37% of all staked ETH. They represent the largest category within DeFi in terms of capital, with a total value locked (TVL) of $27 billion. Lido, the first Liquid Staking Provider (LSP), dominates the market, holding 31% of the total staked ETH
[
11
]
.
Security Concerns with Lido
Lido’s dominance raises concerns about Ethereum’s blockchain security. As its share of staked ETH approaches the economic security threshold of one-third, an attacker could potentially delay the network’s finality. Although Lido employs 30 node operators, each managing approximately 1% of the staked ETH, these operators rely on Lido’s software. A hack targeting Lido’s software could compromise over one-third of the staked ETH, enabling attacks such as delayed finality and temporary transaction censorship.
Decentralization Efforts by RocketPool
RocketPool has introduced measures to enhance decentralization among node operators, currently operating over 3,000 nodes. However, historically, RocketPool struggled to attract sufficient node operators to stake ETH from depositors, causing its LST market price to de-peg upwards. RocketPool requires node operators to deposit collateral of 16 ETH to 8 ETH to run a validator, compared to the standard 32 ETH, while Stader protocol lowers this threshold to 4 ETH. This reduced collateral requirement decreases Ethereum’s economic security threshold to 11% and 4.13%, respectively.
Distributed Validator Technology (DVT)
Distributed Validator Technology (DVT) aims to mitigate risks associated with single points of failure. By distributing validator keys across multiple machines, DVT enhances the resilience of the staking infrastructure and complicates malicious attacks. However, DVT increases infrastructure complexity and requires well-designed policies for distributing key shares among node operators. Improper distribution policies could reduce the attack threshold further, such as 2/3 of the signature threshold required for validator control. Simulations show that randomly distributing key shares decreases the likelihood of an attacker controlling the necessary threshold for validator compromise.
Challenges in ETH Unstaking
Another challenge in Liquid Staking Provider (LSP) design is enforcing ETH unstaking and managing unstaking queues. While centralized protocols can control withdrawal keys, some decentralized protocols lack mechanisms to compel node validators to unstake ETH. Prolonged unstaking queues can exacerbate LST market de-pegs, especially when used as collateral in DeFi lending. Leveraged staking strategies magnify this risk, as significant de-pegs above liquidation thresholds could trigger cascading liquidations, further reducing token value. This scenario might force LSPs to unstake large amounts of ETH, potentially undermining Ethereum’s blockchain security.
Emergence of Index Protocols and Institutional LSPs
To mitigate single LST de-pegging risks, index protocols like Asymmetry Finance
[
65
]
have emerged, offering diversified baskets of LSTs from multiple providers. Additionally, institutional liquid staking providers, such as Liquid Collective, cater to corporate investors, employing Know Your Customer (KYC) processes for both node operators and depositors.
Alternative Staking Mechanisms in DeFi
While this discussion focuses on staking as an integral part of Proof of Stake (PoS) blockchains, DeFi also includes other staking mechanisms. For example, some protocols allow users to stake governance or liquidity provider (LP) tokens, locking them for specific periods to accumulate additional rewards.
Liquid Staking vs Derivatives
Liquid Staking Tokens (LSTs) are often mistakenly referred to as Liquid Staking Derivatives (LSDs), which is a misclassification. In traditional finance, the value of a derivative contract is determined by a central counterparty, which is not the case for liquid staking tokens. Liquid staking represents tokenized staked ETH, with each token fully backed by reserves of staked ETH. Therefore, liquid staking tokens are derivatives, neither synthetic tokens. Synthetic tokens are backed by assets different from the target value and rely on financial engineering to maintain their pegged value.
Similarly, liquid restaking tokens are neither derivatives nor synthetic tokens. They are pegged tokens with their value directly tied to the underlying staked asset.
Restaking
Restaking, despite being a relatively new concept, has attracted significant user interest and capital, establishing itself as the fourth largest category in DeFi with $25 billion TVL. EigenLayer, the third largest DeFi protocol (following Lido, the largest), exemplifies the rapid growth and adoption of restaking, with $15 billion controlled by this first restaking protocol. While the prospect of earning additional yield on top of staking is appealing, it raises questions about whether the associated risks are adequately compensated. Each new actively validated service (AVS) introduces additional layers of risk to the ecosystem, necessitating further research into the security and economic implications of restaking. Furthermore, security attacks on Ethereum PoS become more attractive as attackers might also target AVS secured by staked ETH. The concentration of restaking TVL in one protocol is another concern, as well as the payment of restaking rewards in governance tokens - EIGEN, which may introduce systemic vulnerabilities.
Babylon Protocol, the second-largest restaking protocol with over $5 billion in TVL, focuses on developing staking solutions for Bitcoin. While it enables voting power in other PoS networks, staking reward distributions is not yet operational and numerous technical and remain unresolved, as highlighted in its whitepapers.
VII
Related Work
Liquid staking and its risk have not been vastly studied in the literature. Scharnowski et al.
[
25
]
conducted the first economic analysis of LSTs, focusing on the price disparity between LSTs and their corresponding native tokens. The work
[
66
]
differentiated three staking distribution models - reward, rebase, and dual and observed discrepancies between the protocol and market prices for LSTs on Ethereum before the Merge. The DeFi SoK
[
7
]
classified LSTs as pegged tokens with related de-peg risks. We detailed this classification with the technical mechanisms specific to LSTs and not present in design of other pegged tokens such as stablecoins.
Building upon previous studies, this research established detailed LST taxonomy that includes key technical aspects such as the validators’ management mechanisms that impact LST price trajectory and might lead to the price disparities. Our study further examined and discussed the technical limitations of LST protocols impacting the LST performance and risk, especially the resistance to de-peg in the aftermath of extreme market events. Only by analyzing the token designs and implementation limitations can it be explained under which conditions the discrepancies between market and protocol prices lead to arbitrage opportunities. Other related work focused on the specific area within the LST application, which we briefly present further.
Principal Agent Problem in Liquid Staking Protocols
Although liquid staking allows stakers to earn rewards while retaining liquidity, it creates new types of risks - a principal–agent problem
[
67
]
: stakers (principals) cede control to liquid staking protocols (agents), who decide how to delegate stake among validators. Misaligned incentives can lead protocols to prioritize profit or convenience over security, potentially increasing centralization or slashing risk. Possible mitigation strategies include coverage against slashing, transparent validator performance metrics, decentralized governance, and performance-based fees.
Liquid Staking Tokens in DeFi
Liquid staking is widely used in DeFi, predominantly in liquidity provisions in AMMs and lending protocols. According to empirical research
[
39
]
, the liquidity provision of LSTs to AMMs is less profitable than staking, leading to the loss called ”loss-versus-staking”. While trading fees in AMMs often compensate liquidity providers (LPs) for impermanent loss, staking of entire wealth is still more profitable that rewards from liquidity provisions
[
39
]
.
The corresponding results were observed in the empirical studies
[
48
]
, which also noted and analyzed the price disparities of rETH protocol and market prices. Without investigating the design of RocketPool protocol,
the disparities were assigned to the staking queues at RocketPool. In practice the arbitrage opportunities on rETH could be exploited but arbitrageurs would need to operate a new validators with a collateral of 16ETH, which collateral requirement by RocketPool to operate validator before their Atlas upgrade. This instance highlights the critical importance of LSP protocol designs, which is presented in this SoK.
Other studies in DeFi explored the implications of leveraging LSTs within DeFi lending protocols
[
68
]
. Their simulation results suggest that leveraged staking can amplify the risk of cascading liquidations by introducing heightened selling pressure from liquidations, posing systemic risks to the broader ecosystem. However, empirical data showed that the majority of leverage staking positions achieved higher returns than staking
[
68
]
.
Restaking Risks
At present, the risks associated with restaking are not comprehensively analyzed. While restaking offer an opportunity to horizontally multiply the stake by securing other actively validated services (AVS) it also multiplies the slashing risks as the stake is locked in multiple services. The implicit leverage exerted on the restaked stake may also have implications on the stability and volatility of restaking tokens in DeFi such as liquid restaking tokens. In their analysis of validator reuse across multiple services in a restaking protocol, Druvasula and Roughgarden
[
69
]
characterize robust security based on the buffer between attack costs and profits. They derive explicit bounds on worst-case stake loss, propose overcollateralization conditions (including local analogs), and suggest polynomial-time computable criteria that help participants prevent cascading attacks. Chitra and Pai
[
70
]
investigate how restaking protocols can minimize the security needed for restaked services. They extend the model of
[
69
]
, incorporating token-based incentives, strategic adversaries, and rational users to show that properly designed incentives help avoid large-scale cascading failures.Their findings suggest that restaking protocols can remain secure if incentive mechanisms are managed effectively.
VIII
Conclusions
This paper provides a systematic study of liquid staking protocols and tokens. It further presents the emerging solutions in restaking such as Ethereum restaking, Bitcoin staking and cross-chain security.
A comprehensive taxonomy was established to analyze the mechanisms and economic models underlying liquid staking, including node validator selection, staking reward distribution, and token models. This work positioned Liquid Staking Tokens (LSTs) within the broader taxonomy of Decentralized Finance (DeFi) and pegged tokens,
Empirical evaluations were performed to assess the performance, security, and decentralization of LSTs. The study highlights the impact of protocol architecture on tracking staking rewards and maintaining peg stability, demonstrating that centralized protocols exhibit superior accuracy and scalability.
The empirical findings revealed that while LSTs generally track staking rewards effectively, temporary de-pegs occur during significant market events. Decentralized LSTs, like RocketPool’s rETH, experience upward de-pegs when validator capacity is insufficient. Following Ethereum’s Shanghai upgrade, improvements in tracking staking rewards were observed across LSTs.
Lastly, this SoK provided a review of the emerging protocols, white-papers and literature summarizing current research on liquid staking and restaking. Restaking, although it has already attracted the interest and capital of the users, introduced new risks by increasing the load on the PoS consensus, and requires further research on its broader implications.
References
[1]
V. Buterin, “Ethereum: A Next-Generation Smart Contract and Decentralized Application Platform.” 2014.
[2]
“Staking Rewards,” 2023. [Online]. Available:
https://www.stakingrewards.com/
[3]
“Ethereum Roadmap,” 2023. [Online]. Available:
https://ethereum.org/en/roadmap/merge/
[4]
“Ethereum Foundation - Ethereum’s energy expenditure,” 2023. [Online]. Available:
https://ethereum.org/en/energy-consumption/
[5]
S. Carré and F. Gabriel, “Security and Credit in Proof-of-Stake DeFi Protocols *,” Tech. Rep., 2022. [Online]. Available:
https://ssrn.com/abstract=4307207
[6]
“Dune Analytics - Ethereum Staking,” 12 2023. [Online]. Available:
https://dune.com/hildobby/eth2-staking
[7]
K. Gogol, C. Killer, M. Schlosser, T. Boeck, and B. Stiller, “SoK: Decentralized Finance (DeFi) - Fundamentals, Taxonomy and Risks,”
arXiv preprint arXiv:2404.11281
, 2023.
[8]
“Messari Report - State of L1s Q2 2023,” 11 2023. [Online]. Available:
https://messari.io/report/state-of-l1s-q2-2023
[9]
“Lido: Ethereum Liquid Staking Whitepaper,” 2020.
[10]
“DeFi Llama,” 12 2022. [Online]. Available:
https://defillama.com/
[11]
“Dune Analytics - Ethereum Beacon Chain Deposits,” 11 2023. [Online]. Available:
https://dune.com/jackjin/lsd
[12]
“Ehtereum Technical Documentation: Distributed validator technology,” 2023. [Online]. Available:
https://ethereum.org/de/staking/dvt/
[13]
E. Team, “EigenLayer: The Restaking Collective,” 2023.
[14]
S. Aggarwal, “Mesh security talk at cosmoverse 2022,” 2022. [Online]. Available:
https://youtu.be/Z2ZBKo9-iRs?t=4937
[15]
“Mesh Security,” Tech. Rep., 2023. [Online]. Available:
https://github.com/osmosis-labs/mesh-security
[16]
The Babylon Team, “Bitcoin Staking: Unlocking 21M Bitcoins to Secure the Proof-of-Stake Economy,” 2023.
[17]
S. Nakamoto, “Bitcoin: A Peer-to-Peer Electronic Cash System,” www.bitcoin.org, Tech. Rep., 2008.
[18]
L. Heimbach and R. Wattenhofer, “SoK: Preventing Transaction Reordering Manipulations in Decentralized Finance,” sep 2022.
[19]
“RocketPool Technical Documentation,” 2023. [Online]. Available:
https://docs.rocketpool.net/guides/staking/overview.html
[20]
“Ethereum PoS Rewards and Penalties,” 2023. [Online]. Available:
https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/
[21]
T. Chitra and K. Kulkarni, “Improving Proof of Stake Economic Security via MEV Redistribution,” 2022.
[22]
“Ethereum PROOF-OF-STAKE (POS),” 2023. [Online]. Available:
https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/
[23]
“Ehtereum Technical Documentation: Ethereum Proof-of-Stake Attack and Defense,” 2023. [Online]. Available:
https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/attack-and-defense/
[24]
C. Schwarz-Schilling, J. Neu, B. Monnot, A. Asgaonkar, E. N. Tas, and D. Tse, “Three attacks on proof-of-stake ethereum,” 2021.
[25]
S. Scharnowski and H. Jahanshahloo, “Liquid Staking: Basis Determinants and Price Discovery,” 2022.
[26]
“Stader Documentation,” 2023. [Online]. Available:
https://www.staderlabs.com/docs-v1/intro
[27]
“CoinBase cbETH Whitepaper,” https://www.coinbase.com/cbeth/whitepaper, 2022.
[28]
“DIVA Documentation,” 2023. [Online]. Available:
https://docs.staking.foundation/
[29]
“Binance Wrapped Beacon ETH Documentation,” 2023. [Online]. Available:
https://www.binance.com/en/wbeth
[30]
“StakeWise Documentation,” 2023. [Online]. Available:
https://docs.stakewise.io/
[31]
A. Gangwal, H. R. Gangavalli, and A. Thirupathi, “A survey of layer-two blockchain protocols,” 2022.
[32]
B. Yee, D. Song, P. McCorry, and C. Buckland, “Shades of finality and layer 2 scaling,” 2022.
[33]
“Lido Technical Documentation: Lido Token Integration Guides,” 2023. [Online]. Available:
https://docs.lido.fi/guides/lido-tokens-integration-guide
[34]
“Chainlink Documentation: Cross-chain liquid staking derivatives,” 2023. [Online]. Available:
https://blog.chain.link/cross-chain-liquid-staking-derivatives/
[35]
R. Auer, B. Haslhofer, S. Kitzler, P. Saggese, and F. Victor, “The Technology of Decentralized Finance (DeFi),”
BIS Research Publications Work 1066
, 2023.
[36]
S. M. Werner, D. Perez, L. Gudgeon, A. Klages-Mundt, D. Harz, and W. J. Knottenbelt, “SoK: Decentralized Finance (DeFi),”
arxiv arxiv:2101.08778
, 2021.
[37]
F. Schaer, “Decentralized finance: on blockchain-and smart contract-based financial markets,”
Federal Reserve Bank of St. Louis Review
, 2021.
[38]
J. Xu, K. Paruch, S. Cousaert, and Y. Feng, “SoK: Decentralized Exchanges (DEX) with Automated Market Maker (AMM) Protocols,”
arxiv arxiv:2103.12732
, 2021.
[39]
K. Gogol, R. Fritsch, M. Schlosser, J. Messias, B. Kraner, and C. Tessone, “Liquid Staking Tokens in Automated Market Makers,”
arXiv preprint arXiv:2403.10226
, 2024.
[40]
H. Adams, N. Zinsmeister, M. Salem moody, u. River Keefer, and D. Robinson, “Uniswap v3 Core,” 2021.
[41]
M. Egorov, “Stableswap-efficient mechanism for stablecoin liquidity,” 2019.
[42]
——, “Automatic market-making with dynamic peg,” 2021.
[43]
L. Gudgeon, S. M. Werner, D. Perez, and W. J. Knottenbelt, “DeFi Protocols for Loanable Funds: Interest Rates, Liquidity and Market Efficiency,”
arXiv preprint arXiv:2006.13922
, 2020.
[44]
P. Mueller, “Defi leveraged trading: Inequitable costs of decentralization,”
Available at SSRN 4241356
, 2024.
[45]
Z. Wang, K. Qin, D. V. Minh, and A. Gervais, “Speculative multipliers on defi: Quantifying on-chain leverage risks,” in
International Conference on Financial Cryptography and Data Security
, 2022.
[46]
L. Heimbach and W. Huang, “Defi leverage,”
Available at SSRN 4459384
, 2023.
[47]
“ETH Saver - Boost yield on your staked ETH,” 2024. [Online]. Available:
https://ethsaver.com/
[48]
X. Xiong, Z. Wang, and Q. Wang, “Exploring the Market Dynamics of Liquid Staking Derivatives (LSDs),”
arXiv preprint arXiv:2402.17748
, 2024.
[49]
R. Fritsch, “Concentrated Liquidity in Automated Market Makers,” in
DeFi 2021 - Proceedings of the 2021 ACM CCS Workshop on Decentralized Finance and Security, co-located with CCS 2021
. Association for Computing Machinery, Inc, 2021.
[50]
L. Heimbach, E. Schertenleib, and R. Wattenhofer, “Risks and Returns of Uniswap V3 Liquidity Providers,” 5 2022. [Online]. Available:
http://arxiv.org/abs/2205.08904
[51]
M. Mita, K. Ito, S. Ohsawa, and H. Tanaka, “What is stablecoin?: A survey on price stabilization mechanisms for decentralized payment systems,” in
2019 8th International Congress on Advanced Applied Informatics (IIAI-AAI)
, 2019.
[52]
L. Ante, I. Fiedler, and E. Strehle, “The influence of stablecoin issuances on cryptocurrency markets,”
Finance Research Letters
, 2021.
[53]
“How to mint usde,” Ethena Stablecoin, Tech. Rep., 2024.
[54]
“Guide: How to use makerdao,” Lido finance, Tech. Rep., 2024.
[55]
“Stader Lightpaper,” 2023. [Online]. Available:
https://www.staderlabs.com/docs/eth/Stader%20ETH%20Litepaper.pdf
[56]
K. Qin, L. Zhou, P. Gamito, P. Jovanovic, and A. Gervais, “An empirical study of defi liquidations: Incentives, risks, and instabilities,” in
Proceedings of the 21st ACM Internet Measurement Conference
, 2021.
[57]
“Lido: Ethereum Liquid Staking Whitepaper,” https://docs.lido.fi/, Tech. Rep., 2023.
[58]
“Binance ETH Staking Documentation,” 2023. [Online]. Available:
https://www.binance.com/en/eth2
[59]
“Frax Ether Documentation,” 2023. [Online]. Available:
https://docs.frax.finance/frax-ether/frxeth-and-sfrxeth
[60]
“Swell Documentation,” 2023. [Online]. Available:
https://docs.swellnetwork.io/swell/what-is-swell
[61]
“Liquid Collective Documentation,” 2023. [Online]. Available:
https://docs.liquidcollective.io/v1/
[62]
“Ankr Liquid Staking Documentation,” 2023. [Online]. Available:
https://www.ankr.com/docs/liquid-staking/overview/
[63]
“DeFi Llama Categories,” 12 2022. [Online]. Available:
https://defillama.com/categories
[64]
“Symbiotics Technical Documentation,” Tech. Rep., 2024. [Online]. Available:
https://docs.symbiotic.fi/
[65]
“Asymmetry Finance,” 2023. [Online]. Available:
https://www.asymmetry.finance/
[66]
K. Gogol, B. Kraner, M. Schlosser, T. Yan, C. Tessone, and B. Stiller, “Empirical and Theoretical Analysis of Liquid Staking Protocols,”
arXiv preprint arXiv:2401.16353
, 2023.
[67]
A. Tzinas and D. Zindros, “The principal–agent problem in liquid staking,” in
International Conference on Financial Cryptography and Data Security
. Springer, 2023, pp. 456–469.
[68]
X. Xiong, Z. Wang, X. Chen, W. Knottenbelt, and M. Huth, “Leverage Staking with Liquid Staking Derivatives (LSDs): Opportunities and Risks,”
arXiv preprint arXiv:2401.08610
, 2024.
[69]
N. Durvasula and T. Roughgarden, “Robust restaking networks,”
arXiv preprint arXiv:2407.21785
, 2024.
[70]
T. Chitra and M. Pai, “How much should you pay for restaking security?”
arXiv preprint arXiv:2408.00928
, 2024.
-A
LST Impact on Ethereum Security
LSPs do not directly manage validators but establish a network of node operators responsible for validator operations. In the permissioned model, these node operators are whitelisted by the protocol, often through a DAO vote, effectively preventing the inclusion of malicious actors.
In the permissionless model, node operators are required to deposit collateral to operate a validator, with the remaining ETH provided by the staking pool of the LSP. Consequently, attackers on the Ethereum network no longer need to provide the full 32 ETH to operate a validator but only a portion covering the collateral requirements of the LSP. This reduction decreases the attack threshold, as shown in Table
II
.
Further reductions in the attack threshold are possible with naive implementation of Distributed Validator Technology (DVT) without random key distribution. Assuming only 2/3 of the key shares are required to operate a validator and node operators can select key shares, attack thresholds may be further diminished by 2/3. However, LSPs can mitigate this risk by implementing random distribution of validator key shares among node operators.
Assuming that an LSP has
n
n
node operators and
m
m
validators, and each validator key is split into
k
k
shares, there are
m
​
k
mk
key shares distributed randomly among node operators. At least
π
\pi
key shares are required to control a validator. Each node operator must provide collateral of
32
​
ETH
π
\frac{32\text{ ETH}}{\pi}
to receive one key share. The probability that one node operator receives at least
ℓ
\ell
key shares for a single validator is:
P
⁡
(
m
,
k
,
ℓ
)
\displaystyle P(m,k,\ell)
=
m
⋅
k
m
​
k
⋅
k
−
1
m
​
k
−
1
⋅
…
⋅
k
−
ℓ
+
1
m
​
k
−
ℓ
+
1
\displaystyle=m\cdot\frac{k}{mk}\cdot\frac{k-1}{mk-1}\cdot\ldots\cdot\frac{k-\ell+1}{mk-\ell+1}
=
k
!
(
m
​
k
)
!
⋅
(
m
​
k
−
ℓ
)
!
(
k
−
ℓ
)
!
\displaystyle=\frac{k!}{(mk)!}\cdot\frac{(mk-\ell)!}{(k-\ell)!}
The probability that a single node operator controls
π
\pi
key shares of one validator decreases significantly as a function of the signature threshold
π
\pi
and the number of validators
m
m
, as shown in Figure
9
.
Fig. 9
:
Probability of a single node operator controlling a validator based on the number of validators, key shares per validator, and the minimum signature threshold. Validator keys are divided into 16 key shares, with a 2-share signature threshold unless otherwise specified.